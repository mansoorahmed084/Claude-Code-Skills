# Claude Code Skills

A collection of useful custom skills for [Claude Code](https://claude.ai/code) that extend its capabilities with powerful slash commands and automation tools.

## 📚 What are Claude Code Skills?

Claude Code Skills are custom slash commands that enhance Claude's functionality. Each skill provides a specific capability that you can invoke directly in Claude Code using the `/` prefix, making your workflow more efficient and powerful.

## 🚀 Available Skills

### 📺 YouTube Search (`/yt-search`)

Search YouTube directly from Claude Code with structured results including titles, channels, view counts, duration, and upload dates.

**Features:**
- Search YouTube videos with natural language queries
- Filter results by date (default: last 6 months)
- Customizable result count
- Structured output with all video metadata

**Quick Start:**
```bash
/yt-search claude code skills
/yt-search AI agents --count 10
/yt-search react tutorials --months 3
```

📖 [Full Documentation →](YouTube%20Search/yt-search-skill-setup.md)

---

### 🎬 YouTube to NotebookLM (`/yt-to-notebooklm`)

**Powerful integration** that combines YouTube Search with [NotebookLM](https://github.com/teng-lin/notebooklm-py) to automatically:
1. Search YouTube for videos
2. Add videos to a NotebookLM notebook
3. Generate content (infographics, podcasts, videos, quizzes, flashcards, and more)

**Features:**
- Automatic YouTube search and video addition
- Full NotebookLM content generation support
- Generate infographics, audio, video, quizzes, flashcards, slide decks, mind maps, data tables, and reports
- Customizable notebook titles and output paths
- Automatic source processing

**Quick Start:**
```bash
/yt-to-notebooklm machine learning basics --generate infographic
/yt-to-notebooklm python tutorials --count 10 --generate audio --output ./podcast.mp3
/yt-to-notebooklm react hooks --generate quiz --difficulty hard
```

**Content Types Supported:**
- 🎨 **Infographics** - Visual summaries with customizable orientation and detail
- 🎙️ **Audio Overviews** - Podcast-style content in multiple formats
- 🎥 **Video Overviews** - Animated explainers with 9 visual styles
- ❓ **Quizzes** - Interactive quizzes with difficulty and quantity options
- 🃏 **Flashcards** - Study cards in JSON, Markdown, or HTML
- 📊 **Slide Decks** - Presentation slides in PDF or PPTX
- 🗺️ **Mind Maps** - Hierarchical visualizations as JSON
- 📋 **Data Tables** - Structured data as CSV
- 📄 **Reports** - Study guides, briefing docs, and custom reports

📖 [Full Documentation →](YouTube%20to%20NotebookLM/yt-to-notebooklm-setup.md)

**Related:** This skill integrates with the official [NotebookLM Python API](https://github.com/teng-lin/notebooklm-py) which also provides its own Claude Code skill (`notebooklm skill install`).

---

### 📝 YouTube Transcript Extractor (`/yt-transcript`)

Extract transcripts from YouTube videos or playlists directly from Claude Code. Fast, scalable, and safe - uses YouTube's existing transcripts (no audio download required).

**Features:**
- Extract transcripts from single videos, multiple videos, or entire playlists
- Fast extraction using YouTube's existing transcripts (typically < 1 second per video)
- Built-in rate limiting to avoid getting blocked
- Batch processing with concurrent requests
- Multi-language support
- JSON export with timing information

**Quick Start:**
```bash
/yt-transcript https://www.youtube.com/watch?v=dQw4w9WgXcQ
/yt-transcript VSFuqMh4hus --output transcript.json
/yt-transcript https://www.youtube.com/playlist?list=PLxxx --output transcripts/
/yt-transcript url1 url2 url3 --output transcripts/ --languages en es
```

**Options:**
- `--output PATH`: Save transcript to file or directory
- `--languages LANG`: Preferred language codes
- `--rate-limit SEC`: Delay between requests (default: 0.5s)
- `--workers N`: Concurrent requests (default: 5)

📖 [Full Documentation →](YouTube%20Transcript%20Extractor/yt-transcript-skill-setup.md)

---

## 📦 Installation

### Prerequisites

- [Claude Code](https://claude.ai/code) installed
- Python 3.7+ (for skills that require Python scripts)
- Required dependencies (varies by skill - see individual skill documentation)

### Installing a Skill

Each skill has its own installation instructions, but the general process is:

1. **Install dependencies** (if required):
   ```bash
   pip install <required-package>
   ```

2. **Copy the skill file** to your Claude commands directory:
   - **Windows:** `%USERPROFILE%\.claude\commands\<skill-name>.md`
   - **macOS/Linux:** `~/.claude/commands/<skill-name>.md`

3. **Place implementation files** (scripts, etc.) in an accessible location

4. **Test the skill** in Claude Code using the slash command

See individual skill documentation for detailed installation steps.

## 🎯 Usage

### Using in Claude Code

Once installed, simply use the slash command in Claude Code:

```
/yt-search your search query here
/yt-to-notebooklm your query --generate infographic
/yt-transcript video_url --output transcript.json
```

Each skill supports various options and flags. Check the individual skill documentation for details.

### Using from Command Line

All skills can also be used directly from the command line without Claude Code. This is useful for:
- Automation scripts
- CI/CD pipelines
- Direct terminal access
- Integration with other tools

#### YouTube Search

Run the script directly:

```bash
cd "Claude Code Skills/YouTube Search"
python yt_search.py "your search query" [options]
```

**Examples:**
```bash
# Basic search
python yt_search.py "Claude Code Skills"

# With options
python yt_search.py "AI agents" --count 10 --months 3

# No date filter
python yt_search.py "machine learning" --no-date-filter
```

**Options:**
- `--count N` - Number of results (default: 20)
- `--months N` - Filter by last N months (default: 6)
- `--no-date-filter` - Show all results regardless of date

#### YouTube to NotebookLM

Run the integrated workflow:

```bash
cd "Claude Code Skills/YouTube to NotebookLM"
python yt_to_notebooklm.py "your query" [options]
```

**Prerequisites:**
```bash
# Install dependencies
pip install yt-dlp notebooklm-py "notebooklm-py[browser]"
playwright install chromium

# Authenticate with NotebookLM (one-time)
notebooklm login
```

**Examples:**
```bash
# Search, add videos, and generate infographic
python yt_to_notebooklm.py "Claude Code Skills" \
  --count 10 \
  --notebook "Top Claude Code Skills Analysis" \
  --generate infographic \
  --orientation landscape \
  --detail detailed \
  --output ./claude-skills-infographic.png

# Generate audio/podcast
python yt_to_notebooklm.py "python tutorials" \
  --count 5 \
  --generate audio \
  --format deep-dive \
  --output ./podcast.mp3

# Generate quiz
python yt_to_notebooklm.py "react hooks" \
  --generate quiz \
  --difficulty hard \
  --output ./quiz.json
```

**Complete Workflow Example:**
```bash
# 1. Search YouTube for trending videos
python yt_to_notebooklm.py "Claude Code Skills" \
  --count 10 \
  --notebook "Top Claude Code Skills Analysis" \
  --generate infographic \
  --orientation landscape \
  --detail detailed \
  --output "C:\temp\AI\claude-skills-infographic.png"
```

This single command will:
1. ✅ Search YouTube for 10 videos
2. ✅ Create a NotebookLM notebook
3. ✅ Add all videos as sources
4. ✅ Wait for sources to process
5. ✅ Generate an infographic
6. ✅ Download it to the specified path

**Options:**
- `--count N` - Number of videos to add (default: 5)
- `--months N` - Filter videos by date (default: 6)
- `--no-date-filter` - Show all videos
- `--notebook TITLE` - Custom notebook title
- `--generate TYPE` - Generate: `infographic`, `audio`, `video`, `quiz`, `flashcards`, `slide-deck`, `mind-map`, `data-table`, `report`
- `--output PATH` - Output path for generated content
- `--style STYLE` - Video style (for video generation)
- `--orientation ORIENT` - Infographic orientation: `landscape`, `portrait`, `square`
- `--difficulty LEVEL` - Quiz/flashcard difficulty: `easy`, `medium`, `hard`
- `--quantity AMOUNT` - Quiz/flashcard quantity: `fewer`, `standard`, `more`

## 📁 Repository Structure

```
Claude Code Skills/
├── README.md                              # This file
├── YouTube Search/                         # YouTube Search skill
│   ├── yt_search.py                      # Implementation script
│   └── yt-search-skill-setup.md          # Setup documentation
├── YouTube to NotebookLM/                 # YouTube + NotebookLM integration
│   ├── yt_to_notebooklm.py               # Implementation script
│   └── yt-to-notebooklm-setup.md         # Setup documentation
├── YouTube Transcript Extractor/          # YouTube Transcript Extractor skill
│   ├── youtube_transcript_extractor.py   # Implementation script
│   ├── yt-transcript.md                  # Skill file (copy to .claude/commands/)
│   ├── yt-transcript-skill-setup.md      # Setup documentation
│   ├── README.md                         # Project documentation
│   └── requirements.txt                  # Dependencies
└── [Future Skills]/                       # Additional skills will be added here
```

## 🔗 Related Projects

### NotebookLM Python API

This repository's YouTube to NotebookLM skill integrates with the official [NotebookLM Python API](https://github.com/teng-lin/notebooklm-py):

- **Official Repository:** https://github.com/teng-lin/notebooklm-py
- **PyPI Package:** https://pypi.org/project/notebooklm-py/
- **Documentation:** https://github.com/teng-lin/notebooklm-py/tree/main/docs

The NotebookLM Python API also provides its own Claude Code skill that you can install separately:

```bash
pip install notebooklm-py
notebooklm skill install
```

This enables natural language commands in Claude Code like "create a podcast about X" or "/notebooklm generate video".

## 🤝 Contributing

Contributions are welcome! If you have a useful Claude Code skill you'd like to share:

1. **Create a new directory** for your skill (e.g., `Your Skill Name/`)
2. **Include the following files:**
   - Implementation script(s) or code
   - `README.md` or `setup.md` with installation and usage instructions
   - Example usage and documentation
3. **Follow the existing structure:**
   - Keep skill files organized in their own directories
   - Include clear documentation
   - Add your skill to this README's "Available Skills" section

### Skill Development Guidelines

- **Clear naming:** Use descriptive, lowercase names with hyphens (e.g., `yt-search`)
- **Documentation:** Include setup instructions, usage examples, and troubleshooting
- **Error handling:** Provide helpful error messages and installation guidance
- **Dependencies:** Clearly list all required packages and installation commands

## 📝 Skill Ideas

Have an idea for a useful skill? Here are some suggestions:

- 🔍 Web scraping and data extraction
- 📊 Data analysis and visualization
- 🔧 Development tools and utilities
- 📚 Documentation generators
- 🎨 Code formatters and linters
- 🌐 API integrations
- 📧 Email and notification tools
- 🗄️ Database query tools
- 📁 File operations and management
- 🔐 Security and encryption tools

## 🐛 Troubleshooting

### General Issues

**Skill not recognized:**
- Verify the skill file is in `%USERPROFILE%\.claude\commands\` (Windows) or `~/.claude/commands/` (macOS/Linux)
- Check that the file has the correct `.md` extension
- Restart Claude Code if needed

**Dependencies missing:**
- Check the skill's documentation for required packages
- Install missing dependencies: `pip install <package-name>`

**Script execution errors:**
- Verify Python is installed and in your PATH
- Check script permissions (especially on macOS/Linux)
- Review error messages for specific issues

For skill-specific issues, see the individual skill documentation.

## 📄 License

This repository contains various skills with their own licenses. Please check individual skill directories for license information.

## 🙏 Acknowledgments

- Built for [Claude Code](https://claude.ai/code) by Anthropic
- Skills use various open-source tools and libraries (see individual skill documentation)
- [NotebookLM Python API](https://github.com/teng-lin/notebooklm-py) by [teng-lin](https://github.com/teng-lin) - Used in the YouTube to NotebookLM integration

## 📞 Support

- **Issues:** Open an issue in this repository for bugs or feature requests
- **Questions:** Check individual skill documentation first
- **Contributions:** Pull requests are welcome!

---

**Happy coding with Claude Code! 🚀**
