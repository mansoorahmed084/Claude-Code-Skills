# Installation Guide

Quick installation guide for the YouTube Transcript Extractor Claude Code skill.

## Quick Install

### Step 1: Install Dependencies

```bash
pip install youtube-transcript-api

# For playlist support (optional but recommended)
pip install yt-dlp
```

### Step 2: Copy Skill File

**Windows:**
```powershell
# Create commands directory if it doesn't exist
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.claude\commands"

# Copy skill file
Copy-Item "yt-transcript.md" "$env:USERPROFILE\.claude\commands\yt-transcript.md"
```

**macOS/Linux:**
```bash
# Create commands directory if it doesn't exist
mkdir -p ~/.claude/commands

# Copy skill file
cp yt-transcript.md ~/.claude/commands/yt-transcript.md
```

### Step 3: Verify Installation

1. Open Claude Code
2. Type `/yt-transcript` and press Tab
3. You should see the skill appear in the autocomplete

### Step 4: Test the Skill

Try extracting a transcript:

```
/yt-transcript https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

## Manual Installation

If the quick install doesn't work, manually copy the file:

1. **Locate the skill file:**
   - File: `yt-transcript.md`
   - Location: `C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\yt-transcript.md`

2. **Copy to Claude commands directory:**
   - Windows: `C:\Users\YOUR_USERNAME\.claude\commands\yt-transcript.md`
   - macOS/Linux: `~/.claude/commands/yt-transcript.md`

3. **Verify the file exists:**
   - Windows: `dir %USERPROFILE%\.claude\commands\yt-transcript.md`
   - macOS/Linux: `ls ~/.claude/commands/yt-transcript.md`

## Verify Python Script Location

The skill references the Python script at:
```
C:\temp\AI\Claude Code Skills\YouTube Transcript Extractor\youtube_transcript_extractor.py
```

If your script is in a different location, you'll need to update the skill file (`yt-transcript.md`) to point to the correct path.

## Troubleshooting

### Skill doesn't appear in Claude Code

1. **Check file location:**
   - Windows: `%USERPROFILE%\.claude\commands\yt-transcript.md`
   - macOS/Linux: `~/.claude/commands/yt-transcript.md`

2. **Check file format:**
   - File should start with frontmatter (YAML between `---` lines)
   - File should be named `yt-transcript.md` (not `yt-transcript-skill-setup.md`)

3. **Restart Claude Code:**
   - Close and reopen Claude Code to refresh skills

### "youtube-transcript-api not found" error

```bash
pip install youtube-transcript-api
```

### Playlist extraction fails

```bash
pip install yt-dlp
```

### Script path not found

Update the script path in `yt-transcript.md` to match your actual file location.

## Uninstallation

To remove the skill:

**Windows:**
```powershell
Remove-Item "$env:USERPROFILE\.claude\commands\yt-transcript.md"
```

**macOS/Linux:**
```bash
rm ~/.claude/commands/yt-transcript.md
```

## Next Steps

- Read the [Setup Guide](yt-transcript-skill-setup.md) for detailed usage
- Check [MCP Usage](MCP_USAGE.md) for MCP server integration
- See [README](README.md) for full documentation
