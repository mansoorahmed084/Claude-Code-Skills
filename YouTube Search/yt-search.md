---
description: "Search YouTube and return structured video results"
argument-hint: "<query> [--count N] [--months N] [--no-date-filter]"
allowed-tools: ["run_terminal_cmd"]
---

# YouTube Search Skill

Search YouTube directly from Claude Code using `/yt-search`. Returns structured results with titles, channels, view counts, duration, and dates — filtered to the last 6 months by default.

## Usage

Examples:
- `/yt-search claude code skills`
- `/yt-search AI agents --count 10`
- `/yt-search react tutorials --months 3`
- `/yt-search machine learning --no-date-filter`

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--count N` | `20` | Number of results to return |
| `--months N` | `6` | Only show videos from the last N months |
| `--no-date-filter` | `-` | Show all results regardless of date |

## What it returns

For each video result:
- Title
- Channel name and subscriber count
- View count
- Duration
- Upload date

## How to Execute

When the user runs `/yt-search <query> [options]`, you should:

1. **Check if yt-dlp is installed:**
   - Run: `yt-dlp --version`
   - If not found, inform the user to install: `pip install yt-dlp`

2. **Execute the search script:**
   - Use the Python script at `C:\temp\AI\yt_search.py`
   - Or execute yt-dlp directly with appropriate flags

3. **Parse and format the results:**
   - Extract title, channel, views, duration, and upload date
   - Format numbers (K, M, B suffixes)
   - Format duration (HH:MM:SS or MM:SS)
   - Format dates (YYYY-MM-DD)

## Implementation Details

The script uses `yt-dlp` with the following command structure:
```bash
yt-dlp "ytsearch{N}:{query}" --dump-json --no-playlist --flat-playlist --skip-download --dateafter {YYYYMMDD}
```

**Key parameters:**
- `ytsearch{N}:{query}` - Search YouTube for N results matching query
- `--dump-json` - Output video metadata as JSON
- `--no-playlist` - Don't download playlists
- `--flat-playlist` - Don't download, just list
- `--skip-download` - Don't download video files
- `--dateafter YYYYMMDD` - Only videos uploaded after this date (if date filter enabled)

**JSON fields to extract:**
- `title` - Video title
- `uploader` - Channel name
- `channel_follower_count` - Subscriber count
- `view_count` - View count
- `duration` - Duration in seconds
- `upload_date` - Upload date (YYYYMMDD format)
- `webpage_url` - Video URL
- `id` - Video ID

**Prerequisites:**
- `yt-dlp` must be installed: `pip install yt-dlp`

**Alternative:** If the script file is not available, you can execute yt-dlp directly and parse the JSON output yourself.
