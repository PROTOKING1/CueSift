"""Convert local subtitle files to readable transcripts."""
import argparse
import html
import re
from pathlib import Path

TIME = r'(?:(\d{2,}):)?([0-5]\d):([0-5]\d)[.,](\d{3})'
LINE = re.compile(TIME + r'\s+-->\s+' + TIME + r'(?:\s+.*)?')


def millis(fields):
    h, m, s, ms = (int(x or 0) for x in fields)
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def convert(data, rolling=False, times=False):
    data = data.lstrip('\ufeff').replace('\r\n', '\n').replace('\r', '\n')
    previous, end, output = [], -1, []
    for block in re.split(r'\n[ \t]*\n+', data.strip()):
        lines = block.strip().splitlines()
        if not lines or lines[0].split()[0] in ('WEBVTT', 'STYLE', 'NOTE', 'REGION'):
            continue
        i = 0 if '-->' in lines[0] else 1
        match = LINE.fullmatch(lines[i].strip()) if i < len(lines) else None
        if not match:
            raise ValueError('Invalid cue near ' + lines[0][:50])
        start, stop = millis(match.groups()[:4]), millis(match.groups()[4:])
        if stop <= start:
            raise ValueError('Cue duration must be positive')
        raw = ' '.join(lines[i+1:])
        words = html.unescape(re.sub(r'<(?:/?[a-zA-Z]|\d{2}:)[^>]*>', '', raw)).split()
        skip = 0
        if rolling and start <= end:
            for n in range(min(len(previous), len(words), 100), 0, -1):
                if previous[-n:] == words[:n]:
                    skip = n
                    break
        if words[skip:]:
            label = '[' + match.group().split()[0] + '] ' if times else ''
            output.append(label + ' '.join(words[skip:]))
        previous, end = words, stop
    if not output:
        raise ValueError('No subtitle text found')
    return '\n'.join(output) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    parser.add_argument('--rolling', action='store_true', help='trim overlapping words')
    parser.add_argument('--times', action='store_true', help='keep start times')
    args = parser.parse_args()
    try:
        result = convert(args.source.read_text(encoding='utf-8-sig'), args.rolling, args.times)
        with args.destination.open('x', encoding='utf-8') as out:
            out.write(result)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
