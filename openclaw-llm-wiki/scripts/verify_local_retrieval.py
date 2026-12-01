#!/usr/bin/env python3
"""Local lexical retrieval receipt, not a semantic relevance judge. No writes/network."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote


def inside(root, name):
    path = (root / name).resolve()
    path.relative_to(root)
    if not path.is_file():
        raise ValueError("missing evidence file")
    return path


def verify(root, question, terms, page, source, source_quote):
    root = Path(root).resolve(strict=True)
    if not root.is_dir() or not question.strip() or not terms or any(not t.strip() for t in terms):
        raise ValueError("root, question and nonempty terms required")
    if not source_quote.strip():
        raise ValueError("source quote required")
    expected = inside(root, page)
    evidence = inside(root, source)
    if expected == evidence or expected.suffix != '.md':
        raise ValueError("distinct Markdown page and source required")
    # No shell, no --follow, no hidden files; fixed strings cannot inject regex/options.
    command = ['rg', '--no-config', '--files-with-matches', '--null', '--fixed-strings', '--glob', '*.md']
    for term in terms:
        command.extend(['-e', term])
    command.extend(['--', '.'])
    result = subprocess.run(command, cwd=root, capture_output=True, timeout=20)
    if result.returncode not in (0, 1):
        raise ValueError("local search failed")
    hits = set()
    for raw in result.stdout.decode('utf-8').split(chr(0)):
        if raw:
            hit = (root / raw).resolve()
            hit.relative_to(root)
            hits.add(hit)
    if expected not in hits:
        raise ValueError("expected page not retrieved")
    body = expected.read_text(encoding='utf-8')
    linked = False
    for target in re.findall(r'[]][(]([^)]+)[)]', body):
        if target.startswith(('https:', 'http:', '#')):
            continue
        candidate = (expected.parent / unquote(target.split('#')[0])).resolve()
        if candidate == evidence:
            candidate.relative_to(root)
            linked = True
    if not linked:
        raise ValueError("retrieved page does not link to expected local source")
    source_body = evidence.read_text(encoding='utf-8')
    if source_quote not in source_body:
        raise ValueError("source quote absent")
    return {
        'status': 'PASS_LEXICAL_AND_SOURCE_LINK',
        'question': question, 'terms': terms,
        'retrieved_page': str(expected.relative_to(root)),
        'source': str(evidence.relative_to(root)),
        'page_sha256': hashlib.sha256(expected.read_bytes()).hexdigest(),
        'source_sha256': hashlib.sha256(evidence.read_bytes()).hexdigest(),
        'source_quote_sha256': hashlib.sha256(source_quote.encode()).hexdigest(),
        'hit_count': len(hits), 'semantic_relevance': 'REQUIRES_HUMAN_OR_AGENT_READBACK',
        'network': False, 'embedding': False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', required=True)
    parser.add_argument('--question', required=True)
    parser.add_argument('--term', action='append', required=True)
    parser.add_argument('--page', required=True)
    parser.add_argument('--source', required=True)
    parser.add_argument('--source-quote', required=True)
    args = parser.parse_args()
    try:
        report = verify(args.root, args.question, args.term, args.page, args.source, args.source_quote)
    except (ValueError, OSError, UnicodeError, subprocess.TimeoutExpired):
        print(json.dumps({'status': 'FAIL', 'reason': 'retrieval or source verification failed'}))
        return 1
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
