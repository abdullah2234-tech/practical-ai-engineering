# Contributing to Practical AI Engineering

Start with a small, reproducible change. For a correction, include the volume, chapter, workshop and the sentence or example that stopped you. Explain what you expected and what you saw. For a code fix, share the smallest failing input and a test that passes after your change.

## Check your work

Use a fresh Python 3.12 environment. Follow the setup notes in the volume you are editing. From that volume’s directory, run these commands.

```sh
python verify.py
python -m unittest discover -s tests
```

Volume I uses NumPy and PyTorch for the later lessons. Volume II uses the standard library. Use synthetic data, and keep logs, environments, model weights and private folders out of commits. Report the OS and whether you used a CPU or GPU.

## Writing guidelines

Explain one idea, work through a small example and give the reader a way to check the answer. Keep the English simple. Separate terminal commands from Python and JSON. If a change affects measured results, include the reproduction command and explain why the result changed.

Submit only material you can share under the relevant license. Original code and tests use [MIT](LICENSE-CODE.txt). The book and diagrams use [CC BY-NC 4.0](LICENSE-BOOK.md).
