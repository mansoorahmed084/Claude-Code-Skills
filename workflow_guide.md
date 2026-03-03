# Complete Workflow: YouTube Search → NotebookLM Analysis → Infographic

## Step 1: Install NotebookLM (if not already installed)

```bash
pip install notebooklm-py
pip install "notebooklm-py[browser]"
playwright install chromium
```

## Step 2: Authenticate with NotebookLM

```bash
notebooklm login
notebooklm auth check
```

## Step 3: Search YouTube and Add to NotebookLM

Use the integrated script:

```bash
cd "C:\temp\AI\Claude Code Skills\YouTube to NotebookLM"
python yt_to_notebooklm.py "Claude Code Skills" --count 10 --notebook "Top Claude Code Skills Analysis"
```

This will:
- Search YouTube for "Claude Code Skills" (10 videos)
- Create a notebook titled "Top Claude Code Skills Analysis"
- Add all videos as sources
- Wait for processing

## Step 4: Get Analysis from NotebookLM

Once sources are processed, ask for analysis:

```bash
notebooklm ask "Analyze the top Claude Code skills mentioned in these videos. What are the most important skills, their use cases, and why they're valuable?" -n <notebook_id>
```

Or use the notebook ID from step 3 and ask Claude Code to:
```
Ask NotebookLM to analyze the top Claude Code skills from the notebook
```

## Step 5: Generate Handwritten/Blueprint Style Infographic

For a handwritten/blueprint style, NotebookLM doesn't have that exact style, but you can use:

**Option A: Use a custom style description**
```bash
notebooklm generate infographic -n <notebook_id> --orientation landscape --detail detailed
```

Then ask NotebookLM to create it with specific instructions:
```bash
notebooklm ask "Create an infographic in a handwritten blueprint style showing the top Claude Code skills analysis. Make it look like architectural blueprints or hand-drawn technical diagrams." -n <notebook_id>
```

**Option B: Generate and customize**
```bash
# Generate infographic
notebooklm generate infographic -n <notebook_id> --orientation landscape --detail detailed --output ./claude-skills-infographic.png

# Wait for completion
notebooklm artifact wait <task_id> -n <notebook_id>

# Download
notebooklm download infographic ./claude-skills-infographic.png -a <task_id> -n <notebook_id>
```

## Alternative: One-Command Workflow

Once everything is set up, you can use the integrated script with generation:

```bash
python yt_to_notebooklm.py "Claude Code Skills" \
  --count 10 \
  --notebook "Top Claude Code Skills Analysis" \
  --generate infographic \
  --orientation landscape \
  --detail detailed \
  --output ./claude-skills-blueprint.png
```

## Using in Claude Code

You can also do this directly in Claude Code using the skills:

1. **Search YouTube:**
   ```
   /yt-search Claude Code Skills --count 10
   ```

2. **Add to NotebookLM and generate:**
   ```
   /yt-to-notebooklm Claude Code Skills --count 10 --generate infographic --output ./skills-infographic.png
   ```

3. **Ask for analysis:**
   ```
   Use NotebookLM to analyze the top Claude Code skills from the notebook and create a handwritten blueprint style infographic
   ```

## Video URLs Found

Here are the 10 videos that were found:

1. https://www.youtube.com/watch?v=sduaTkhIm_w - How to Build Claude Skills that Generate Revenue
2. https://www.youtube.com/watch?v=zKBPwDpBfhs - Master 95% of Claude Code Skills in 28 Minutes
3. https://www.youtube.com/watch?v=bjdBVZa66oU - What are skills? (Official Claude)
4. https://www.youtube.com/watch?v=LlFgLsffbBs - The ONLY Claude Code Tutorial You'll Ever Need
5. https://www.youtube.com/watch?v=vIUJ4Hd7be0 - Claude Code Skills - The Only Tutorial You Need
6. https://www.youtube.com/watch?v=AzmnaoVP8sk - 1,600+ Hours of Learning Claude Code
7. https://www.youtube.com/watch?v=fOxC44g8vig - Claude Agent Skills Explained (Anthropic)
8. https://www.youtube.com/watch?v=TbZjOrrZIVk - Claude Code Skills are the Future of Frontend
9. https://www.youtube.com/watch?v=6EFOT6hjvagu - Claude Plugins & Skills Tutorial
10. https://www.youtube.com/watch?v=7s9Fnorg3eI - How to Actually Use Claude Code Skills
