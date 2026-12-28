# Publication checklist

This is a full reading edition. A public repository allows anyone to download the PDF. To publish only a preview, use a separate clean repository with a short sample and no full book, solution archive or prior full-book history.

Create a fresh environment in an extracted folder. Follow the setup guide. Run python verify.py and python -m unittest discover -s tests. Inspect the results before publishing. This edition used Linux CPU only. GPU, distributed workers, Windows and macOS remain unverified.

Keep the byline and include [book terms](LICENSE-BOOK.md) and [code terms](LICENSE-CODE.txt). Inspect your own changes, input records, recorded output, generated folders and PDF metadata for private material. An ignore file cannot remove files already committed.

For a new local repository, review before committing.

~~~text
git init
git status --short
git add .
git diff --cached --stat
git diff --cached --check
git status --short
~~~

Read the list and inspect the actual content. Never commit secrets, machine-specific paths, model checkpoints, private examples or environments. Keep the local Git identity separate from book attribution. No repository is published by these commands.
