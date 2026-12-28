[Course home](../README.md) · [Setup](../SETUP.md) · [References](references.md)

# Before the workshops

## Publication notes

[Book license](../LICENSE-BOOK.md) · [Code license](../LICENSE-CODE.txt)

Copyright © 2026 Muhammad Abdullah Khan. First English edition. Written and developed with assistance from ChatGPT. The course text, code and example records have been prepared for educational use. Third-party software, fonts and cited works remain subject to their own terms.

#### Scope of the experiments

The examples run locally. The course uses Python, NumPy and PyTorch. No external AI account, pretrained weights or paid service is needed for the core projects. Initial installation and optional reference links require connectivity. Large experiments can require significant compute and storage.

The reported tests used Linux, Python 3.12.16, NumPy 2.3.5 and PyTorch 2.16.0 on CPU. Displayed figures are rounded where indicated. Versions, hardware and random initialization can affect the results. The GPU and multi-process paths were not verified. Use invented data and a separate working directory.

#### Reading copies

The print edition and Markdown course follow the same numbered workshops. The source files in the companion archive preserve indentation, long commands and characters that can be awkward to copy from a PDF. Body type is Cormorant Garamond. Programs use Liberation Mono.

## Dedication

For the student who has twenty minutes after class, an ordinary laptop and one question that will not go away.

May the first program you understand completely give you the courage to take apart the next one.

## Before you start, see the result

The last word is missing. Type a short request and ask a small model to finish the line. This is what one of our CPU runs printed after we saved the model, closed the training command and loaded the best weights again.

~~~text
my window is broken ->  'fix'
~~~

The request was written by a person. The model supplied the three letters in quotes. It predicted f, then i, then x and finally a newline. At no point did it call a remote AI service. The program that taught it lives in this book.

![Illustration for Before you start, see the result](figures/result.png)

#### Now try to fool it

A very similar request produced a much worse answer. On “this list is broken” our model wrote “filte filt”. Even a high score can hide a failure that looks obvious to you. Your final job is to show both the useful example and the mistake.

The project uses made-up English requests and repeated sentence patterns. In the held-out group, the model completed 47 of 48 labels correctly. That is a result for one small exercise. Keep it separate from claims about understanding a client.



## Two routes through the book

#### Choose the route that fits you

If Python is new, give each workshop five study sessions. Read the idea, explain the example, change something, build your version and repair a faulty one. Short sessions count. If a difficult topic takes two evenings, stay there until you can explain it.

If you already write programs, try this entry test without opening a solution. Read a CSV with quoted commas, detect a repeated ID, count the labels and write a unit test for an empty file. If you can explain every decision, the 90-day route is a reasonable place to start.

#### How a fast day works

Work through one complete workshop per study day. Use the first ten minutes to predict the output. Spend most of the session on the blank-file task and the repair. End by changing one input the author did not supply. Keep the same quality standard on both routes.

The fast route contains 73 workshop days, ten project days and seven independent review days. Use the next page as a map. If an answer surprises you, slow down and switch to the five-session approach for that topic. Nothing needs to be installed just to read the pages.

The new pages between workshops are short investigations. Read them during the nearest workshop. They do not create extra calendar days.



## Your 90-day fast track

Each row ends with a project day. Read the chapter opening on the first day of each row. The day before the project should leave you with a working example and a question for the project.

~~~text
Days      Workshops    Last day of this block
01–10     01–09        Waiting-time receipt
11–20     10–18        Read and clean the table
21–28     19–25        Catalog and JSON Lines
29–36     26–32        Recover a hidden rule
37–45     33–40        Train the word router
46–53     41–47        Train and reload XOR
54–61     48–54        Byte streams and baseline
62–69     55–61        Inspect a fresh decoder
70–77     62–68        Train, stop and resume
78–83     69–73        Run the local desk
84–90     Review       Independent demonstration
~~~

#### Read one row carefully

On day 62 open workshop 55. On day 63 do the illustrated attention lesson and workshop 56. Continue through workshop 61 on day 68. Day 69 belongs to the decoder project. The file called day.py follows the original 365-day plan. Use workshop numbers, the chapter maps or fast-track.csv for this route.

If a training job takes longer than the study block, record its last step and resume when you can. A reading schedule cannot predict hardware speed.



## Seven days to prove the skill

#### Days 84 and 85

Choose a new, small problem. Write twenty examples before opening the model code. Ask another person for five more if possible. Separate them by source. Build the simplest rule you can explain and keep its mistakes. Give the problem a new name and a new output folder.

#### Days 86 and 87

Train a small classifier. Save its labels, print every mistake and add a rule for when to ask for clarification. Try the same requests with a tiny decoder if you have enough text. Record missing characters, invalid outputs and long repetitions. A clean failure is more useful than a hidden one.

#### Days 88 and 89

Choose one change based on development evidence. Rebuild the model in a fresh directory. Run the same comparison again. Freeze the version you choose before opening the final examples. Write one short paragraph about what the score cannot tell you.

#### Day 90

Give another reader your setup and one command. Ask them to run it in a clean folder. Watch where they stop. Repair the instructions. Show a correct answer, an uncertain answer and one error. Save the command and a small test that reproduces the error. You now have the starting brief for Volume II.



## Preface

When I began looking at local models, I kept running into the same gap. I could learn the name of a model, find its size and see a demonstration. I still could not explain what I should type into an empty file to build something of my own.

This book begins with that empty file. Its first examples are small enough to trace with a pencil. The later experiments use real training code. If a line is doing something important, you should be able to stop, change it and tell whether the result makes sense.

#### A year at your own pace

There are 73 workshops. Each gives you five daily tasks. First read the idea and predict the result. Then run the example and explain it. Change one condition, build a related program and finally repair a faulty one. A reference page follows so that you can check your reasoning offline.

On the last day of each chapter, put the pieces together in the project. Split a long session over several evenings if you need to. The day numbers are a path through the material. They do not predict how long a particular reader will take.

#### A promise you can check

You will train a small model that began with fresh parameters and inspect its mistakes. You will also see how the same program accepts larger settings. The book records exactly how far those experiments went. If you can explain why a result failed, you have learned something a polished demonstration alone cannot teach.

## Introduction

A model is a calculation with adjustable numbers. Training changes those numbers using examples. Inference uses a trained calculation to make a prediction. An application decides what to do with the prediction. Keeping those jobs separate makes a large problem easier to test.

#### Three parts, one project

Part I begins with a support request. Learn to keep its text intact, calculate a waiting time and read a collection of labelled messages. You need no prior Python knowledge.

Part II turns observations into numbers. Fit a line, train a classifier using only Python and build a neural network. Check derivatives before you trust a training loop. Install the extra packages before you reach the array exercises.

Part III breaks text into units and learns what comes next. Build a causal Transformer with fresh weights, compare it with a simpler model, save progress and resume. Finish with a local application that records a human decision.

#### What from scratch means here

We write the data pipeline, model structure, training loop and evaluation. Python and numerical libraries provide tools such as matrix multiplication and automatic differentiation. No existing language model supplies answers. The optional specialization exercise starts from weights you trained earlier in this course.

Keep the source folder intact. Do your experiments in a copy. When a problem seems too large, return to one input, one prediction and one check.

[Open the setup guide](../SETUP.md)
