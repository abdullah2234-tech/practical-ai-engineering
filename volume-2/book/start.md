# Practical AI Engineering • Volume II

[Course home](../README.md)

## The program missed two units

An order reads “sum positive values.” A developer writes a function. It passes two examples and gives the wrong answer on the third. Here is the change the agent wrote on its own.

~~~text
  failed ['total'] {'got': 5, 'want': 7, 'x': [-2, 3, 4]}
  def solve(x):
      v = x
+     v = [a for a in v if a > 0]
      v = sum(v)
      return v
~~~

The plus sign marks the new line. Try crossing out the negative entry with a pencil. The two remaining numbers give seven. A single request has now become working Python, a correction and a set of tests you can keep.

![Illustration for The program missed two units](figures/output.png)

*Recorded patch excerpt from the counter project. The table shows three example results from the larger studio project. Its exact inputs appear in Chapter 5.*

## Edition and permissions

Practical AI Engineering, Volume II

Building Autonomous Agents

English edition • 2026

Copyright © 2026 Muhammad Abdullah Khan

Written and developed with assistance from ChatGPT.

#### For readers and teachers

The original text, diagrams and exercises carry the Creative Commons Attribution-NonCommercial 4.0 International license. Credit the author and title, preserve the license link and identify changes. See LICENSE-BOOK.md for scope.

*https://creativecommons.org/licenses/by-nc/4.0/*

The original code, tests and synthetic programming fixtures use the MIT license. Keep the notice in LICENSE-CODE.txt with copies or substantial portions of the software. Third-party resources keep their own terms.

#### Laboratory conditions

The materials use invented orders. Work in a private local directory with trusted files. The programs have access to your user account. There is no customer service, billing, deployment or remote execution component.

#### Dedication

For the reader who pauses at the first wrong answer and asks which example would have caught it sooner.

## Preface

Imagine hiring a developer who knows just two dozen operations. You would probably give that developer a tiny job, a clear example and a place to try it. You would also ask to see the result before handing it to a customer. That is how we will build our first company.

Volume I follows a model from an empty training run to a prediction. Here our unit of work is a change to a file. That change has an author, a reason, a test and a decision. All four should survive after we close the terminal.

We will use a tiny model so you can inspect every learned count. An accurate ranking saves attempts. A careful review catches bad guesses. A queue remembers unfinished work. Each solves a different problem.

#### A useful way to get stuck

When the examples look too easy, find a request the agent cannot solve. Keep the request. Chapter 10 will return to one such failure and extend the developer in ten lines of Python.

Read the pages with a pencil. Write your expected output in the margin before the computer has a chance to answer. A surprising line will usually tell you which idea to review.

## Introduction • Two routes through the lab

You should be able to read a function, follow a loop and look up a key in a dictionary. If these are new, work through the first three chapters of Volume I. No previously trained weights are needed here.

#### The 90-day route

Spend three days on each workshop. On day one, read the chapter lesson and predict the example. On day two, write your solution in my_work. On day three, compare it with the answer and change a case. Ten chapters take nine days each. Use fast-track.csv for the exact dates by day number.

#### The 365-day route

Use twelve short sessions per workshop. The first four are for reading and tracing. The next four are for writing and testing. The final four are for changing a requirement, checking a failure, explaining it and saving evidence. Five closing sessions cover a fresh delivery. Mark journal.csv as you go.

#### A shorter visit

Want to see a complete order first? Follow the setup page, Chapter 1 and the release exercise in Chapter 7. Then try Chapter 8 with six orders. Come back to Chapters 2 through 6 to investigate why three orders stopped.

## Set up a private workbench

Install Python 3.12 with the standard library from python.org/downloads. Extract the Volume II ZIP. Open a terminal inside the folder named course, beside studio.py. Keep the two volumes in separate folders.

#### Windows Command Prompt

~~~text
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
~~~

#### macOS or Linux

~~~text
python3.12 -m venv .venv
source .venv/bin/activate
~~~

#### On either system

~~~text
python --version
python verify.py
~~~

~~~text
30 workshops and answers matched
Project tests passed
Two rankings, six orders and three generated packages checked
~~~

This check runs the teaching examples, their solutions and the software tests. It also extracts three local deliveries in temporary folders and tests them again. It needs no package installation, network or GPU after Python is installed.

If Python cannot find verify.py, list your files with dir on Windows or ls on macOS and Linux. If you see another course folder, open it. If you see day.py, you have opened Volume I.

*Reference system • Linux, Python 3.12.16, CPU. Windows, macOS and GPU execution were not tested.*

[Begin Chapter 1](ch01.md)
