#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouTube Transcript Extractor
Fast, scalable, and safe extraction of YouTube transcripts using YouTube's existing transcripts.
No audio download required - directly accesses YouTube's auto-generated transcripts.
"""

import sys
import time
import json
import re
import subprocess
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from urllib.parse import urlparse, parse_qs
from concurrent.futures import ThreadPoolExecutor, as_completed
import io

# Fix Windows console encoding for Unicode characters
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

try:
    from youtube_transcript_api import YouTubeTranscriptApi
except ImportError as e:
    print("Error: youtube-transcript-api not installed or import failed.")
    print(f"Import error details: {str(e)}")
    print("\nInstall it with: pip install youtube-transcript-api")
    print("Or: pip install --user youtube-transcript-api")
    print("\nIf already installed, try:")
    print("  python -m pip install --upgrade youtube-transcript-api")
    sys.exit(1)

# Import error classes - available in youtube-transcript-api 1.2.3
try:
    from youtube_transcript_api._errors import (
        TranscriptsDisabled,
        NoTranscriptFound,
        VideoUnavailable,
        RequestBlocked,  # Used instead of TooManyRequests in this version
        IpBlocked
    )
except ImportError:
    # Fallback: try importing from main module or define minimal errors
    try:
        from youtube_transcript_api._errors import (
            TranscriptsDisabled,
            NoTranscriptFound,
            VideoUnavailable
        )
        # Define RequestBlocked if not available
        class RequestBlocked(Exception):
            pass
        class IpBlocked(Exception):
            pass
    except ImportError:
        # Last resort: define all errors ourselves
        class TranscriptsDisabled(Exception):
            pass
        class NoTranscriptFound(Exception):
            pass
        class VideoUnavailable(Exception):
            pass
        class RequestBlocked(Exception):
            pass
        class IpBlocked(Exception):
            pass


class YouTubeTranscriptExtractor:
    """Fast and safe YouTube transcript extractor"""
    
    def __init__(self, rate_limit_delay: float = 0.5, max_workers: int = 5):
        """
        Initialize the extractor with rate limiting and concurrency settings.
        
        Args:
            rate_limit_delay: Delay between requests in seconds (default: 0.5)
                             Lower values = faster but higher risk of blocking
            max_workers: Maximum concurrent requests (default: 5)
                        Lower values = safer, higher values = faster
        """
        self.rate_limit_delay = rate_limit_delay
        self.max_workers = max_workers
        self.last_request_time = 0
    
    def is_playlist_url(self, url: str) -> bool:
        """Check if URL is a YouTube playlist"""
        playlist_patterns = [
            r'youtube\.com/playlist\?list=',
            r'youtube\.com/watch\?.*list=',
        ]
        return any(re.search(pattern, url, re.IGNORECASE) for pattern in playlist_patterns)
    
    def extract_playlist_video_ids(self, playlist_url: str) -> Tuple[List[str], Optional[str]]:
        """
        Extract video IDs from a YouTube playlist using yt-dlp.
        
        Returns:
            Tuple of (list of video IDs, error_message)
        """
        try:
            cmd = [
                "yt-dlp",
                playlist_url,
                "--flat-playlist",
                "--dump-json",
                "--skip-download",
                "--no-warnings"
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=120  # Longer timeout for playlists
            )
            
            if result.returncode != 0:
                return [], f"yt-dlp failed: {result.stderr.strip()}"
            
            video_ids = []
            for line in result.stdout.strip().split('\n'):
                if not line.strip():
                    continue
                try:
                    video_data = json.loads(line)
                    video_id = video_data.get('id', '')
                    if video_id and re.match(r'^[a-zA-Z0-9_-]{11}$', video_id):
                        video_ids.append(video_id)
                except json.JSONDecodeError:
                    continue
            
            if not video_ids:
                return [], "No videos found in playlist"
            
            return video_ids, None
            
        except subprocess.TimeoutExpired:
            return [], "Playlist extraction timed out after 120 seconds"
        except FileNotFoundError:
            return [], "yt-dlp not found. Install it with: pip install yt-dlp"
        except Exception as e:
            return [], f"Error extracting playlist: {str(e)}"
    
    def extract_video_id(self, url: str) -> Optional[str]:
        """Extract video ID from various YouTube URL formats"""
        patterns = [
            r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([a-zA-Z0-9_-]{11})',
            r'youtube\.com\/watch\?.*v=([a-zA-Z0-9_-]{11})',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        # If no pattern matches, assume the input is already a video ID
        if re.match(r'^[a-zA-Z0-9_-]{11}$', url):
            return url
        
        return None
    
    def _rate_limit(self):
        """Enforce rate limiting to avoid getting blocked"""
        current_time = time.time()
        time_since_last_request = current_time - self.last_request_time
        
        if time_since_last_request < self.rate_limit_delay:
            sleep_time = self.rate_limit_delay - time_since_last_request
            time.sleep(sleep_time)
        
        self.last_request_time = time.time()
    
    def get_transcript(
        self,
        video_id: str,
        languages: Optional[List[str]] = None,
        preserve_formatting: bool = False
    ) -> Tuple[Optional[List[Dict]], Optional[str]]:
        """
        Get transcript for a single video.
        
        Args:
            video_id: YouTube video ID
            languages: Preferred language codes (e.g., ['en', 'en-US'])
                      If None, tries to fetch any available transcript
            preserve_formatting: Whether to preserve formatting in transcript
        
        Returns:
            Tuple of (transcript_data, error_message)
            transcript_data: List of dicts with 'text', 'start', 'duration'
            error_message: None if successful, error string otherwise
        """
        self._rate_limit()
        
        try:
            # Try newer API first (version 2.0+), then fall back to older API (version 1.2.3)
            try:
                # Newer API: static method
                transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
            except AttributeError:
                # Older API (1.2.3): instance method
                api = YouTubeTranscriptApi()
                transcript_list = api.list(video_id)
            
            if languages:
                transcript = transcript_list.find_transcript(languages)
            else:
                # Try to get any available transcript (prefer manually created, then generated)
                try:
                    transcript = transcript_list.find_manually_created_transcript(['en'])
                except:
                    try:
                        transcript = transcript_list.find_generated_transcript(['en'])
                    except:
                        # If English not available, get the first available transcript
                        available_transcripts = list(transcript_list)
                        if available_transcripts:
                            transcript = available_transcripts[0]
                        else:
                            raise NoTranscriptFound(video_id)
            
            fetched_transcript = transcript.fetch()
            
            # Handle different return types based on API version
            # Version 1.2.3 returns FetchedTranscript object with snippets
            # Newer versions return list of dicts directly
            if hasattr(fetched_transcript, 'snippets'):
                # Version 1.2.3: Convert FetchedTranscript to list of dicts
                transcript_data = [
                    {
                        'text': snippet.text,
                        'start': snippet.start,
                        'duration': snippet.duration
                    }
                    for snippet in fetched_transcript.snippets
                ]
            elif isinstance(fetched_transcript, list):
                # Newer version: Already a list of dicts
                transcript_data = fetched_transcript
            else:
                # Fallback: Try to convert to dict format
                transcript_data = list(fetched_transcript) if hasattr(fetched_transcript, '__iter__') else []
            
            return transcript_data, None
            
        except TranscriptsDisabled:
            return None, f"Transcripts are disabled for video {video_id}"
        except NoTranscriptFound:
            return None, f"No transcript found for video {video_id}"
        except VideoUnavailable:
            return None, f"Video {video_id} is unavailable"
        except (RequestBlocked, IpBlocked) as e:
            error_type = "Request blocked" if isinstance(e, RequestBlocked) else "IP blocked"
            return None, f"{error_type} for video {video_id}. Please slow down or wait before retrying."
        except Exception as e:
            return None, f"Error fetching transcript for {video_id}: {str(e)}"
    
    def get_transcript_single(
        self,
        url_or_id: str,
        languages: Optional[List[str]] = None,
        output_file: Optional[str] = None
    ) -> Dict:
        """
        Get transcript for a single video with timing information.
        
        Args:
            url_or_id: YouTube URL or video ID
            languages: Preferred language codes
            output_file: Optional path to save transcript as JSON
        
        Returns:
            Dict with transcript data, timing info, and status
        """
        start_time = time.time()
        
        video_id = self.extract_video_id(url_or_id)
        if not video_id:
            return {
                "success": False,
                "error": f"Invalid YouTube URL or video ID: {url_or_id}",
                "video_id": None,
                "url": url_or_id,
                "time_taken": 0
            }
        
        transcript_data, error = self.get_transcript(video_id, languages)
        elapsed_time = time.time() - start_time
        
        if error:
            return {
                "success": False,
                "error": error,
                "video_id": video_id,
                "url": url_or_id,
                "time_taken": round(elapsed_time, 3)
            }
        
        # Format transcript text
        full_text = " ".join([entry['text'] for entry in transcript_data])
        
        result = {
            "success": True,
            "video_id": video_id,
            "url": f"https://www.youtube.com/watch?v={video_id}",
            "transcript": transcript_data,
            "text": full_text,
            "word_count": len(full_text.split()),
            "entry_count": len(transcript_data),
            "time_taken": round(elapsed_time, 3)
        }
        
        # Save to file if requested
        if output_file:
            output_path = Path(output_file)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
            
            result["saved_to"] = str(output_path)
        
        return result
    
    def get_transcripts_batch(
        self,
        urls_or_ids: List[str],
        languages: Optional[List[str]] = None,
        output_dir: Optional[str] = None,
        show_progress: bool = True
    ) -> Dict:
        """
        Get transcripts for multiple videos concurrently with rate limiting.
        
        Args:
            urls_or_ids: List of YouTube URLs or video IDs
            languages: Preferred language codes
            output_dir: Optional directory to save transcripts
            show_progress: Whether to show progress updates
        
        Returns:
            Dict with results summary and individual results
        """
        batch_start_time = time.time()
        results = []
        successful = 0
        failed = 0
        
        # Extract video IDs first
        video_data = []
        for url_or_id in urls_or_ids:
            video_id = self.extract_video_id(url_or_id)
            video_data.append({
                "original": url_or_id,
                "video_id": video_id,
                "valid": video_id is not None
            })
        
        if show_progress:
            print(f"\n📹 Processing {len(video_data)} video(s)...")
            print(f"⚙️  Rate limit: {self.rate_limit_delay}s delay, {self.max_workers} concurrent workers\n")
        
        # Process videos with thread pool
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {}
            
            for i, data in enumerate(video_data):
                if not data["valid"]:
                    results.append({
                        "success": False,
                        "error": f"Invalid YouTube URL or video ID: {data['original']}",
                        "video_id": None,
                        "url": data["original"],
                        "time_taken": 0
                    })
                    failed += 1
                    continue
                
                # Determine output file path
                output_file = None
                if output_dir:
                    output_path = Path(output_dir)
                    # Check if path exists and is a file (not a directory)
                    if output_path.exists() and output_path.is_file():
                        raise ValueError(
                            f"Output path '{output_dir}' exists as a file, but a directory is required for batch processing. "
                            f"Please use a different path or remove/rename the existing file."
                        )
                    # Create directory if it doesn't exist
                    output_path.mkdir(parents=True, exist_ok=True)
                    output_file = str(output_path / f"{data['video_id']}.json")
                
                future = executor.submit(
                    self.get_transcript_single,
                    data["video_id"],
                    languages,
                    output_file
                )
                futures[future] = (i, data)
            
            # Collect results as they complete
            for future in as_completed(futures):
                i, data = futures[future]
                try:
                    result = future.result()
                    results.append(result)
                    
                    if result["success"]:
                        successful += 1
                        if show_progress:
                            print(f"✅ [{successful + failed}/{len(video_data)}] {data['video_id']} "
                                  f"({result['word_count']} words, {result['time_taken']}s)")
                    else:
                        failed += 1
                        if show_progress:
                            print(f"❌ [{successful + failed}/{len(video_data)}] {data['video_id']}: "
                                  f"{result['error']}")
                except Exception as e:
                    failed += 1
                    results.append({
                        "success": False,
                        "error": f"Unexpected error: {str(e)}",
                        "video_id": data["video_id"],
                        "url": data["original"],
                        "time_taken": 0
                    })
                    if show_progress:
                        print(f"❌ [{successful + failed}/{len(video_data)}] {data['video_id']}: "
                              f"Unexpected error: {str(e)}")
        
        total_time = time.time() - batch_start_time
        
        return {
            "summary": {
                "total": len(video_data),
                "successful": successful,
                "failed": failed,
                "total_time": round(total_time, 3),
                "avg_time_per_video": round(total_time / len(video_data), 3) if video_data else 0
            },
            "results": results
        }


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Fast YouTube transcript extractor using YouTube's existing transcripts",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Single video
  python youtube_transcript_extractor.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
  
  # Single video with output file
  python youtube_transcript_extractor.py "dQw4w9WgXcQ" -o transcript.json
  
  # Playlist (requires yt-dlp)
  python youtube_transcript_extractor.py "https://www.youtube.com/playlist?list=PLxxx" -d transcripts/
  
  # Multiple videos
  python youtube_transcript_extractor.py url1 url2 url3 -d transcripts/
  
  # Mix of playlists and videos
  python youtube_transcript_extractor.py playlist_url video_url -d transcripts/
  
  # Batch processing with custom rate limiting
  python youtube_transcript_extractor.py url1 url2 url3 --rate-limit 1.0 --workers 3
  
  # Specific language
  python youtube_transcript_extractor.py "video_url" --languages en es
        """
    )
    
    parser.add_argument(
        "videos",
        nargs="+",
        help="YouTube URLs, video IDs, or playlist URLs (one or more). Playlist support requires yt-dlp."
    )
    
    parser.add_argument(
        "-o", "--output",
        help="Output file path (for single video) or directory (for multiple videos)"
    )
    
    parser.add_argument(
        "-l", "--languages",
        nargs="+",
        help="Preferred language codes (e.g., en en-US es). If not specified, tries any available."
    )
    
    parser.add_argument(
        "--rate-limit",
        type=float,
        default=0.5,
        help="Delay between requests in seconds (default: 0.5). Lower = faster but riskier."
    )
    
    parser.add_argument(
        "--workers",
        type=int,
        default=5,
        help="Maximum concurrent requests (default: 5). Lower = safer, higher = faster."
    )
    
    parser.add_argument(
        "--no-progress",
        action="store_true",
        help="Don't show progress updates"
    )
    
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results as JSON"
    )
    
    args = parser.parse_args()
    
    # Initialize extractor
    extractor = YouTubeTranscriptExtractor(
        rate_limit_delay=args.rate_limit,
        max_workers=args.workers
    )
    
    # Expand playlists and collect all video URLs/IDs
    all_video_urls = []
    for video_input in args.videos:
        if extractor.is_playlist_url(video_input):
            if not args.no_progress:
                print(f"📋 Detected playlist: {video_input}")
                print(f"   Extracting video IDs from playlist...")
            
            video_ids, error = extractor.extract_playlist_video_ids(video_input)
            
            if error:
                print(f"❌ Error extracting playlist: {error}")
                if not args.json:
                    print(f"   Playlist URL: {video_input}")
                continue
            
            if not args.no_progress:
                print(f"   ✅ Found {len(video_ids)} video(s) in playlist")
            
            # Convert video IDs to URLs
            for video_id in video_ids:
                all_video_urls.append(f"https://www.youtube.com/watch?v={video_id}")
        else:
            # Single video or video ID
            all_video_urls.append(video_input)
    
    # If no valid videos found
    if not all_video_urls:
        print("❌ No videos found to process")
        sys.exit(1)
    
    # Single video
    if len(all_video_urls) == 1:
        url_or_id = all_video_urls[0]
        result = extractor.get_transcript_single(
            url_or_id,
            languages=args.languages,
            output_file=args.output
        )
        
        if args.json:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            if result["success"]:
                print(f"\n✅ Successfully extracted transcript!")
                print(f"   Video ID: {result['video_id']}")
                print(f"   URL: {result['url']}")
                print(f"   Words: {result['word_count']:,}")
                print(f"   Entries: {result['entry_count']:,}")
                print(f"   Time taken: {result['time_taken']}s")
                if "saved_to" in result:
                    print(f"   Saved to: {result['saved_to']}")
                print(f"\n📝 Transcript preview (first 500 chars):")
                print(f"   {result['text'][:500]}...")
            else:
                print(f"\n❌ Failed to extract transcript")
                print(f"   Error: {result['error']}")
                sys.exit(1)
    
    # Multiple videos
    else:
        output_dir = args.output if args.output else None
        
        # Validate output directory if provided
        if output_dir:
            output_path = Path(output_dir)
            if output_path.exists() and output_path.is_file():
                print(f"\n❌ Error: Output path '{output_dir}' exists as a file.")
                print(f"   For batch processing, a directory is required.")
                print(f"   Please use a different path or remove/rename the existing file.")
                sys.exit(1)
        
        try:
            batch_result = extractor.get_transcripts_batch(
                all_video_urls,
                languages=args.languages,
                output_dir=output_dir,
                show_progress=not args.no_progress
            )
        except ValueError as e:
            print(f"\n❌ Error: {str(e)}")
            sys.exit(1)
        
        if args.json:
            print(json.dumps(batch_result, indent=2, ensure_ascii=False))
        else:
            summary = batch_result["summary"]
            print(f"\n{'='*60}")
            print(f"📊 Batch Processing Summary")
            print(f"{'='*60}")
            print(f"   Total videos: {summary['total']}")
            print(f"   ✅ Successful: {summary['successful']}")
            print(f"   ❌ Failed: {summary['failed']}")
            print(f"   ⏱️  Total time: {summary['total_time']}s")
            print(f"   ⚡ Avg time per video: {summary['avg_time_per_video']}s")
            
            if output_dir:
                print(f"\n💾 Transcripts saved to: {output_dir}")
            
            if summary['failed'] > 0:
                print(f"\n❌ Failed videos:")
                for result in batch_result["results"]:
                    if not result["success"]:
                        print(f"   - {result.get('video_id', 'Unknown')}: {result['error']}")


if __name__ == "__main__":
    main()
