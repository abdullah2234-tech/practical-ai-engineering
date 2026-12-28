# Product labels

Use this folder to check your work after Chapter 10. From the course root, use a fresh root for the example below.

~~~text
python studio.py --root work/labels run capstone/labels.json
python studio.py --root work/labels inspect 1
~~~

Read the generated files in work/labels/drafts/1. If you choose to release that exact local package, replace VERSION with its printed file version.

~~~text
python studio.py --root work/labels approve 1 VERSION
~~~

Extract the ZIP under work/labels/releases into a new folder. Copy check_label.py into the extracted folder next to toolkit.py. Open a terminal there.

~~~text
python -B -m unittest -v
python -B check_label.py
~~~

Five extra cases exercise repetition, empty input, mixed case, punctuation and digits. The supplied reference covers ASCII only. A mismatch raises ValueError. Keep your own new cases independent of the training examples.
