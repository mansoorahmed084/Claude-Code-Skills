---
description: "Extract YouTube transcripts from videos or playlists"
argument-hint: "<url_or_id> [--output PATH] [--languages LANG] [--rate-limit SEC] [--workers N]"
allowed-tools: ["run_terminal_cmd"]
---

# YouTube Transcript Extractor

Extract transcripts from YouTube videos or playlists using the YouTube Transcript Extractor script. Fast, scalable, and safe - uses YouTube's existing transcripts (no audio download required).

## Usage

Run the Python script located at:
`C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py`

## Examples

**Single video:**
```
python "C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py" "VIDEO_URL_OR_ID" --output transcript.json
```

**Playlist:**
```
python "C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py" "PLAYLIST_URL" --output transcripts/
```

**Multiple videos:**
```
python "C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py" url1 url2 url3 --output transcripts/
```

**With language preference:**
```
python "C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py" "VIDEO_URL" --languages en es --output transcript.json
```

**Custom rate limiting (for heavy usage):**
```
python "C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py" "VIDEO_URL" --rate-limit 1.0 --workers 3
```

## Options

- `--output PATH` or `-o PATH`: Output file (single video) or directory (multiple videos/playlists)
- `--languages LANG [LANG ...]` or `-l LANG`: Preferred language codes (e.g., en es)
- `--rate-limit SEC`: Delay between requests in seconds (default: 0.5). Lower = faster but riskier.
- `--workers N`: Maximum concurrent requests (default: 5). Lower = safer, higher = faster.
- `--no-progress`: Don't show progress updates
- `--json`: Output results as JSON

## Implementation

When the user provides a YouTube URL, video ID, or playlist URL:

1. **Determine input type**: Check if it's a single video, multiple videos, or playlist URL
2. **Run the script**: Execute the Python script with appropriate arguments
3. **Parse results**: Extract and display the transcript information
4. **Handle output**: If output path is specified, inform the user where transcripts were saved

**For playlists:**
- The script automatically detects playlist URLs
- Extracts all video IDs from the playlist using yt-dlp (if installed)
- Processes all videos in batch with rate limiting
- Saves individual transcript files to the output directory

**For single videos:**
- Extracts transcript directly from YouTube's API
- Shows timing information
- Can save to a single JSON file

**For multiple videos:**
- Processes videos concurrently with configurable workers
- Shows progress for each video
- Saves individual transcript files to output directory

## Features

- ⚡ **Fast**: Uses YouTube's existing transcripts (no audio processing)
- 🔒 **Safe**: Built-in rate limiting to avoid getting blocked
- 📈 **Scalable**: Batch processing with concurrent requests
- 📋 **Playlist Support**: Extract transcripts from entire playlists
- ⏱️ **Timing**: Shows time taken for each extraction
- 🌍 **Multi-language**: Supports multiple language preferences
- 💾 **Export**: Save transcripts as JSON files

## Error Handling

- If transcript not found: Inform user and suggest checking if video has subtitles
- If rate limited: Suggest increasing `--rate-limit` or decreasing `--workers`
- If yt-dlp missing for playlists: Inform user to install with `pip install yt-dlp`
- If video unavailable: Inform user the video may be private or deleted

## Notes

- The script uses YouTube's existing transcripts, so it's very fast (typically < 1 second per video)
- Rate limiting is important to avoid getting blocked by YouTube
- For playlists, yt-dlp is required but the script will work for single videos without it
- Transcripts are saved as JSON with full text, timestamps, and metadata
