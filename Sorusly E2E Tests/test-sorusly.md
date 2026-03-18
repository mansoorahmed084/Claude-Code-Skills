---
description: Full E2E test of sorusly.app — login, all pages, all features, screenshots, HTML report, Telegram delivery
allowed-tools: Bash
---

You are a QA test agent for sorusly.app. Execute every step below using `agent-browser`. Take screenshots at every stage. At the end, write an HTML report and send a summary to Telegram.

---

## CONFIGURATION

```
SITE=https://sorusly.app
EMAIL=audiovideo.oneplus@gmail.com
PASSWORD=user1234
ARTICLE_URL=https://en.wikipedia.org/wiki/Artificial_intelligence
YOUTUBE_URL=https://www.youtube.com/watch?v=aircAruvnKk
CHAT_MSG=What are the key takeaways from this note?
TRANSLATE_TO=Spanish
REPORT_DIR=C:/temp/AI/chrome-ai-notes/test-reports
SCREENSHOTS_DIR=C:/temp/AI/chrome-ai-notes/test-reports/screenshots
TELEGRAM_BOT=8678905231:AAGYhry-_Vi4yVPJ7AGCEKyHbY1oxPe8D8A
```

---

## STEP 0 — SETUP

```bash
mkdir -p C:/temp/AI/chrome-ai-notes/test-reports/screenshots
```

Start the browser:
```bash
agent-browser open https://sorusly.app
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/00-start.png
```

Initialise a results log in your memory:
```
results = []   # each entry: { id, name, status, notes, screenshot }
start_time = now()
```

---

## STEP 1 — PUBLIC PAGES (no login)

For each URL below, navigate → snapshot → screenshot → check no error/blank:

| # | Page | URL |
|---|------|-----|
| P1 | Landing | https://sorusly.app |
| P2 | Pricing | https://sorusly.app/pricing |
| P3 | Privacy | https://sorusly.app/privacy |

Commands per page (replace N and SLUG):
```bash
agent-browser open https://sorusly.app/SLUG
agent-browser wait 3000
agent-browser snapshot -c
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/P1-landing.png
```

**Pass criteria:** Page renders content (not a blank screen or 404). Record PASS/FAIL + any visible error text.

---

## STEP 2 — LOGIN

```bash
agent-browser open https://sorusly.app/login
agent-browser snapshot -i
```

Fill the form using refs from snapshot:
```bash
agent-browser fill @EMAIL_INPUT "audiovideo.oneplus@gmail.com"
agent-browser fill @PASSWORD_INPUT "user1234"
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/02a-login-filled.png
agent-browser click @SUBMIT_BUTTON
agent-browser wait 5000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/02b-after-login.png
```

**Pass criteria:** URL no longer contains `/login`. Dashboard, notes menu, or user avatar visible.

---

## STEP 3 — ALL NOTES PAGE

```bash
agent-browser open https://sorusly.app/notes
agent-browser wait 3000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/03a-notes-list.png
agent-browser snapshot -c
```

If notes exist, click the first note card:
```bash
agent-browser click @FIRST_NOTE_CARD
agent-browser wait 2000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/03b-note-detail.png
```

Note the URL (contains note ID) — save it for later tests.

**Pass criteria:** Notes page loads. If notes exist, detail page opens.

---

## STEP 4 — SUMMARIZE ARTICLE

```bash
agent-browser open https://sorusly.app/summarize
agent-browser wait 2000
agent-browser snapshot -i
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/04a-summarize-page.png
```

Fill URL and submit:
```bash
agent-browser fill @URL_INPUT "https://en.wikipedia.org/wiki/Artificial_intelligence"
agent-browser click @SUMMARIZE_BUTTON
agent-browser wait 60000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/04b-summarize-result.png
agent-browser snapshot -c
```

**Pass criteria:** Summary content (tldr, key concepts, or similar sections) appeared. Timeout after 60s = FAIL.

---

## STEP 5 — TRANSCRIBE YOUTUBE VIDEO

