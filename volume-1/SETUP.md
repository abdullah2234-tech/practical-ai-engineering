[Course home](README.md)

# Install once, study offline

## Install Python and find your folder

#### Windows first

Download the course ZIP and choose Extract All. Open the extracted course folder. The right folder contains README.md, day.py and the projects directory. Choose a writable place such as a folder under Documents. Avoid running Python from inside the ZIP preview.

Use the Python download page in the references. Choose a supported 64-bit Python 3 installation for your computer. The reference machine used Python 3.12. Use the official installer or install manager for your system. If the installer offers a launcher, include it. You can use Python's IDLE editor or install Visual Studio Code with its Python extension. The editor helps you write text. The interpreter actually runs it.

In File Explorer open the course folder, click its address bar, type cmd and press Enter. This starts Windows Command Prompt in that folder. Run these lines one at a time. If py is absent but python --version works, use python in place of py for the first two lines.

~~~text
py --version
py -m venv .venv
.venv\Scripts\activate.bat
python -c "import sys; print(sys.executable)"
~~~

The final path should be inside .venv. This private environment keeps course packages together. Create it once and repeat the activation command in each new Command Prompt. In VS Code choose Python: Select Interpreter from the command palette and select that same environment.

## Your first successful run

#### macOS or Linux

Open a terminal in the extracted course folder. Install a supported Python 3 release with the official installer or your operating system's package manager. Some Linux installations provide venv as a separate package. After creating your environment, activate it each time you start a new terminal.

~~~text
python3 --version
python3 -m venv .venv
source .venv/bin/activate
~~~

#### On every system

~~~text
python day.py 1
python examples/01_example.py
~~~

The first command shows what to do today. The second prints Help desk and then Open 3. If Python cannot find the file, use dir on Windows or ls on macOS and Linux. Navigate to the folder where day.py is visible. Leave the projects folder alone for now.

Create a folder called my_work. In your editor make a file named hello.py inside it. Save it as plain text. Check the extension if Windows hides it. Type the line below. Straight double quotes matter. Save the file before you try the command.

~~~python
print("My first program")
python my_work/hello.py
~~~

The first line belongs in the file. The second belongs in the terminal. If you see three greater-than signs, you are inside the Python interpreter. Enter exit() and return to the terminal. This distinction prevents many confusing first-day errors.

## Prepare for offline study

#### Install packages before disconnecting

The first 25 workshops need only Python. Before workshop 27 install NumPy. Before workshop 41 install PyTorch. The following CPU example is for a compatible Windows or Linux installation. Use the PyTorch installation selector in the references for macOS, CUDA or another platform. Always run package commands inside the environment for this course.

~~~text
python -m pip install numpy
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -c "import numpy, torch; print(numpy.__version__, torch.__version__)"
~~~

If there is no matching wheel, check the Python version, operating system and processor against the official selector. Use a fresh supported environment. A GPU is optional. The commands that train a model do not request any weights or require an AI service account.

#### Keep a local installation cache

On the computer you intend to use offline, install the packages first. For a compatible Windows or Linux CPU setup you can also save wheels before losing connectivity. These downloads can be large. Keep the wheel folder outside the public repository.

~~~text
python -m pip download numpy -d ../wheels
python -m pip download torch -d ../wheels --index-url https://download.pytorch.org/whl/cpu
python -m pip install --no-index --find-links ../wheels numpy torch
~~~

The final line is for installing later from the saved files with a matching platform and Python version. Test it in a new environment before relying on the cache. The PDF, Markdown chapters and example files work as reading material without any package downloads.

[Platform downloads and documentation](book/references.md)

## Verify the installation

The following commands run from the folder containing day.py. The first works with standard Python. Install NumPy and PyTorch before running the last two.

~~~text
python verify.py --unit 1
python verify.py
python -m unittest discover -s tests
~~~

The reference environment used Python 3.12.16, NumPy 2.3.5 and PyTorch 2.16.0+cpu. The optional requirements file documents those package versions. Choose an available build for your system. Copy the course to a writable folder and keep a backup of edits. If the display corrupts accented text, use a UTF-8 terminal.

[Begin Chapter 1](book/ch01.md)
