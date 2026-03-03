# YouTube Transcript Extractor Skill for Claude Code

Extract YouTube transcripts directly from Claude Code using `/yt-transcript`. Fast, scalable, and safe extraction using YouTube's existing transcripts - no audio download required. Supports single videos, playlists, and batch processing.

## Prerequisites

Install required dependencies:

```bash
# Core transcript extraction
pip install youtube-transcript-api

# For playlist support (optional but recommended)
pip install yt-dlp
```

## Installation

### Step 1: Create the slash command

Create the skill file at:
- **Windows:** `%USERPROFILE%\.claude\commands\yt-transcript.md`
- **macOS/Linux:** `~/.claude/commands/yt-transcript.md`

The skill file should contain:

```markdown
---
description: "Extract YouTube transcripts from videos or playlists"
argument-hint: "<url_or_id> [--output PATH] [--languages LANG] [--rate-limit SEC] [--workers N]"
allowed-tools: ["run_terminal_cmd"]
---

# YouTube Transcript Extractor

Extract transcripts from YouTube videos or playlists using the YouTube Transcript Extractor script.

## Usage

Run the Python script located at:
`C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py`

## Examples

Single video:
```
python "C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py" "VIDEO_URL_OR_ID" --output transcript.json
```

Playlist:
```
python "C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py" "PLAYLIST_URL" --output transcripts/
```

Multiple videos:
```
python "C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py" url1 url2 url3 --output transcripts/
```

## Options

- `--output PATH` or `-o PATH`: Output file (single video) or directory (multiple videos/playlists)
- `--languages LANG [LANG ...]` or `-l LANG`: Preferred language codes (e.g., en es)
- `--rate-limit SEC`: Delay between requests in seconds (default: 0.5)
- `--workers N`: Maximum concurrent requests (default: 5)
- `--no-progress`: Don't show progress updates
- `--json`: Output results as JSON

## Implementation

When the user provides a YouTube URL, video ID, or playlist URL:
1. Determine if it's a single video, multiple videos, or playlist
2. Run the appropriate command with the script path
3. Parse and display the results
4. If output path is specified, inform the user where transcripts were saved

For playlists, the script will automatically extract all video IDs and process them in batch.

The script uses YouTube's existing transcripts (no audio download), making it fast and safe.
```

### Step 2: Verify the Python script

The Python script is available at:
- `C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py`

This script handles:
- Extracting transcripts from single videos
- Batch processing multiple videos
- Playlist extraction and processing
- Rate limiting and safety measures
- JSON export with timing information

## Usage

Once installed, you can use the skill in Claude Code:

```
/yt-transcript https://www.youtube.com/watch?v=dQw4w9WgXcQ
/yt-transcript VSFuqMh4hus --output transcript.json
/yt-transcript https://www.youtube.com/playlist?list=PLxxx --output transcripts/
/yt-transcript url1 url2 url3 --output transcripts/ --languages en es
/yt-transcript video_id --rate-limit 1.0 --workers 3
```

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--output PATH` or `-o PATH` | - | Output file (single video) or directory (multiple videos/playlists) |
| `--languages LANG [LANG ...]` or `-l LANG` | Any available | Preferred language codes (e.g., en en-US es) |
| `--rate-limit SEC` | `0.5` | Delay between requests in seconds |
| `--workers N` | `5` | Maximum concurrent requests |
| `--no-progress` | - | Don't show progress updates |
| `--json` | - | Output results as JSON |

## What it returns

For each video:
- Video ID and URL
- Full transcript text
- Word count and entry count
- Time taken for extraction
- Saved file location (if output specified)

For batch processing:
- Summary with total, successful, and failed counts
- Total time and average time per video
- Individual results for each video

## Features

- ⚡ **Fast**: Uses YouTube's existing transcripts (no audio processing)
- 🔒 **Safe**: Built-in rate limiting to avoid getting blocked
- 📈 **Scalable**: Batch processing with concurrent requests
- 📋 **Playlist Support**: Extract transcripts from entire playlists
- ⏱️ **Timing**: Shows time taken for each extraction
- 🌍 **Multi-language**: Supports multiple language preferences
- 💾 **Export**: Save transcripts as JSON files

## Troubleshooting

**If youtube-transcript-api is not found:**
```bash
pip install youtube-transcript-api
```

**If playlist extraction fails:**
```bash
pip install yt-dlp
```

**If the skill doesn't work:**
1. Verify the skill file exists at `%USERPROFILE%\.claude\commands\yt-transcript.md`
2. Check that youtube-transcript-api is installed: `python -c "import youtube_transcript_api; print('OK')"`
3. Test the Python script directly: `python "C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py" "VIDEO_ID"`

**If you get "No transcript found":**
- The video may not have transcripts enabled
- Try without language preference: remove `--languages` flag
- Check if the video has subtitles on YouTube

**If you get rate limit errors:**
- Increase `--rate-limit` (e.g., `--rate-limit 2.0`)
- Decrease `--workers` (e.g., `--workers 2`)
- Wait a few minutes before retrying

## Files Created

1. **Skill file:** `%USERPROFILE%\.claude\commands\yt-transcript.md`
2. **Python script:** `C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py`
3. **Setup guide:** `C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\yt-transcript-skill-setup.md` (this file)

## MCP Usage

This skill can also be used with MCP (Model Context Protocol) servers. The script is designed to be called from any MCP-compatible environment.

### MCP Integration Example

If you're using an MCP server, you can call the script via:

```python
# Example MCP tool definition
{
    "name": "extract_youtube_transcript",
    "description": "Extract transcript from YouTube video or playlist",
    "inputSchema": {
        "type": "object",
        "properties": {
            "url_or_id": {"type": "string"},
            "output": {"type": "string", "optional": true},
            "languages": {"type": "array", "items": {"type": "string"}, "optional": true}
        }
    }
}
```

The script can be invoked from MCP tools that support running terminal commands.
