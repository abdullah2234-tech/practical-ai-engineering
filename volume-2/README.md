# Practical AI Engineering • Volume II

## Building Autonomous Agents

Muhammad Abdullah Khan · English edition · 151 pages · 30 workshops

**The agent searches combinations of 24 reviewed Python operations. It uses no LLM.** A failed review adds a test case to the current search. The word model stays fixed.

For readers comfortable with Python functions, lists and dictionaries. Build a local software studio that writes short Python functions, inspects test failures, revises proposals and produces verified ZIPs. Volume I is optional. The training file is included. No web service, GPU, API key, package download or pretrained weights are required after installing Python 3.12.

[Full PDF](Practical-AI-Engineering-Vol-II.pdf) · [Output preview and preface](book/start.md) · [Setup](SETUP.md) · [365 sessions](journal.csv) · [90-day route](fast-track.csv)

## Run the project

Extract the ZIP. From the folder containing studio.py, run the commands for your system.

Windows Command Prompt

~~~text
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
~~~

macOS or Linux

~~~text
python3.12 -m venv .venv
source .venv/bin/activate
~~~

All systems

~~~text
python verify.py
python -m unittest discover -s tests
python lab.py 1
python lab.py 1 --answer
python studio.py run briefs/counter.json
python studio.py run briefs/studio.json
python office.py --root work/demo add briefs
python office.py --root work/demo work --auto-local
python office.py --root work/demo report
python evaluate.py
~~~

The first run repairs an incorrect sum. The batch makes three local archives in work/demo/releases and holds three orders for review. Repeating identical orders in the same queue reuses tickets. Use a new work subfolder for a new experiment. Omit --auto-local to keep manual control. Chapter 7 explains inspect, approve and reject.

[Capstone files](capstone/README.md) include the labels order and an independent check for the extracted package.

Use one local worker and trusted teaching files. The code generator compiles reviewed templates, and the process runs with your local permissions. It has no hardened sandbox, online customer access, deployment or billing. The developer can combine 24 operations up to depth four. It cannot build arbitrary applications.

## Read the course

- [Chapter 1 · What makes a developer an agent?](book/ch01.md)
- [Chapter 2 · How to write an order a machine can check](book/ch02.md)
- [Chapter 3 · A model you can train with a pencil](book/ch03.md)
- [Chapter 4 · How many programs should we try?](book/ch04.md)
- [Chapter 5 · How the agent writes Python](book/ch05.md)
- [Chapter 6 · How a failed test teaches the developer](book/ch06.md)
- [Chapter 7 · A draft you can approve twice?](book/ch07.md)
- [Chapter 8 · An office that can work while you leave](book/ch08.md)
- [Chapter 9 · Did training actually help?](book/ch09.md)
- [Chapter 10 · Your first independent software order](book/ch10.md)

[Conclusion, appendices and references](book/end.md)

## Reproduce the evidence

The Linux CPU run on Python 3.12.16 checked 30 examples and 30 answers, 29 tests, two search orders and three freshly extracted deliveries. Inspect the [test log](records/checks.txt), [comparison](records/measured.csv) and [batch report](records/batch.json). On the six synthetic orders, ranked search checked 365 candidates versus 877 for plain ordering. Each completed three orders. This measures candidate counts on a small teaching set.

## License and scope

- The [book and original diagrams](LICENSE-BOOK.md) use [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
- The [original code, tests and programming fixtures](LICENSE-CODE.txt) use MIT.
- See [publication checks](PUBLICATION.md) before sharing a modified copy.

[Windows CPU checks](https://github.com/abdullah2234-tech/practical-ai-engineering/actions/runs/52253361882) passed for both volumes with Python 3.12. The workflow runs the examples and tests, resumes a short training run and checks the repaired function. The original book measurements used Linux CPU. GPU and macOS runs remain untested.
