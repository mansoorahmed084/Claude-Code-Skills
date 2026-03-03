# YouTube Transcript Extractor

Fast, scalable, and safe extraction of YouTube transcripts using YouTube's existing transcripts. **No audio download required** - directly accesses YouTube's auto-generated transcripts via their API.

## Features

- ⚡ **Fast**: Uses YouTube's existing transcripts (no audio processing)
- 🔒 **Safe**: Built-in rate limiting to avoid getting blocked
- 📈 **Scalable**: Batch processing with concurrent requests
- 📋 **Playlist Support**: Extract transcripts from entire playlists
- ⏱️ **Timing**: Shows time taken for each extraction
- 🌍 **Multi-language**: Supports multiple language preferences
- 💾 **Export**: Save transcripts as JSON files
- 🎯 **Flexible**: Works with YouTube URLs, video IDs, or playlist URLs

## Installation

```bash
pip install -r requirements.txt
```

Or install directly:
```bash
pip install youtube-transcript-api
```

**For playlist support**, also install yt-dlp:
```bash
pip install yt-dlp
```

## Usage

### Single Video

```bash
# Basic usage
python youtube_transcript_extractor.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Save to file
python youtube_transcript_extractor.py "dQw4w9WgXcQ" -o transcript.json

# Specific language
python youtube_transcript_extractor.py "video_url" --languages en es
```

### Playlist Support

```bash
# Extract transcripts from entire playlist (requires yt-dlp)
python youtube_transcript_extractor.py "https://www.youtube.com/playlist?list=PLxxx" -d transcripts/

# Mix of playlists and individual videos
python youtube_transcript_extractor.py playlist_url video_url1 video_url2 -d transcripts/
```

### Multiple Videos (Batch Processing)

```bash
# Process multiple videos
python youtube_transcript_extractor.py url1 url2 url3 -d transcripts/

# Custom rate limiting (slower but safer)
python youtube_transcript_extractor.py url1 url2 --rate-limit 1.0 --workers 3

# JSON output
python youtube_transcript_extractor.py url1 url2 --json
```

## Command Line Options

```
positional arguments:
  videos                YouTube URLs, video IDs, or playlist URLs (one or more)
                        Playlist support requires yt-dlp to be installed

optional arguments:
  -h, --help            show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Output file path (single video) or directory (multiple videos)
  -l LANGUAGES [LANGUAGES ...], --languages LANGUAGES [LANGUAGES ...]
                        Preferred language codes (e.g., en en-US es)
  --rate-limit RATE_LIMIT
                        Delay between requests in seconds (default: 0.5)
  --workers WORKERS     Maximum concurrent requests (default: 5)
  --no-progress         Don't show progress updates
  --json                Output results as JSON
```

## How It Works

This tool uses the `youtube-transcript-api` library which directly accesses YouTube's auto-generated transcripts through their internal API. This is:

1. **Fast**: No need to download or process audio files
2. **Safe**: Uses official YouTube endpoints (not scraping)
3. **Reliable**: Works with YouTube's existing infrastructure

### Rate Limiting

The tool includes built-in rate limiting to prevent getting blocked:
- Default delay: 0.5 seconds between requests
- Adjustable via `--rate-limit` parameter
- Lower values = faster but higher risk
- Higher values = slower but safer

### Concurrency

- Default: 5 concurrent workers
- Adjustable via `--workers` parameter
- Lower values = safer (less likely to trigger rate limits)
- Higher values = faster but may get blocked

## Example Output

### Single Video
```
✅ Successfully extracted transcript!
   Video ID: dQw4w9WgXcQ
   URL: https://www.youtube.com/watch?v=dQw4w9WgXcQ
   Words: 1,234
   Entries: 456
   Time taken: 0.523s
   Saved to: transcript.json

📝 Transcript preview (first 500 chars):
   Never gonna give you up, never gonna let you down...
```

### Batch Processing
```
📹 Processing 3 video(s)...
⚙️  Rate limit: 0.5s delay, 5 concurrent workers

✅ [1/3] dQw4w9WgXcQ (1,234 words, 0.523s)
✅ [2/3] abc123xyz45 (2,345 words, 0.612s)
❌ [3/3] invalid_id: No transcript found

============================================================
📊 Batch Processing Summary
============================================================
   Total videos: 3
   ✅ Successful: 2
   ❌ Failed: 1
   ⏱️  Total time: 1.735s
   ⚡ Avg time per video: 0.578s

💾 Transcripts saved to: transcripts/
```

## Programmatic Usage

```python
from youtube_transcript_extractor import YouTubeTranscriptExtractor

# Initialize extractor
extractor = YouTubeTranscriptExtractor(
    rate_limit_delay=0.5,  # Delay between requests
    max_workers=5           # Concurrent requests
)

# Single video
result = extractor.get_transcript_single(
    "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    languages=['en'],
    output_file="transcript.json"
)

if result["success"]:
    print(f"Extracted {result['word_count']} words in {result['time_taken']}s")
    print(result["text"])

# Batch processing
urls = ["url1", "url2", "url3"]
batch_result = extractor.get_transcripts_batch(
    urls,
    languages=['en'],
    output_dir="transcripts/"
)

print(f"Processed {batch_result['summary']['successful']} videos")
```

## Safety Considerations

1. **Rate Limiting**: Default 0.5s delay helps avoid blocks
2. **Concurrent Workers**: Limited to 5 by default
3. **Error Handling**: Gracefully handles rate limits and unavailable videos
4. **No Audio Download**: Only accesses transcript data, not video/audio files

### Recommended Settings

- **Light usage** (1-10 videos): Default settings (0.5s delay, 5 workers)
- **Medium usage** (10-50 videos): `--rate-limit 1.0 --workers 3`
- **Heavy usage** (50+ videos): `--rate-limit 2.0 --workers 2`

## Limitations

- Only works with videos that have transcripts enabled
- Depends on YouTube's transcript availability
- Some videos may not have transcripts in your preferred language
- Rate limiting is necessary to avoid blocks

## Troubleshooting

### "No transcript found"
- The video may not have transcripts enabled
- Try without language preference: remove `--languages` flag
- Check if the video has subtitles on YouTube

### "Too many requests"
- Increase `--rate-limit` (e.g., `--rate-limit 2.0`)
- Decrease `--workers` (e.g., `--workers 2`)
- Wait a few minutes before retrying

### "Video unavailable"
- Check if the video exists and is accessible
- Some videos may be region-locked or private

## License

This tool uses the `youtube-transcript-api` library which is licensed under MIT.

## Credits

Built using [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api) - a Python library for accessing YouTube transcripts.
