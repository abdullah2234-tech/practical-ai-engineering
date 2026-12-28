"""Build inspectable project files from successful, checked steps."""
from pathlib import Path
import json
import hashlib
import zipfile
from operations import source

def digest(data):
    raw = json.dumps(data,sort_keys=True,separators=(',',':')).encode()
    return hashlib.sha256(raw).hexdigest()

def build(order, results):
    files = {}
    tests = ['import unittest', 'import toolkit', '',
             'class Acceptance(unittest.TestCase):']
    table = []
    for job in order['jobs']:
        name = job['name']
        row = results[name]
        if row['state'] != 'pass':
            raise ValueError('Incomplete work')
        func = 'task_'+name
        files[func+'.py'] = source(row['steps'])
        table.append('import '+func)
        tests.append('    def test_'+name+'(self):')
        for kind in ['examples','review','audit']:
            for x,y in job[kind]:
                expr = f'toolkit.tools[{name!r}]({x!r})'
                tests.append(f'        self.assertEqual({expr}, {y!r})')
    table.append('tools = {')
    for job in order['jobs']:
        name = job['name']
        table.append(f'    {name!r}: task_{name}.solve,')
    table.append('}')
    table.append("""
if __name__ == '__main__':
    import json, sys
    if len(sys.argv) != 2 or sys.argv[1] not in tools:
        raise SystemExit('Choose one of ' + ', '.join(tools))
    value = json.loads(input())
    print(json.dumps(tools[sys.argv[1]](value)))
""")
    files['toolkit.py'] = '\n'.join(table)
    files['test_toolkit.py'] = '\n'.join(tests)+'\n'
    files['README.md'] = ('# '+order['project']+'\n\n'
        'Use Python 3.12. Run python -m unittest -v from this folder.\n'
        'Run python toolkit.py NAME and enter one JSON value on the next line.\n'
        'Use only the small, trusted input types below.\n\n' +
        '\n'.join('- '+j['name']+' accepts '+j['input']+' and returns '+
            j['output'] for j in order['jobs'])+'\n')
    return files

def store(folder, files):
    folder = Path(folder)
    folder.mkdir(exist_ok=False,parents=True)
    for name, text in files.items():
        if Path(name).name != name:
            raise ValueError('Unexpected filename')
        (folder/name).write_text(text,encoding='utf8')

def verify(folder, files):
    folder = Path(folder)
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError('Bad staging folder')
    if {f.name for f in folder.iterdir()} != set(files):
        raise ValueError('Unexpected staging contents')
    for name, text in files.items():
        f = folder/name
        if f.is_symlink() or not f.is_file() or f.read_text(encoding='utf8') != text:
            raise ValueError('Changed file: '+name)

def bundle(path, files):
    with zipfile.ZipFile(path,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for name,text in files.items():
            z.writestr(name,text)

def publish(path,files):
    # One worker only. A crash after rename can leave an existing ZIP.
    if path.is_symlink():
        raise ValueError('Unexpected archive link')
    if path.exists():
        try:
            with zipfile.ZipFile(path) as z:
                if (sorted(z.namelist()) != sorted(files)
                    or any(z.getinfo(k).file_size!=len(v.encode())
                           or z.read(k)!=v.encode() for k,v in files.items())):
                    raise ValueError('Conflicting delivery')
        except zipfile.BadZipFile as e:
            raise ValueError('Bad delivery archive') from e
        return
    from tempfile import TemporaryDirectory
    with TemporaryDirectory(dir=path.parent) as tmp:
        fresh = Path(tmp)/'closed.zip'
        bundle(fresh,files)
        fresh.replace(path)
