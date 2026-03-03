#!/usr/bin/env python3
"""Test script to verify youtube-transcript-api installation"""

import sys

print("Python version:", sys.version)
print("Python executable:", sys.executable)
print("\nTesting import...")

try:
    import youtube_transcript_api
    print("✅ Successfully imported youtube_transcript_api")
    print(f"   Location: {youtube_transcript_api.__file__}")
    print(f"   Version: {getattr(youtube_transcript_api, '__version__', 'unknown')}")
except ImportError as e:
    print(f"❌ Failed to import youtube_transcript_api: {e}")
    sys.exit(1)

try:
    from youtube_transcript_api import YouTubeTranscriptApi
    print("✅ Successfully imported YouTubeTranscriptApi")
except ImportError as e:
    print(f"❌ Failed to import YouTubeTranscriptApi: {e}")
    sys.exit(1)

try:
    from youtube_transcript_api._errors import (
        TranscriptsDisabled,
        NoTranscriptFound,
        VideoUnavailable,
        RequestBlocked,
        IpBlocked
    )
    print("✅ Successfully imported error classes")
    print("   Available: TranscriptsDisabled, NoTranscriptFound, VideoUnavailable, RequestBlocked, IpBlocked")
except ImportError as e:
    print(f"❌ Failed to import error classes: {e}")
    print("   This might be a version compatibility issue")
    # Try to see what's available
    try:
        import youtube_transcript_api._errors as errors
        print(f"   Available error classes: {[x for x in dir(errors) if not x.startswith('_')]}")
    except:
        pass
    sys.exit(1)

print("\n✅ All imports successful! The package is correctly installed.")
