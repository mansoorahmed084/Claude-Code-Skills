# MCP Usage for YouTube Transcript Extractor

This document describes how to use the YouTube Transcript Extractor with Model Context Protocol (MCP) servers.

## Overview

The YouTube Transcript Extractor can be integrated into MCP servers to provide transcript extraction capabilities to AI assistants and other MCP-compatible tools.

## MCP Tool Definition

Here's an example MCP tool definition for the transcript extractor:

```json
{
  "name": "extract_youtube_transcript",
  "description": "Extract transcript from a YouTube video or playlist. Fast, safe, and scalable - uses YouTube's existing transcripts (no audio download required).",
  "inputSchema": {
    "type": "object",
    "properties": {
      "url_or_id": {
        "type": "string",
        "description": "YouTube video URL, video ID, or playlist URL"
      },
      "output": {
        "type": "string",
        "description": "Output file path (for single video) or directory (for multiple videos/playlists). Optional."
      },
      "languages": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "Preferred language codes (e.g., ['en', 'es']). Optional - defaults to any available."
      },
      "rate_limit": {
        "type": "number",
        "description": "Delay between requests in seconds (default: 0.5). Lower = faster but riskier.",
        "default": 0.5
      },
      "workers": {
        "type": "number",
        "description": "Maximum concurrent requests (default: 5). Lower = safer, higher = faster.",
        "default": 5
      },
      "json_output": {
        "type": "boolean",
        "description": "Return results as JSON (default: false)",
        "default": false
      }
    },
    "required": ["url_or_id"]
  }
}
```

## Implementation Example

### Python MCP Server Example

```python
import subprocess
import json
from pathlib import Path

def extract_youtube_transcript(url_or_id: str, output: str = None, 
                              languages: list = None, rate_limit: float = 0.5,
                              workers: int = 5, json_output: bool = False):
    """
    Extract transcript from YouTube video or playlist.
    
    Args:
        url_or_id: YouTube URL, video ID, or playlist URL
        output: Output file or directory path
        languages: Preferred language codes
        rate_limit: Delay between requests
        workers: Concurrent workers
        json_output: Return JSON output
    
    Returns:
        Dict with transcript data or error information
    """
    script_path = Path(__file__).parent / "youtube_transcript_extractor.py"
    
    cmd = [
        "python",
        str(script_path),
        url_or_id
    ]
    
    if output:
        cmd.extend(["--output", output])
    
    if languages:
        cmd.extend(["--languages"] + languages)
    
    if rate_limit != 0.5:
        cmd.extend(["--rate-limit", str(rate_limit)])
    
    if workers != 5:
        cmd.extend(["--workers", str(workers)])
    
    if json_output:
        cmd.append("--json")
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout
        )
        
        if result.returncode != 0:
            return {
                "success": False,
                "error": result.stderr,
                "stdout": result.stdout
            }
        
        if json_output:
            return json.loads(result.stdout)
        else:
            return {
                "success": True,
                "output": result.stdout
            }
    
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": "Extraction timed out after 5 minutes"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
```

### JavaScript/TypeScript MCP Server Example

```typescript
import { exec } from 'child_process';
import { promisify } from 'util';
import * as path from 'path';

const execAsync = promisify(exec);

interface TranscriptOptions {
  urlOrId: string;
  output?: string;
  languages?: string[];
  rateLimit?: number;
  workers?: number;
  jsonOutput?: boolean;
}

async function extractYouTubeTranscript(options: TranscriptOptions): Promise<any> {
  const scriptPath = path.join(__dirname, 'youtube_transcript_extractor.py');
  
  const args = [scriptPath, options.urlOrId];
  
  if (options.output) {
    args.push('--output', options.output);
  }
  
  if (options.languages && options.languages.length > 0) {
    args.push('--languages', ...options.languages);
  }
  
  if (options.rateLimit !== undefined && options.rateLimit !== 0.5) {
    args.push('--rate-limit', options.rateLimit.toString());
  }
  
  if (options.workers !== undefined && options.workers !== 5) {
    args.push('--workers', options.workers.toString());
  }
  
  if (options.jsonOutput) {
    args.push('--json');
  }
  
  try {
    const { stdout, stderr } = await execAsync(`python ${args.join(' ')}`, {
      timeout: 300000  // 5 minutes
    });
    
    if (stderr) {
      return {
        success: false,
        error: stderr
      };
    }
    
    if (options.jsonOutput) {
      return JSON.parse(stdout);
    }
    
    return {
      success: true,
      output: stdout
    };
  } catch (error: any) {
    return {
      success: false,
      error: error.message
    };
  }
}
```

