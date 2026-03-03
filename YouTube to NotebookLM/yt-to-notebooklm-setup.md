# YouTube to NotebookLM Integration Skill

A powerful Claude Code skill that combines YouTube Search with NotebookLM to automatically search for videos, add them to a notebook, and generate content like infographics, podcasts, videos, quizzes, and more.

## Overview

This skill streamlines the workflow of:
1. **Searching YouTube** for relevant videos
2. **Adding videos** to a NotebookLM notebook
3. **Generating content** (infographics, audio, video, quizzes, flashcards, etc.) from the video content

## Prerequisites

### 1. Install Required Tools

```bash
# YouTube search tool
pip install yt-dlp

# NotebookLM Python API
pip install notebooklm-py

# Browser support for authentication
pip install "notebooklm-py[browser]"
playwright install chromium
```

### 2. Authenticate NotebookLM

Before using this skill, you must authenticate with NotebookLM:

```bash
notebooklm login          # Opens browser for Google OAuth
notebooklm list           # Verify authentication works
```

### 3. Install NotebookLM Claude Code Skill (Optional but Recommended)

For better integration with Claude Code:

```bash
notebooklm skill install
```

This enables natural language commands like "create a podcast about X" in Claude Code.

## Installation

### Step 1: Create the slash command

Create the skill file at:
- **Windows:** `%USERPROFILE%\.claude\commands\yt-to-notebooklm.md`
- **macOS/Linux:** `~/.claude/commands/yt-to-notebooklm.md`

The skill file should contain:

```markdown
---
description: "Search YouTube, add videos to NotebookLM, and generate content"
argument-hint: "<query> [--count N] [--generate TYPE] [--notebook TITLE] [--output PATH]"
allowed-tools: ["run_terminal_cmd"]
---

# YouTube to NotebookLM Integration

[Implementation instructions for Claude]
```

### Step 2: Place the Python script

