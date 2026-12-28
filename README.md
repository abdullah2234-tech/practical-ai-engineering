![Practical AI Engineering by Muhammad Abdullah Khan. Two volumes and 103 workshops.](series.svg)

<p align="center">
  <a href="volume-1/book/start.md"><strong>Start reading</strong></a> &nbsp; · &nbsp;
  <a href="https://github.com/abdullah2234-tech/practical-ai-engineering/releases/latest"><strong>Download both volumes</strong></a> &nbsp; · &nbsp;
  <a href="#try-a-five-minute-experiment"><strong>Try a lab</strong></a> &nbsp; · &nbsp;
  <a href="CONTRIBUTING.md"><strong>Contribute</strong></a>
</p>

**How the agent works** · Volume II searches combinations of **24 reviewed Python operations**. It uses **no LLM**. A small word model ranks the candidates. A failed review adds a test case to the current search without retraining the model. The Transformer you train in Volume I is a separate project.

[![Replay of three Python candidates on the same input. The first returns 5, the second returns 3 and filtering positive numbers before summing returns 7.](assets/agent-repair.gif)](#try-a-five-minute-experiment)

*The same input, three programs.* This replay runs each candidate on `[-2, 3, 4]` for comparison. In the actual search, the second candidate already fails an earlier example. [Run the experiment](#try-a-five-minute-experiment).

## Choose your volume

| Choose a starting point | Read online | Take it offline |
| --- | --- | --- |
| **I · From Python to Language Models**<br>Beginner · 350 pages · 73 workshops | [First lesson](volume-1/book/ch01.md) · [All chapters](volume-1/README.md) | [PDF](volume-1/Practical-AI-Engineering.pdf) · [Complete kit](https://github.com/abdullah2234-tech/practical-ai-engineering/releases/latest/download/Practical-AI-Engineering-Vol-I.zip) |
| **II · Building Autonomous Agents**<br>Python basics · 151 pages · 30 workshops | [First order](volume-2/book/ch01.md) · [All chapters](volume-2/README.md) | [PDF](volume-2/Practical-AI-Engineering-Vol-II.pdf) · [Complete kit](https://github.com/abdullah2234-tech/practical-ai-engineering/releases/latest/download/Practical-AI-Engineering-Vol-II.zip) |

Each kit includes the book, editable chapters, exercises, solutions, tests and study plans. Extract the two kits in separate folders. The first labs run with Python 3.12 alone. Install NumPy and PyTorch for the later lessons in Volume I.

## Try a five-minute experiment

**Can a program pass two examples and still be wrong?** Ask the agent to add only positive numbers. The examples `[2, 3]` and `[4]` make a plain sum look correct. A reviewer tries `[-2, 3, 4]`. The program returns **5**. The requirement says **7**.

The agent writes this patch during the [counter experiment](volume-2/briefs/counter.json).

```diff
 def solve(x):
     v = x
+    v = [a for a in v if a > 0]
     v = sum(v)
     return v
```

Run the experiment from the repository root. If you downloaded the Volume II kit, open its `course` folder and skip the first line.

```sh
cd volume-2
python studio.py run briefs/counter.json
python studio.py run briefs/studio.json
python verify.py
```

Follow the decision through the [word model](volume-2/learner.py), [developer](volume-2/developer.py) and [review log](volume-2/ledger.py). The developer searches combinations of 24 reviewed operations. It writes small Python functions and tests them locally. Use trusted examples on one machine.

## Find your next lesson

| I want to… | Open this |
| --- | --- |
| Write my first Python program | [Setup](volume-1/SETUP.md) · [Day 1](volume-1/examples/01_example.py) |
| See why attention works | [Chapter 8](volume-1/book/ch08.md) · [Calculate it in Python](volume-1/extras/attention.py) |
| Train and resume a model | [Training guide](volume-1/projects/README.md) · [Transformer](volume-1/projects/model.py) |
| Run a local agent team | [Setup](volume-2/SETUP.md) · [Office queue](volume-2/book/ch08.md) · [Capstone](volume-2/capstone/README.md) |
| Study a little each day | 365 sessions per volume · [Volume I](volume-1/journal.csv) · [Volume II](volume-2/journal.csv) |
| Take the fast track | 90 days per volume · [Volume I](volume-1/fast-track.csv) · [Volume II](volume-2/fast-track.csv) |

## What the tests showed

- **Language model** · The small desk model completed 47 of 48 synthetic requests exactly. The [experiment log](volume-1/RESULTS.md) also shows the missed example. The largest configuration ran for one update to check execution.
- **Agent team** · On [six classroom orders](volume-2/records/measured.csv), learned ranking checked 365 candidates compared with 877 in plain order. Both completed three orders. The other three stayed on hold.

[Windows Server 2025 CPU tests](https://github.com/abdullah2234-tech/practical-ai-engineering/actions/runs/52253361882) passed on Python 3.12.10. The run checked both volumes, including a short training restart and the repaired function. The original measurements used Linux CPU. Windows 10 and 11 desktops, GPU and macOS remain untested. You can reproduce the checks in each volume using `python verify.py` and `python -m unittest discover -s tests`.

## About this project

Written by [Muhammad Abdullah Khan](https://github.com/abdullah2234-tech) with assistance from ChatGPT. Found a mistake? [Open an issue](https://github.com/abdullah2234-tech/practical-ai-engineering/issues) with the chapter, your input and the result you expected.

**Code and tests** · [MIT](LICENSE-CODE.txt) &nbsp; **Books and diagrams** · [CC BY-NC 4.0](LICENSE-BOOK.md)
