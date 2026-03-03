#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouTube to NotebookLM Integration Script
Searches YouTube, adds videos to NotebookLM, and generates content.
"""

import subprocess
import json
import sys
import re
import io
from datetime import datetime, timedelta
from pathlib import Path

# Fix Windows console encoding for Unicode characters
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

def parse_args(args):
    """Parse command line arguments"""
    query = ""
    count = 5
    months = 6
    no_date_filter = False
    notebook_title = None
    generate_type = None
    generate_options = {}
    output_path = None
    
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
        elif args[i] == "--notebook" and i + 1 < len(args):
            notebook_title = args[i + 1]
            i += 2
        elif args[i] == "--generate" and i + 1 < len(args):
            generate_type = args[i + 1]
            i += 2
        elif args[i] == "--output" and i + 1 < len(args):
            output_path = args[i + 1]
            i += 2
        elif args[i].startswith("--"):
            # Additional generate options (e.g., --style, --format, --orientation)
            key = args[i][2:]  # Remove --
            if i + 1 < len(args) and not args[i + 1].startswith("--"):
                generate_options[key] = args[i + 1]
                i += 2
            else:
                generate_options[key] = True
                i += 1
        else:
            if query:
                query += " " + args[i]
            else:
                query = args[i]
            i += 1
    
    return query, count, months, no_date_filter, notebook_title, generate_type, generate_options, output_path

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

def search_youtube(query, count=5, months=6, no_date_filter=False):
    """Search YouTube using yt-dlp and return video URLs"""
    date_filter = None
    if not no_date_filter:
        cutoff_date = datetime.now() - timedelta(days=months * 30)
        date_filter = cutoff_date.strftime("%Y%m%d")
    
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
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode != 0:
            return {"error": f"yt-dlp failed: {result.stderr}"}
        
        videos = []
        for line in result.stdout.strip().split('\n'):
            if not line.strip():
                continue
            try:
                video_data = json.loads(line)
                url = video_data.get('webpage_url', f"https://www.youtube.com/watch?v={video_data.get('id', '')}")
                title = video_data.get('title', 'N/A')
                videos.append({
                    "url": url,
                    "title": title,
                    "id": video_data.get('id', ''),
                    "channel": video_data.get('uploader', 'N/A'),
                    "duration": format_duration(video_data.get('duration', 0)),
                    "views": format_number(video_data.get('view_count', 0))
                })
            except json.JSONDecodeError:
                continue
        
        return {"videos": videos, "query": query}
        
    except subprocess.TimeoutExpired:
        return {"error": "Search timed out after 30 seconds"}
    except FileNotFoundError:
        return {
            "error": "yt-dlp not found. Please install it with: pip install yt-dlp",
            "install_command": "pip install yt-dlp"
        }
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}

def create_notebooklm_notebook(title):
    """Create a new NotebookLM notebook"""
    cmd = ["notebooklm", "create", title, "--json"]
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            shell=False
        )
        
        if result.returncode != 0:
            return {"error": f"Failed to create notebook: {result.stderr}"}
        
        # Parse JSON output - NotebookLM returns nested structure
        try:
            output = json.loads(result.stdout.strip())
            # Handle nested structure: {"notebook": {"id": "...", "title": "..."}}
            if "notebook" in output:
                notebook_data = output["notebook"]
                return {"notebook_id": notebook_data.get("id"), "title": notebook_data.get("title", title)}
            # Handle flat structure: {"id": "...", "title": "..."}
            elif "id" in output:
                return {"notebook_id": output.get("id"), "title": output.get("title", title)}
            else:
                return {"error": "Unexpected JSON structure in notebook creation output"}
        except json.JSONDecodeError as e:
            # Try to extract ID from output using regex
            match = re.search(r'"id"\s*:\s*"([^"]+)"', result.stdout)
            if match:
                return {"notebook_id": match.group(1), "title": title}
            return {"error": f"Could not parse notebook ID from output: {str(e)}"}
    except Exception as e:
        return {"error": f"Error creating notebook: {str(e)}"}

def add_youtube_source(notebook_id, video_url):
    """Add a YouTube video as a source to NotebookLM"""
    cmd = ["notebooklm", "source", "add", video_url, "-n", notebook_id, "--json"]
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            shell=False
        )
        
        if result.returncode != 0:
            return {"error": f"Failed to add source: {result.stderr}"}
        
        try:
            output = json.loads(result.stdout.strip())
            # Handle nested structure: {"source": {"source_id": "...", ...}}
            if "source" in output:
                source_data = output["source"]
                return {
                    "source_id": source_data.get("source_id") or source_data.get("id"),
                    "title": source_data.get("title"),
                    "status": source_data.get("status", "processing")
                }
            # Handle flat structure
            return {
                "source_id": output.get("source_id") or output.get("id"),
                "title": output.get("title"),
                "status": output.get("status", "processing")
            }
        except json.JSONDecodeError as e:
            # Try to extract source_id from output
            match = re.search(r'"source_id"\s*:\s*"([^"]+)"', result.stdout)
            if not match:
                match = re.search(r'"id"\s*:\s*"([^"]+)"', result.stdout)
            if match:
                return {"source_id": match.group(1), "title": "Unknown", "status": "processing"}
            return {"error": f"Could not parse source ID from output: {str(e)}"}
    except Exception as e:
        return {"error": f"Error adding source: {str(e)}"}

def wait_for_sources(notebook_id, source_ids, timeout=600):
    """Wait for sources to be processed"""
    for source_id in source_ids:
        cmd = ["notebooklm", "source", "wait", source_id, "-n", notebook_id, "--timeout", str(timeout)]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Warning: Source {source_id} may not be ready: {result.stderr}")

def generate_content(notebook_id, content_type, options=None, output_path=None):
    """Generate content in NotebookLM"""
    if options is None:
        options = {}
    
    cmd = ["notebooklm", "generate", content_type]
    
    # Add options
    for key, value in options.items():
        if isinstance(value, bool) and value:
            cmd.append(f"--{key}")
        elif not isinstance(value, bool):
            cmd.extend([f"--{key}", str(value)])
    
    cmd.extend(["-n", notebook_id, "--json"])
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0:
            return {"error": f"Failed to generate {content_type}: {result.stderr}"}
        
        try:
            output = json.loads(result.stdout.strip())
            task_id = output.get("task_id")
            return {"task_id": task_id, "status": output.get("status", "pending")}
        except json.JSONDecodeError:
            return {"error": "Could not parse generation task ID"}
    except Exception as e:
        return {"error": f"Error generating content: {str(e)}"}

def download_content(notebook_id, content_type, output_path, artifact_id=None):
    """Download generated content from NotebookLM"""
    cmd = ["notebooklm", "download", content_type, output_path, "-n", notebook_id]
    
    if artifact_id:
        cmd.extend(["-a", artifact_id])
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            return {"error": f"Failed to download: {result.stderr}"}
        return {"success": True, "path": output_path}
    except Exception as e:
        return {"error": f"Error downloading: {str(e)}"}

def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        print("Usage: yt-to-notebooklm <query> [options]")
        print("\nOptions:")
        print("  --count N              Number of YouTube videos to add (default: 5)")
        print("  --months N             Filter videos by date (default: 6)")
        print("  --no-date-filter        Show all videos regardless of date")
        print("  --notebook TITLE        Notebook title (default: based on query)")
        print("  --generate TYPE         Generate content: infographic, audio, video, quiz, etc.")
        print("  --output PATH           Output path for generated content")
        print("  --style STYLE           Style for video generation (whiteboard, classic, etc.)")
        print("  --format FORMAT         Format for generation")
        print("  --orientation ORIENT    Orientation for infographic (landscape, portrait, square)")
        sys.exit(1)
    
    query, count, months, no_date_filter, notebook_title, generate_type, generate_options, output_path = parse_args(sys.argv[1:])
    
    if not query:
        print("Error: Query is required")
        sys.exit(1)
    
    # Step 1: Search YouTube
    print(f"\n🔍 Searching YouTube for: '{query}'...")
    search_result = search_youtube(query, count, months, no_date_filter)
    
    if "error" in search_result:
        print(f"Error: {search_result['error']}")
        if "install_command" in search_result:
            print(f"\nTo fix this, run: {search_result['install_command']}")
        sys.exit(1)
    
    videos = search_result["videos"]
    print(f"✅ Found {len(videos)} video(s)\n")
    
    # Display found videos
    for i, video in enumerate(videos, 1):
        print(f"{i}. {video['title']}")
        print(f"   Channel: {video['channel']} | Views: {video['views']} | Duration: {video['duration']}")
        print(f"   URL: {video['url']}\n")
    
    # Step 2: Create or use notebook
    if not notebook_title:
        notebook_title = f"YouTube: {query}"
    
    print(f"📓 Creating NotebookLM notebook: '{notebook_title}'...")
    notebook_result = create_notebooklm_notebook(notebook_title)
    
    if "error" in notebook_result:
        print(f"Error: {notebook_result['error']}")
        print("\nMake sure NotebookLM is authenticated:")
        print("  notebooklm login")
        sys.exit(1)
    
    notebook_id = notebook_result["notebook_id"]
    print(f"✅ Created notebook: {notebook_id}\n")
    
    # Step 3: Add YouTube videos as sources
    print(f"📥 Adding {len(videos)} video(s) to notebook...")
    source_ids = []
    for i, video in enumerate(videos, 1):
        print(f"  Adding {i}/{len(videos)}: {video['title']}...")
        source_result = add_youtube_source(notebook_id, video['url'])
        if "error" not in source_result:
            source_ids.append(source_result["source_id"])
            print(f"    ✅ Added (ID: {source_result['source_id']})")
        else:
            print(f"    ❌ Error: {source_result['error']}")
    
    if not source_ids:
        print("\n❌ No sources were added successfully")
        sys.exit(1)
    
    print(f"\n✅ Added {len(source_ids)} source(s) successfully")
    
    # Step 4: Wait for sources to process
    print("\n⏳ Waiting for sources to be processed...")
    wait_for_sources(notebook_id, source_ids)
    print("✅ Sources ready\n")
    
    # Step 5: Generate content if requested
    if generate_type:
        print(f"🎨 Generating {generate_type}...")
        gen_result = generate_content(notebook_id, generate_type, generate_options)
        
        if "error" in gen_result:
            print(f"Error: {gen_result['error']}")
            sys.exit(1)
        
        task_id = gen_result.get("task_id")
        print(f"✅ Generation started (Task ID: {task_id})")
        print(f"   Status: {gen_result.get('status', 'pending')}")
        print(f"\n💡 Tip: Use 'notebooklm artifact wait {task_id} -n {notebook_id}' to wait for completion")
        print(f"   Then download with: 'notebooklm download {generate_type} <path> -a {task_id} -n {notebook_id}'")
        
        if output_path:
            print(f"\n⏳ Waiting for generation to complete...")
            wait_cmd = ["notebooklm", "artifact", "wait", task_id, "-n", notebook_id, "--timeout", "1800"]
            subprocess.run(wait_cmd)
            
            print(f"📥 Downloading to: {output_path}...")
            download_result = download_content(notebook_id, generate_type, output_path, task_id)
            if "error" in download_result:
                print(f"Error: {download_result['error']}")
            else:
                print(f"✅ Downloaded to: {output_path}")
    else:
        print(f"\n💡 Notebook ready! You can now:")
        print(f"   - Chat: notebooklm ask \"your question\" -n {notebook_id}")
        print(f"   - Generate content: notebooklm generate <type> -n {notebook_id}")
        print(f"   - View in web: https://notebooklm.google.com/notebook/{notebook_id}")
    
    print(f"\n📓 Notebook ID: {notebook_id}")
    print("=" * 80)

if __name__ == "__main__":
    main()