Copy `yt_to_notebooklm.py` to an accessible location (e.g., `C:\temp\AI\Claude Code Skills\YouTube to NotebookLM\`)

## Usage

### Basic Usage

Search YouTube and create a notebook:

```bash
yt-to-notebooklm "machine learning tutorials"
```

### With Content Generation

Search, add videos, and generate an infographic:

```bash
yt-to-notebooklm "AI agents" --count 5 --generate infographic --output ./ai-agents-infographic.png
```

### Generate Different Content Types

**Infographic:**
```bash
yt-to-notebooklm "react hooks" --generate infographic --orientation portrait --output ./react-hooks.png
```

**Audio Overview (Podcast):**
```bash
yt-to-notebooklm "python tutorials" --generate audio --output ./python-podcast.mp3
```

**Video Overview:**
```bash
yt-to-notebooklm "web development" --generate video --style whiteboard --output ./web-dev-video.mp4
```

**Quiz:**
```bash
yt-to-notebooklm "javascript basics" --generate quiz --difficulty hard --output ./js-quiz.json
```

**Flashcards:**
```bash
yt-to-notebooklm "data structures" --generate flashcards --quantity more --output ./ds-flashcards.json
```

**Slide Deck:**
```bash
yt-to-notebooklm "design patterns" --generate slide-deck --output ./design-patterns.pdf
```

**Mind Map:**
```bash
yt-to-notebooklm "system design" --generate mind-map --output ./system-design.json
```

**Data Table:**
```bash
yt-to-notebooklm "comparison frameworks" --generate data-table --output ./frameworks.csv
```

**Report:**
```bash
yt-to-notebooklm "cloud architecture" --generate report --format study-guide --output ./cloud-arch.md
```

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--count N` | `5` | Number of YouTube videos to add |
| `--months N` | `6` | Only show videos from the last N months |
| `--no-date-filter` | `-` | Show all videos regardless of date |
| `--notebook TITLE` | Based on query | Custom notebook title |
| `--generate TYPE` | `-` | Generate content: `infographic`, `audio`, `video`, `quiz`, `flashcards`, `slide-deck`, `mind-map`, `data-table`, `report` |
| `--output PATH` | `-` | Output path for generated content |
| `--style STYLE` | `-` | Video style: `whiteboard`, `classic`, `kawaii`, `anime`, etc. |
| `--format FORMAT` | `-` | Format for generation (varies by type) |
| `--orientation ORIENT` | `-` | Infographic orientation: `landscape`, `portrait`, `square` |
| `--difficulty LEVEL` | `-` | Quiz/flashcard difficulty: `easy`, `medium`, `hard` |
| `--quantity AMOUNT` | `-` | Quiz/flashcard quantity: `fewer`, `standard`, `more` |

## Content Generation Types

### Infographic
- **Options:** `--orientation` (landscape/portrait/square), `--detail` (concise/standard/detailed)
- **Output:** PNG image
- **Example:** `--generate infographic --orientation portrait --detail detailed`

### Audio Overview (Podcast)
- **Options:** `--format` (deep-dive/brief/critique/debate), `--length` (short/default/long)
- **Output:** MP3 audio file
- **Example:** `--generate audio --format deep-dive --length long`

### Video Overview
- **Options:** `--style` (whiteboard/classic/kawaii/anime/watercolor/retro-print/heritage/paper-craft), `--format` (explainer/brief)
- **Output:** MP4 video file
- **Example:** `--generate video --style whiteboard --format explainer`

### Quiz
- **Options:** `--difficulty` (easy/medium/hard), `--quantity` (fewer/standard/more), `--format` (json/markdown/html)
- **Output:** JSON, Markdown, or HTML
- **Example:** `--generate quiz --difficulty hard --quantity more --format markdown`

### Flashcards
- **Options:** `--difficulty` (easy/medium/hard), `--quantity` (fewer/standard/more), `--format` (json/markdown/html)
- **Output:** JSON, Markdown, or HTML
- **Example:** `--generate flashcards --difficulty medium --format json`

### Slide Deck
- **Options:** `--format` (detailed/presenter), `--length` (default/short)
- **Output:** PDF or PPTX
- **Example:** `--generate slide-deck --format presenter`

### Mind Map
- **Output:** JSON file
- **Example:** `--generate mind-map`

### Data Table
- **Options:** Description via natural language
- **Output:** CSV file
- **Example:** `--generate data-table "compare key concepts"`

### Report
- **Options:** `--format` (briefing-doc/study-guide/blog-post/custom)
- **Output:** Markdown file
- **Example:** `--generate report --format study-guide`

## Workflow Example

Complete workflow from search to infographic:

```bash
# 1. Search YouTube, add videos, and generate infographic
yt-to-notebooklm "Claude Code skills" \
  --count 10 \
  --notebook "Claude Code Research" \
  --generate infographic \
  --orientation landscape \
  --detail detailed \
  --output ./claude-skills-infographic.png
```

This will:
1. Search YouTube for "Claude Code skills" (10 videos, last 6 months)
2. Create a notebook titled "Claude Code Research"
3. Add all 10 videos as sources
4. Wait for videos to be processed
5. Generate a detailed landscape infographic
6. Download it to `./claude-skills-infographic.png`

## Integration with Claude Code

Once installed, you can use this in Claude Code:

```
/yt-to-notebooklm machine learning basics --generate infographic
```

Or use natural language:
```
Search YouTube for "python tutorials", add 5 videos to a notebook, and create an infographic
```

## Troubleshooting

### yt-dlp not found
```bash
pip install yt-dlp
```

### NotebookLM authentication error
```bash
notebooklm login
notebooklm auth check
```

### Sources not processing
- Sources can take 30 seconds to 10 minutes to process
- Check status: `notebooklm source list -n <notebook_id>`
- Wait manually: `notebooklm source wait <source_id> -n <notebook_id>`

### Generation timeout
- Some content types take 5-45 minutes to generate
- Use `notebooklm artifact wait <task_id> -n <notebook_id>` to wait
- Check status: `notebooklm artifact list -n <notebook_id>`

### Rate limiting
- NotebookLM has rate limits for generation
- Wait 5-10 minutes between generations
- Use the web UI as a fallback

## Files

1. **Python script:** `yt_to_notebooklm.py` - Main implementation
2. **Setup guide:** `yt-to-notebooklm-setup.md` - This file
3. **Skill file:** `%USERPROFILE%\.claude\commands\yt-to-notebooklm.md` - Claude Code skill definition

## Related Skills

- **[YouTube Search](../YouTube%20Search/)** - Standalone YouTube search skill
- **[NotebookLM](https://github.com/teng-lin/notebooklm-py)** - Official NotebookLM Python API with Claude Code integration

## References

- [NotebookLM Python API](https://github.com/teng-lin/notebooklm-py)
- [NotebookLM Documentation](https://github.com/teng-lin/notebooklm-py/tree/main/docs)
- [yt-dlp Documentation](https://github.com/yt-dlp/yt-dlp)
