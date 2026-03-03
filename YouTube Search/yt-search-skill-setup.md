# YouTube Search Skill for Claude Code

Search YouTube directly from Claude Code using `/yt-search`. Returns structured results with titles, channels, view counts, duration, and dates — filtered to the last 6 months by default.

## Prerequisites

Install yt-dlp (the tool that powers the search):

```bash
pip install yt-dlp
```

## Installation

### Step 1: Create the slash command

The skill file has been created at:
- **Windows:** `%USERPROFILE%\.claude\commands\yt-search.md`
- **Location:** `C:\Users\IN009286\.claude\commands\yt-search.md`

The file contains:
- Frontmatter with description and argument hints
- Usage instructions
- Implementation details

### Step 2: Verify the Python script

The Python script is available at:
- `C:\temp\AI\yt_search.py`

This script handles:
- Parsing command-line arguments
- Executing yt-dlp searches
- Formatting and displaying results

## Usage

Once installed, you can use the skill in Claude Code:

```
/yt-search claude code skills
/yt-search AI agents --count 10
/yt-search react tutorials --months 3
/yt-search machine learning --no-date-filter
```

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

## Troubleshooting

**If yt-dlp is not found:**
```bash
pip install yt-dlp
```

**If the skill doesn't work:**
1. Verify the skill file exists at `%USERPROFILE%\.claude\commands\yt-search.md`
2. Check that yt-dlp is installed: `yt-dlp --version`
3. Test the Python script directly: `python C:\temp\AI\yt_search.py "test query"`

## Files Created

1. **Skill file:** `C:\Users\IN009286\.claude\commands\yt-search.md`
2. **Python script:** `C:\temp\AI\yt_search.py`
3. **Setup guide:** `C:\temp\AI\yt-search-skill-setup.md` (this file)
