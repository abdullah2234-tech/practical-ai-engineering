"""Train a word model from scratch, then rank short programs."""
from collections import Counter
import math
import re
from pathlib import Path
from operations import OPS, candidates

HERE = Path(__file__).resolve().parent

def tokens(text):
    return re.findall(r'[a-z]+',text.lower())

def train(path=None):
    lines = (path or HERE/'train.tsv').read_text(encoding='utf8').splitlines()
    counts = {op:Counter() for op in OPS}
    examples = []
    for line in lines:
        op, phrase = line.split('\t')
        if op not in OPS or not tokens(phrase):
            raise ValueError('Check your operation and phrase')
        counts[op].update(tokens(phrase))
        examples.append((op,phrase))
    if not all(counts.values()):
        raise ValueError('Missing training phrases')
    vocabulary = set().union(*counts.values())
    return counts, vocabulary, examples

def evidence(model, request):
    counts, vocab, _ = model
    query = [w for w in tokens(request) if w in vocab]
    scores = {}
    for op,row in counts.items():
        denom = sum(row.values()) + len(vocab)
        scores[op] = sum(math.log((row[w]+1)/denom) for w in query)
    return scores

def retrieve(model, request, k=2):
    query = set(tokens(request))
    matches = []
    for op,phrase in model[2]:
        row = set(tokens(phrase))
        score = len(query & row)/len(query | row)
        if score:
            matches.append((round(score,3), op, phrase))
    return sorted(matches, reverse=True)[:k]

def ranked(model, job, depth=3, learned=True):
    scores = evidence(model, job['request'])
    def cost(steps):
        mean = sum(scores[x] for x in steps)/len(steps)
        return (len(steps), -mean if learned else 0, steps)
    paths = candidates(job['input'], job['output'], depth)
    return sorted(paths, key=cost)

if __name__ == '__main__':
    m = train()
    print('Phrases', len(m[2]), 'vocabulary', len(m[1]))
    print(retrieve(m, 'sum positive values'))
