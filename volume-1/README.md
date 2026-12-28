# Practical AI Engineering

**From Python to Language Models**  
Muhammad Abdullah Khan · English edition · 365 days · 73 workshops

Start with a print statement. Build a small help desk, train a classifier with Python, then train your own byte-level Transformer using PyTorch. Finish by connecting a trained classifier to a local review log. The exercises use invented requests. There are no API keys or pretrained model downloads.

[Read the 350-page PDF](Practical-AI-Engineering.pdf) · [Start here](book/start.md) · [Installation](SETUP.md) · [Project files](projects/README.md) · [Results](RESULTS.md)

## Choose your path

This first volume is for complete beginners and programmers moving into machine learning. Use [365 short sessions](journal.csv) or [90 intensive days](fast-track.csv). Begin with [a real model output and both study plans](book/start.md). The six-page attention walkthrough in [Chapter 8](book/ch08.md) also runs in plain Python with the command below.

~~~text
python extras/attention.py
~~~

## Get started

Download the ZIP and extract it. Open a terminal in the folder containing day.py. Read [Setup](SETUP.md) if this is your first Python program. Start with these commands.

~~~text
python day.py 1
python day.py 1 --run
~~~

Use day numbers from 1 to 365. The daily guide can show the supplied answer with --answer. On build days --run shows the original example as a starting point. Write your own program in my_work and run it directly. Use [journal.csv](journal.csv) to keep track of your predictions and tests. Read offline by opening the PDF. The folder book contains the same course as editable Markdown.

## Reading order

### Part 1 · Python and everyday data

- [Chapter 1 · Python from the first line](book/ch01.md) · Days 1–45
- [Chapter 2 · Collections and files](book/ch02.md) · Days 46–90
- [Chapter 3 · Small programs that work together](book/ch03.md) · Days 91–125

### Part 2 · The mathematics of learning

- [Chapter 4 · The maths of learning](book/ch04.md) · Days 126–160
- [Chapter 5 · Learning from labelled examples](book/ch05.md) · Days 161–200
- [Chapter 6 · A neural network you can test](book/ch06.md) · Days 201–235

### Part 3 · Language models and local agents

- [Chapter 7 · Teaching a model to read](book/ch07.md) · Days 236–270
- [Chapter 8 · A Transformer from random weights](book/ch08.md) · Days 271–305
- [Chapter 9 · Running a larger experiment](book/ch09.md) · Days 306–340
- [Chapter 10 · A local team with a human owner](book/ch10.md) · Days 341–365

[Conclusion and appendices](book/end.md) · [References and author](book/references.md)

## Check your work

The examples folder gives a starter for each workshop. The debug folder intentionally contains faulty programs. The solutions folder has complete changes, independent answers and repairs. The output checker compares the supplied edition to its recorded outputs in temporary directories. A matching output alone does not establish understanding. Add a new case of your own.

~~~text
python verify.py --unit 2
python verify.py
python -m unittest discover -s tests
~~~

The first 25 workshops use standard Python. The full check needs NumPy and PyTorch. Run only scripts you trust. The example files about writing data replace named practice files in the working directory.

## What the experiments show

The desk run trained from scratch for 400 CPU updates. A larger exercise used 30 updates at 25.6 million parameters. A 128.8 million parameter configuration ran one update to check memory, training and saving. This is a learning project with small synthetic data. It is unsuitable for real customer work or autonomous code execution. Check [the experimental record](RESULTS.md) before quoting a result.

## Reporting a problem

Include the chapter, workshop, Python version, a small example and the expected and actual result. Do not include client data, credentials or private checkpoints. Review [publication notes](PUBLICATION.md) for permissions and repository hygiene.

Copyright © 2026 Muhammad Abdullah Khan. Developed with assistance from ChatGPT. Third-party packages and documentation keep their own terms.

## License and scope

- The [book and original diagrams](LICENSE-BOOK.md) use [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
- The [original code, tests and programming fixtures](LICENSE-CODE.txt) use MIT.
- See [publication checks](PUBLICATION.md) before sharing a modified copy.

[Windows CPU checks](https://github.com/abdullah2234-tech/practical-ai-engineering/actions/runs/52253361882) passed for both volumes with Python 3.12. The workflow runs the examples and tests, resumes a short training run and checks the repaired function. The original book measurements used Linux CPU. GPU and macOS runs remain untested.
