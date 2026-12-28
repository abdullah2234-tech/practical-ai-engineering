[Course home](../README.md) · [Setup](../SETUP.md)

# Project files

Run chapters 1 through 6 from the course root, for example with python projects/receipt.py. Starting at Project 7, change into projects first. The projects use sibling imports. Keep the files together.

- [receipt.py](receipt.py)
- [tickets.csv](tickets.csv)
- [reader.py](reader.py)
- [catalog.py](catalog.py)
- [slope.py](slope.py)
- [router.py](router.py)
- [xor.py](xor.py)
- [prepare.py](prepare.py)
- [bigram.py](bigram.py)
- [model.py](model.py)
- [train.py](train.py)
- [readout.py](readout.py)
- [compare.py](compare.py)
- [specialize.py](specialize.py)
- [check_parallel.py](check_parallel.py)
- [desk.py](desk.py)

## Rebuild the local experiment

Start in projects with fresh output folders. Never overwrite a run you plan to compare. Use the default CPU path first.

~~~text
python prepare.py data
python bigram.py data
python model.py
python train.py data runs/check --steps 5 --checks 2
python train.py data runs/desk --size desk --steps 200 --plan 400 --lr 0.001
python train.py data runs/desk --size desk --steps 200 --plan 400 --lr 0.001 --resume
python readout.py data runs/desk
~~~

Freeze your settings before evaluating the held-out data.

~~~text
python readout.py data runs/desk --test
python compare.py data runs/desk
~~~

The separate answer-only exercise is for this generated arrow format. Use a fresh test set to claim improvement after opening the original test set.

~~~text
python specialize.py data runs/desk runs/replies
~~~

The review desk uses the word classifier, independent of the Transformer.

~~~text
python router.py
python desk.py "fix menu"
~~~

Use only invented data. The local SQLite file is unencrypted. Chapter 9 explains the optional larger experiments, limitations and checkpoint sizes.