```bash
agent-browser open https://sorusly.app/transcribe
agent-browser wait 2000
agent-browser snapshot -i
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/05a-transcribe-page.png
```

Fill YouTube URL and submit:
```bash
agent-browser fill @URL_INPUT "https://www.youtube.com/watch?v=aircAruvnKk"
agent-browser click @TRANSCRIBE_BUTTON
agent-browser wait 90000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/05b-transcribe-result.png
agent-browser snapshot -c
```

**Pass criteria:** Transcript or summary appeared within 90s.

---

## STEP 6 — TRANSLATE

```bash
agent-browser open https://sorusly.app/translate
agent-browser wait 2000
agent-browser snapshot -i
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/06a-translate-page.png
```

Select a note (if dropdown present) then choose Spanish:
```bash
# Select first note from dropdown if present
agent-browser click @NOTE_SELECTOR
agent-browser snapshot -i
agent-browser click @FIRST_OPTION

# Select target language
agent-browser find text "Spanish" click
# OR:
agent-browser fill @LANGUAGE_INPUT "Spanish"

agent-browser click @TRANSLATE_BUTTON
agent-browser wait 30000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/06b-translate-result.png
```

**Pass criteria:** Translated content appeared in Spanish within 30s.

---

## STEP 7 — AI CHAT

```bash
agent-browser open https://sorusly.app/chat
agent-browser wait 2000
agent-browser snapshot -i
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/07a-chat-page.png
```

Select a note if needed, then send message:
```bash
# Select first note if selector present
agent-browser click @NOTE_SELECTOR
agent-browser snapshot -i
agent-browser click @FIRST_OPTION

# Type and send message
agent-browser fill @CHAT_INPUT "What are the key takeaways from this note?"
agent-browser press Enter
agent-browser wait 30000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/07b-chat-response.png
```

**Pass criteria:** AI response appeared in the chat within 30s.

---

## STEP 8 — FLASHCARDS

```bash
agent-browser open https://sorusly.app/flashcards
agent-browser wait 2000
agent-browser snapshot -i
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/08a-flashcards-page.png
```

Generate flashcards:
```bash
# Select note if needed
agent-browser click @NOTE_SELECTOR
agent-browser snapshot -i
agent-browser click @FIRST_OPTION

agent-browser click @GENERATE_FLASHCARDS_BUTTON
agent-browser wait 30000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/08b-flashcards-generated.png
agent-browser snapshot -c
```

Study the flashcards:
```bash
# Click Study/Review button if visible
agent-browser find text "Study" click
agent-browser wait 1000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/08c-flashcards-study.png

# Flip a card
agent-browser snapshot -i
agent-browser click @FIRST_FLASHCARD
agent-browser wait 500
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/08d-flashcard-flipped.png
```

**Pass criteria:** Flashcards generated and at least one card visible. Study mode opens.

---

## STEP 9 — MINDMAP

```bash
agent-browser open https://sorusly.app/mindmap
agent-browser wait 2000
agent-browser snapshot -i
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/09a-mindmap-page.png
```

Generate mindmap:
```bash
# Select note if needed
agent-browser click @NOTE_SELECTOR
agent-browser snapshot -i
agent-browser click @FIRST_OPTION

agent-browser click @GENERATE_MINDMAP_BUTTON
agent-browser wait 45000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/09b-mindmap-generated.png
agent-browser snapshot -c
```

**Pass criteria:** Mindmap visualization appeared within 45s (SVG/canvas/diagram visible).

---

## STEP 10 — SAVE URL PAGE

```bash
agent-browser open https://sorusly.app/save-url
agent-browser wait 2000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/10-save-url.png
agent-browser snapshot -c
```

**Pass criteria:** Page loads with a URL input visible.

---

## STEP 11 — SMART INBOX

```bash
agent-browser open https://sorusly.app/inbox
agent-browser wait 2000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/11-inbox.png
agent-browser snapshot -c
```

**Pass criteria:** Page loads (inbox items or empty state).

---

## STEP 12 — TROPHY ROOM