## Direct Python API Usage

You can also use the extractor directly as a Python module:

```python
from youtube_transcript_extractor import YouTubeTranscriptExtractor

# Initialize extractor
extractor = YouTubeTranscriptExtractor(
    rate_limit_delay=0.5,
    max_workers=5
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

## MCP Server Configuration

### Example MCP Server Config (JSON)

```json
{
  "mcpServers": {
    "youtube-transcript": {
      "command": "python",
      "args": [
        "-m",
        "mcp_server_youtube_transcript"
      ],
      "env": {
        "PYTHONPATH": "C:\\temp\\AI\\Claude Code Skills\\YouTube Transcript Extractor"
      }
    }
  }
}
```

### Example MCP Server Config (TypeScript)

```typescript
// mcp.config.ts
export default {
  servers: {
    'youtube-transcript': {
      command: 'python',
      args: [
        '-m',
        'mcp_server_youtube_transcript'
      ],
      env: {
        PYTHONPATH: 'C:\\temp\\AI\\Claude Code Skills\\YouTube Transcript Extractor'
      }
    }
  }
};
```

## Response Format

### Success Response (Single Video)

```json
{
  "success": true,
  "video_id": "dQw4w9WgXcQ",
  "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
  "transcript": [
    {
      "text": "Never gonna give you up",
      "start": 0.0,
      "duration": 2.5
    }
  ],
  "text": "Never gonna give you up...",
  "word_count": 1234,
  "entry_count": 456,
  "time_taken": 0.523,
  "saved_to": "transcript.json"
}
```

### Success Response (Batch)

```json
{
  "summary": {
    "total": 3,
    "successful": 2,
    "failed": 1,
    "total_time": 1.735,
    "avg_time_per_video": 0.578
  },
  "results": [
    {
      "success": true,
      "video_id": "video1",
      "word_count": 1234,
      "time_taken": 0.523
    },
    {
      "success": true,
      "video_id": "video2",
      "word_count": 2345,
      "time_taken": 0.612
    },
    {
      "success": false,
      "error": "No transcript found",
      "video_id": "video3"
    }
  ]
}
```

### Error Response

```json
{
  "success": false,
  "error": "No transcript found for video dQw4w9WgXcQ",
  "video_id": "dQw4w9WgXcQ",
  "time_taken": 0.123
}
```

## Best Practices

1. **Rate Limiting**: Use appropriate rate limits (0.5-2.0 seconds) to avoid getting blocked
2. **Concurrency**: Limit workers to 3-5 for safe operation
3. **Error Handling**: Always check the `success` field before accessing transcript data
4. **Timeouts**: Set reasonable timeouts (5 minutes for playlists, 30 seconds for single videos)
5. **Output Paths**: Use absolute paths or ensure relative paths are resolved correctly

## Integration with Claude Code

The transcript extractor is also available as a Claude Code skill (`/yt-transcript`). See `yt-transcript-skill-setup.md` for installation instructions.

## Troubleshooting

- **Import errors**: Ensure `youtube-transcript-api` is installed in the Python environment
- **Playlist errors**: Install `yt-dlp` for playlist support: `pip install yt-dlp`
- **Rate limit errors**: Increase `rate_limit` parameter or decrease `workers`
- **Timeout errors**: Increase timeout values for large playlists

## See Also

- [Setup Guide](yt-transcript-skill-setup.md) - Claude Code skill installation
- [README](README.md) - Full project documentation
- [Quick Start](QUICKSTART.md) - Quick usage examples
