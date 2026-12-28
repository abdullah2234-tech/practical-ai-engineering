[Course home](README.md)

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


## Appendix A • Find the right repair

#### Python cannot import contract

Run python lab.py 1 from the folder that contains contract.py. Running a script directly inside workshops changes where Python first looks for modules. Put custom scripts that import course modules beside studio.py or use the interactive prompt there.

#### The same number keeps coming back

The queue recognizes identical orders. The ledger recognizes identical reports. To rehearse from a blank history, choose a new --root value before the action. Keep the existing database if you need earlier evidence.

#### A draft changed

Copy your edited version outside the draft folder. Inspect it. Compare it with a fresh run in a separate root. Approve only the version you actually reviewed. Use python -B to avoid creating a bytecode cache while inspecting a copy.

#### The learner gives a different answer

Check the spelling and tabs in train.tsv, your Python version and any changes to OPS. Use an untouched copy to run verify.py. A deliberate extension can change the measurements. Record the old and new results in separate files.