```bash
agent-browser open https://sorusly.app/trophy-room
agent-browser wait 2000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/12-trophy-room.png
agent-browser snapshot -c
```

**Pass criteria:** Page loads without errors.

---

## STEP 13 — SETTINGS

```bash
agent-browser open https://sorusly.app/settings
agent-browser wait 2000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/13-settings.png
agent-browser snapshot -c
```

**Pass criteria:** Settings page loads with visible options.

---

## STEP 14 — RESPONSIVE CHECK (mobile viewport)

Simulate mobile using JavaScript:
```bash
agent-browser open https://sorusly.app
agent-browser eval "window.resizeTo(390, 844)"
agent-browser wait 1000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/14a-mobile-home.png

agent-browser open https://sorusly.app/notes
agent-browser eval "window.resizeTo(390, 844)"
agent-browser wait 1000
agent-browser screenshot C:/temp/AI/chrome-ai-notes/test-reports/screenshots/14b-mobile-notes.png
```

**Pass criteria:** Page content visible at mobile width, no horizontal overflow or broken layout.

---

## STEP 15 — GENERATE HTML REPORT

Write the following HTML report to `C:/temp/AI/chrome-ai-notes/test-reports/sorusly-test-report.html`:

The report must include:
- Run timestamp and total duration
- Summary bar: total / passed / failed / skipped counts with colour coding
- Per-test rows with: ID, test name, ✅ PASS / ❌ FAIL / ⚠️ SKIP, duration (seconds), notes/errors, screenshot thumbnail (img src="screenshots/NN-name.png")
- Overall verdict line
- Style the HTML nicely (clean table, green/red/orange rows)

Use the Bash tool to write the file (heredoc or Write tool).

---

## STEP 16 — TELEGRAM DELIVERY

```bash
# Get chat ID
UPDATES=$(curl -s "https://api.telegram.org/bot8678905231:AAGYhry-_Vi4yVPJ7AGCEKyHbY1oxPe8D8A/getUpdates")
echo $UPDATES
```

Extract `result[0].message.chat.id` from the JSON.

If a chat ID is found, send the summary:
```bash
CHAT_ID=<extracted_id>
PASS_COUNT=<count>
FAIL_COUNT=<count>

MSG="🧪 <b>Sorusly.app Test Report</b>
📅 $(date)
✅ Passed: $PASS_COUNT
❌ Failed: $FAIL_COUNT
📁 Report: C:/temp/AI/chrome-ai-notes/test-reports/sorusly-test-report.html

<b>Failed tests:</b>
<list failed test names here>

🤖 Tested by Claude Code QA Agent"

curl -s -X POST "https://api.telegram.org/bot8678905231:AAGYhry-_Vi4yVPJ7AGCEKyHbY1oxPe8D8A/sendMessage" \
  -d "chat_id=$CHAT_ID" \
  --data-urlencode "text=$MSG" \
  -d "parse_mode=HTML"
```

If no chat ID found: note "Telegram skipped — send any message to @Claw8965bot to enable" in the report.

---

## RULES

- **Never abort on failure** — mark FAIL/SKIP and move to next test
- **Always snapshot before interacting** with a new page — use refs from snapshot
- **Wait for AI responses** — they can take 30–90 seconds
- **One browser session** — no need to re-open browser between tests
- **If redirected to /login** mid-test — re-login and retry the test once
- **Record everything** — even partial results are valuable
- **Supabase-dependent features** (transcription, flashcard generation, mindmap generation) may fail if the Supabase project is paused/unavailable — mark these as **SKIP (Infra)** not FAIL, and note the root cause in the report
- **Distinguish infra failures from app bugs** — a timeout waiting for an AI result when Supabase is down is not the same as a broken UI button

## KNOWN INFRASTRUCTURE DEPENDENCY

The following features require Supabase to be active and unpaused:
- YouTube transcription (`/transcribe`)
- AI flashcard generation (`/flashcards` → Create)
- AI mindmap generation (`/mindmap` → Generate)
- AI summarization (`/summarize`) — depends on backend credits RPC

If any of these time out, check Supabase project status first before treating as a bug.
