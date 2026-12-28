from pathlib import Path
from tempfile import TemporaryDirectory
from delivery import store, verify
with TemporaryDirectory() as t:
    folder = Path(t)/'draft'
    files = {'a.txt':'one'}
    store(folder,files)
    (folder/'extra.txt').touch()
    try:
        verify(folder,files)
    except ValueError as e:
        print(e)
