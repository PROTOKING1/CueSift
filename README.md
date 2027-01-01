# CueSift

Turn local UTF-8 SRT or WebVTT subtitles into plain text for editing.
Python 3.9+ with the standard library only. Works offline.

## Quick start

Extract the archive and open a terminal in the CueSift folder.
On Windows run

    py cuesift.py sample.vtt transcript.txt --rolling
    py -m unittest -v

On Linux or macOS replace py with python3. Use a fresh output filename
each time. Existing files are never overwritten.

The sample produces

    Слышишь шаги?
    Они за дверью.

By default each cue becomes one line, including repeated speech.
Add --times to prefix each line with its original cue start.
Use --rolling for cumulative captions only. When consecutive cues touch
or overlap, it removes an exact match between the previous suffix and
the next prefix (up to 100 words). Intentional repeats can disappear.
Matching is sensitive to case and punctuation.

Use blank lines between cues. Formatting and speaker tags are stripped.
This is a basic text extractor, not a full WebVTT renderer.
No downloads, speech recognition or accounts are involved.

## Contributing

Include a minimal synthetic subtitle example, expected output and a
regression test with parser changes. Avoid sharing private transcripts.
