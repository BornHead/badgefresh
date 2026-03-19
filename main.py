#!/usr/bin/env python3
import argparse
import re
import sys
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

BADGE_RE = re.compile(r'!\[[^\]]*\]\((https?://[^)]+)\)')


def check(url):
    try:
        req = Request(url, headers={'User-Agent': 'BadgeFresh/0.1'})
        with urlopen(req, timeout=8) as resp:
            return resp.status >= 400, resp.status
    except HTTPError as e:
        return True, e.code
    except URLError:
        return True, 'unreachable'


def main():
    parser = argparse.ArgumentParser(description='Check README badge freshness')
    parser.add_argument('readme', help='Path to README.md')
    args = parser.parse_args()
    content = open(args.readme, 'r', encoding='utf8').read()
    urls = BADGE_RE.findall(content)
    broken = []
    suspicious = []
    for url in urls:
        is_broken, status = check(url)
        if is_broken:
            broken.append((url, status))
        if 'old-owner' in url or 'old-repo' in url:
            suspicious.append(url)
    print(f'found_badges: {len(urls)}')
    print(f'broken: {len(broken)}')
    print(f'suspicious: {len(suspicious)}')
    for url, _ in broken[:10]:
        print(f'- broken: {url}')
    for url in suspicious[:10]:
        print(f'- suspicious: {url}')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
