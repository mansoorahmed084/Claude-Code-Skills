#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Example usage of YouTube Transcript Extractor
"""

from youtube_transcript_extractor import YouTubeTranscriptExtractor
import json

def example_single_video():
    """Example: Extract transcript from a single video"""
    print("=" * 60)
    print("Example 1: Single Video")
    print("=" * 60)
    
    extractor = YouTubeTranscriptExtractor(rate_limit_delay=0.5)
    
    # Example video (replace with your own)
    video_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    
    result = extractor.get_transcript_single(
        video_url,
        languages=['en'],
        output_file="example_transcript.json"
    )
    
    if result["success"]:
        print(f"\n✅ Success!")
        print(f"   Video ID: {result['video_id']}")
        print(f"   Words: {result['word_count']:,}")
        print(f"   Time: {result['time_taken']}s")
        print(f"\n   First 200 characters:")
        print(f"   {result['text'][:200]}...")
    else:
        print(f"\n❌ Error: {result['error']}")


def example_batch_processing():
    """Example: Extract transcripts from multiple videos"""
    print("\n" + "=" * 60)
    print("Example 2: Batch Processing")
    print("=" * 60)
    
    extractor = YouTubeTranscriptExtractor(
        rate_limit_delay=0.5,
        max_workers=3  # Process 3 videos concurrently
    )
    
    # Example videos (replace with your own)
    video_urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "https://www.youtube.com/watch?v=9bZkp7q19f0",
        # Add more URLs here
    ]
    
    batch_result = extractor.get_transcripts_batch(
        video_urls,
        languages=['en'],
        output_dir="example_transcripts/",
        show_progress=True
    )
    
    summary = batch_result["summary"]
    print(f"\n📊 Summary:")
    print(f"   Total: {summary['total']}")
    print(f"   Successful: {summary['successful']}")
    print(f"   Failed: {summary['failed']}")
    print(f"   Total time: {summary['total_time']}s")
    print(f"   Avg time per video: {summary['avg_time_per_video']}s")


def example_programmatic_access():
    """Example: Access transcript data programmatically"""
    print("\n" + "=" * 60)
    print("Example 3: Programmatic Access")
    print("=" * 60)
    
    extractor = YouTubeTranscriptExtractor()
    
    video_id = "dQw4w9WgXcQ"
    transcript_data, error = extractor.get_transcript(video_id, languages=['en'])
    
    if error:
        print(f"❌ Error: {error}")
        return
    
    print(f"\n✅ Retrieved {len(transcript_data)} transcript entries")
    print(f"\n   First 5 entries:")
    for i, entry in enumerate(transcript_data[:5], 1):
        print(f"   {i}. [{entry['start']:.2f}s] {entry['text']}")
    
    # Calculate total duration
    if transcript_data:
        last_entry = transcript_data[-1]
        total_duration = last_entry['start'] + last_entry['duration']
        print(f"\n   Total video duration: {total_duration:.2f}s")


if __name__ == "__main__":
    print("\n🎬 YouTube Transcript Extractor - Examples\n")
    
    # Run examples (comment out any you don't want to run)
    try:
        example_single_video()
    except Exception as e:
        print(f"\n❌ Example 1 failed: {e}")
    
    try:
        example_batch_processing()
    except Exception as e:
        print(f"\n❌ Example 2 failed: {e}")
    
    try:
        example_programmatic_access()
    except Exception as e:
        print(f"\n❌ Example 3 failed: {e}")
    
    print("\n" + "=" * 60)
    print("Examples completed!")
    print("=" * 60 + "\n")
