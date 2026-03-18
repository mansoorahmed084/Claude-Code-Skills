---
description: "Search YouTube, add videos to NotebookLM, and generate content (infographics, podcasts, videos, quizzes, etc.)"
argument-hint: "<query> [--count N] [--generate TYPE] [--notebook TITLE] [--output PATH]"
allowed-tools: ["run_terminal_cmd"]
---

# YouTube to NotebookLM Integration

Search YouTube for videos, automatically add them to a NotebookLM notebook, and generate content like infographics, podcasts, videos, quizzes, flashcards, and more.

## Usage

Examples:
- `/yt-to-notebooklm machine learning basics --generate infographic`
- `/yt-to-notebooklm python tutorials --count 10 --generate audio --output ./podcast.mp3`
- `/yt-to-notebooklm react hooks --generate quiz --difficulty hard`
- `/yt-to-notebooklm AI agents --generate video --style whiteboard`

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--count N` | `5` | Number of YouTube videos to add |
| `--months N` | `6` | Only show videos from the last N months |
| `--no-date-filter` | `-` | Show all videos regardless of date |
| `--notebook TITLE` | Based on query | Custom notebook title |
| `--generate TYPE` | `-` | Generate: `infographic`, `audio`, `video`, `quiz`, `flashcards`, `slide-deck`, `mind-map`, `data-table`, `report` |
| `--output PATH` | `-` | Output path for generated content |
| `--style STYLE` | `-` | Video style: `whiteboard`, `classic`, `kawaii`, `anime`, etc. |
| `--orientation ORIENT` | `-` | Infographic: `landscape`, `portrait`, `square` |
| `--difficulty LEVEL` | `-` | Quiz/flashcard: `easy`, `medium`, `hard` |
| `--quantity AMOUNT` | `-` | Quiz/flashcard: `fewer`, `standard`, `more` |

## How to Execute

When the user runs `/yt-to-notebooklm <query> [options]`, you should:

1. **Check prerequisites:**
   - Verify `yt-dlp` is installed: `yt-dlp --version`
   - Verify `notebooklm` is installed: `notebooklm --version`
   - Check authentication: `notebooklm auth check`

2. **Execute the script:**
   - Use the Python script at `C:\temp\AI\Claude Code Skills\YouTube to NotebookLM\yt_to_notebooklm.py`
   - Pass all arguments from the user's command

3. **The script will:**
   - Search YouTube for videos matching the query
   - Create a NotebookLM notebook (or use specified title)
   - Add found videos as sources
   - Wait for sources to be processed
   - Generate content if `--generate` is specified
   - Download generated content if `--output` is specified

## Content Generation Types

**Infographic:** `--generate infographic --orientation landscape --detail detailed`
**Audio (Podcast):** `--generate audio --format deep-dive --length long`
**Video:** `--generate video --style whiteboard --format explainer`
**Quiz:** `--generate quiz --difficulty hard --quantity more --format markdown`
**Flashcards:** `--generate flashcards --difficulty medium --format json`
**Slide Deck:** `--generate slide-deck --format presenter`
**Mind Map:** `--generate mind-map`
**Data Table:** `--generate data-table "description"`
**Report:** `--generate report --format study-guide`

## Prerequisites

- `yt-dlp`: `pip install yt-dlp`
- `notebooklm-py`: `pip install notebooklm-py`
- NotebookLM authentication: `notebooklm login`

## Implementation Details

The script uses:
- `yt-dlp` for YouTube search and metadata extraction
- `notebooklm` CLI for notebook management and content generation
- Automatic source processing with wait functionality
- Support for all NotebookLM content generation types

**Script location:** `C:\temp\AI\Claude Code Skills\YouTube to NotebookLM\yt_to_notebooklm.py`

**Full documentation:** See `yt-to-notebooklm-setup.md` in the skill directory.
