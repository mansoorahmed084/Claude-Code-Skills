# Quick Start Guide

## Installation

```bash
cd "c:\temp\AI\Claude Code Skills\YouTube Transcript Extractor"
pip install -r requirements.txt
```

## Basic Usage

### Extract transcript from a single video

```bash
python youtube_transcript_extractor.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

### Save transcript to file

```bash
python youtube_transcript_extractor.py "dQw4w9WgXcQ" -o my_transcript.json
```

### Process multiple videos

```bash
python youtube_transcript_extractor.py url1 url2 url3 -d transcripts/
```

### Extract from playlist (requires yt-dlp)

```bash
# Install yt-dlp first: pip install yt-dlp
python youtube_transcript_extractor.py "https://www.youtube.com/playlist?list=PLxxx" -d transcripts/
```

## Key Features

✅ **Fast**: Extracts transcripts in seconds (uses YouTube's existing transcripts)  
✅ **Safe**: Built-in rate limiting prevents blocking  
✅ **Scalable**: Batch processing with concurrent requests  
✅ **Timing**: Shows time taken for each extraction  
✅ **No Audio Download**: Only accesses transcript data  

## Example Output

```
✅ Successfully extracted transcript!
   Video ID: dQw4w9WgXcQ
   URL: https://www.youtube.com/watch?v=dQw4w9WgXcQ
   Words: 1,234
   Entries: 456
   Time taken: 0.523s
```

## Safety Settings

For heavy usage (50+ videos), use safer settings:

```bash
python youtube_transcript_extractor.py url1 url2 ... --rate-limit 2.0 --workers 2
```

## See Also

- Full documentation: `README.md`
- Example code: `example_usage.py`
