[Course home](../README.md) · [Setup](../SETUP.md) · [References](references.md)

# After the workshops

## Conclusion

The first program printed a name and a number. The last project placed a proposal in a database after a person reviewed it. In between, you learned to ask where a number came from and whether it should change a decision.

Three questions can guide your next project. What can the program observe at the moment it must choose? Which useful behavior is missing from your simplest rule? What evidence would convince another person that learning helped? Answer them before making a model wider.

#### An independent graduation project

Build a study desk from your own notes. Choose short passages you wrote and group them by topic before splitting the data. Define a simple baseline. Decide how to score a helpful answer, an honest refusal and an unsupported claim. Save several new questions for a final demonstration.

Start with the smallest decoder and record one repeatable run. Try another setting while keeping the questions fixed. Save the exact version that earned its score. Demonstrate a mistake and say what you would try next. Give a friend your instructions and see whether they can reproduce the small run without asking you to take over their keyboard.

That final test is about the quality of your explanation as much as the quality of your code. A good project leaves the next reader able to ask a better question.

## Appendix A / Finding your way

#### Five days in one workshop

Use the number on a workshop to find its files. Workshop 02, for example, begins on day six. The example is in examples/02_example.py. The faulty file is in debug/02_broken.py. The three complete answers are in solutions and end in changed, answer and fixed. Do not accidentally submit the faulty program as your own final answer.

~~~text
python day.py 6
python day.py 6 --run
python day.py 8 --answer
python verify.py --unit 2
~~~

The daily guide runs only bundled files when you ask it to run. It does not grade your own edits. Run your own copy with python my_work/name.py. The reference checker compares recorded output, including spaces and ordering. Different package versions can change the display of a value. Inspect the first difference before deciding a calculation is wrong.

#### Keep a journal

Copy journal.csv to my_work. Record one prediction, one surprise and one new test per session. On each seventh day choose a previous program and rebuild it without the solution. At the end of a month choose a failed example and explain it in plain English. A missed day changes the calendar, not the order of prerequisites.

#### On a phone

Read the PDF or open the GitHub chapters in a browser. For offline reading, save the PDF or the whole archive before travelling. Do the prediction and trace on paper. Save terminal work until you have a computer.

## Appendix B / When a program stops

#### Read the last line first

A SyntaxError signals that Python could not parse the source. Check the previous line for an open quote or bracket. An IndentationError often appears after mixing tabs with spaces. Select the whole block and use four spaces consistently. A NameError usually means a name was misspelled or a branch skipped the assignment.

A TypeError means an operation received an unsuitable kind of value. Print type(x) immediately before the failure. A ValueError often means the type was reasonable but the content or shape was invalid. Print repr(x) to reveal invisible whitespace. For a KeyError inspect the available dictionary keys and the spelling of the column header.

#### A training run fails

If you see a shape mismatch, write down the shapes of the two tensors and what each axis means. For an invalid embedding index, compare the smallest and largest IDs with the number of rows. If a loss becomes nan, stop. Check the data, masking, gradient sizes and learning rate on a small batch in full precision.

If memory runs out, start a new run with a smaller batch. If one window still fails, reduce the model size or context. Gradient accumulation helps with the batch part of memory. It cannot make a single oversized model fit. If storage runs out, keep the last verified checkpoint and move completed experiments to another location before resuming.

## Appendix C / A model card to complete

#### Identity and data

Give the run a name, purpose and owner. Record the model size, program revision, random seed, vocabulary, context and software versions. Say which languages and request types are represented. Keep a list of source permissions and describe the split. State the number of documents and bytes per split and the duplicate policy.

#### Training and selection

Write the exact command and working directory. Record workers, precision, micro-batch size, accumulation, target bytes, elapsed time, checkpoint frequency and selection criterion. If you inspected only part of development data, specify which part. Include the total number of attempts used for tuning.

#### Results and risks

Report the baseline beside the new result with the same units. Give the evaluation count, number of refusals and at least one failure. State who might be affected by an error, how a reviewer can override the output and what would cause you to withdraw the release.

#### An honest short example

Desk LM is a byte decoder trained from random weights on 144 generated English requests. The selected checkpoint was step 200 of 400. It matched 47 of 48 generated test completions. Objects differed across splits, while sentence patterns were shared. The result supports a classroom demonstration of pattern completion. It provides no evidence about free-form customer support, private data handling or autonomous programming.

[Code for all projects](../projects/README.md)
