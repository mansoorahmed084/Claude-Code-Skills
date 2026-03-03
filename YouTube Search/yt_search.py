#!/usr/bin/env python3
"""
YouTube Search Script for Claude Code Skill
Searches YouTube using yt-dlp and returns structured results.
"""

import subprocess
import json
import sys
from datetime import datetime, timedelta
import re

def parse_args(args):
    """Parse command line arguments"""
    query = ""
    count = 20
    months = 6
    no_date_filter = False
    
    i = 0
    while i < len(args):
        if args[i] == "--count" and i + 1 < len(args):
            count = int(args[i + 1])
            i += 2
        elif args[i] == "--months" and i + 1 < len(args):
            months = int(args[i + 1])
            i += 2
        elif args[i] == "--no-date-filter":
            no_date_filter = True
            i += 1
        else:
            if query:
                query += " " + args[i]
            else:
                query = args[i]
            i += 1
    
    return query, count, months, no_date_filter

def format_duration(seconds):
    """Format duration in seconds to HH:MM:SS or MM:SS"""
    if not seconds:
        return "N/A"
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    
    if hours > 0:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    else:
        return f"{minutes}:{secs:02d}"

def format_number(num):
    """Format large numbers with K, M, B suffixes"""
    if not num or num == 0:
        return "N/A"
    if num >= 1_000_000_000:
        return f"{num / 1_000_000_000:.1f}B"
    elif num >= 1_000_000:
        return f"{num / 1_000_000:.1f}M"
    elif num >= 1_000:
        return f"{num / 1_000:.1f}K"
    else:
        return str(num)

def search_youtube(query, count=20, months=6, no_date_filter=False):
    """Search YouTube using yt-dlp and return structured results"""
    
    # Calculate date filter
    date_filter = None
    if not no_date_filter:
        cutoff_date = datetime.now() - timedelta(days=months * 30)
        date_filter = cutoff_date.strftime("%Y%m%d")
    
    # Build yt-dlp command
    cmd = [
        "yt-dlp",
        f"ytsearch{count}:{query}",
        "--dump-json",
        "--no-playlist",
        "--flat-playlist",
        "--skip-download"
    ]
    
    if date_filter:
        cmd.extend(["--dateafter", date_filter])
    
    try:
        # Run yt-dlp
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode != 0:
            return {
                "error": f"yt-dlp failed: {result.stderr}",
                "returncode": result.returncode
            }
        
        # Parse JSON results (one per line)
        videos = []
        for line in result.stdout.strip().split('\n'):
            if not line.strip():
                continue
            try:
                video_data = json.loads(line)
                
                # Extract information
                title = video_data.get('title', 'N/A')
                channel = video_data.get('uploader', 'N/A')
                channel_id = video_data.get('channel_id', '')
                view_count = video_data.get('view_count', 0)
                duration = video_data.get('duration', 0)
                upload_date = video_data.get('upload_date', '')
                video_id = video_data.get('id', '')
                url = video_data.get('webpage_url', f"https://www.youtube.com/watch?v={video_id}")
                
                # Get channel subscriber count (requires additional API call)
                subscriber_count = video_data.get('channel_follower_count', 0)
                
                # Format upload date
                if upload_date and len(upload_date) == 8:
                    try:
                        upload_dt = datetime.strptime(upload_date, "%Y%m%d")
                        formatted_date = upload_dt.strftime("%Y-%m-%d")
                    except:
                        formatted_date = upload_date
                else:
                    formatted_date = upload_date or 'N/A'
                
                videos.append({
                    "title": title,
                    "channel": channel,
                    "channel_subscribers": format_number(subscriber_count) if subscriber_count else "N/A",
                    "views": format_number(view_count) if view_count else "N/A",
                    "duration": format_duration(duration) if duration else "N/A",
                    "upload_date": formatted_date,
                    "url": url
                })
            except json.JSONDecodeError:
                continue
        
        return {
            "query": query,
            "count": len(videos),
            "videos": videos
        }
        
    except subprocess.TimeoutExpired:
        return {"error": "Search timed out after 30 seconds"}
    except FileNotFoundError:
        return {
            "error": "yt-dlp not found. Please install it with: pip install yt-dlp",
            "install_command": "pip install yt-dlp"
        }
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}

def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        print("Usage: yt-search <query> [--count N] [--months N] [--no-date-filter]")
        sys.exit(1)
    
    query, count, months, no_date_filter = parse_args(sys.argv[1:])
    
    if not query:
        print("Error: Query is required")
        sys.exit(1)
    
    result = search_youtube(query, count, months, no_date_filter)
    
    if "error" in result:
        print(f"Error: {result['error']}")
        if "install_command" in result:
            print(f"\nTo fix this, run: {result['install_command']}")
        sys.exit(1)
    
    # Format output
    import io
    # Set UTF-8 encoding for Windows console
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    print(f"\nYouTube Search Results for: '{result['query']}'")
    print(f"Found {result['count']} video(s)\n")
    print("=" * 80)
    
    for i, video in enumerate(result['videos'], 1):
        print(f"\n{i}. {video['title']}")
        print(f"   Channel: {video['channel']} ({video['channel_subscribers']} subscribers)")
        print(f"   Views: {video['views']} | Duration: {video['duration']} | Uploaded: {video['upload_date']}")
        print(f"   URL: {video['url']}")
    
    print("\n" + "=" * 80)

if __name__ == "__main__":
    main()
