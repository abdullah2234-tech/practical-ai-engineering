"""Build independent byte streams. Each input text file is one document."""
import argparse
import hashlib
import json
from pathlib import Path

def documents(source):
    if source:
        for split in ('train', 'dev', 'test'):
            for path in sorted((source / split).rglob('*.txt')):
                text = path.read_text(encoding='utf-8-sig')
                yield split, str(path.relative_to(source)), text
        return
    objects = 'chart form filter report window menu tab panel list icon'
    pairs = [('is broken', 'fix'), ('has an error', 'fix'),
             ('needs a check', 'test'), ('needs a review', 'test'),
             ('is missing', 'build'), ('needs adding', 'build')]
    for i, noun in enumerate(objects.split()):
        split = 'train' if i < 6 else 'dev' if i < 8 else 'test'
        for j, (issue, label) in enumerate(pairs):
            for prefix in ('my', 'the', 'our', 'this'):
                text = f'{prefix} {noun} {issue} -> {label}'
                yield split, f'{i}-{j}-{prefix}', text

def prepare(folder, source=None):
    folder.mkdir(parents=True, exist_ok=False)
    seen, counts = {}, dict(train=0, dev=0, test=0)
    sums = {key: hashlib.sha256() for key in counts}
    with (folder / 'records.jsonl').open('w', encoding='utf8') as log:
        for split, name, text in documents(source):
            cleaned = text.strip()
            if not cleaned:
                raise ValueError(f'Empty file: {name}')
            data = (cleaned + '\n').encode('utf8')
            digest = hashlib.sha256(data).hexdigest()
            if digest in seen:
                raise ValueError(f'Duplicate: {seen[digest]} and {name}')
            seen[digest] = name
            with (folder / (split + '.bin')).open('ab') as f:
                f.write(data)
            counts[split] += len(data)
            sums[split].update(data)
            row = [split, name, len(data), digest]
            log.write(json.dumps(row) + '\n')
    if not min(counts.values()):
        raise ValueError('Supply train, dev and test documents')
    info = {k: [counts[k], sums[k].hexdigest()] for k in counts}
    (folder / 'manifest.json').write_text(json.dumps(info, indent=2))
    print('Bytes:', counts)

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('folder', type=Path)
    p.add_argument('--source', type=Path)
    a = p.parse_args()
    prepare(a.folder, a.source)
