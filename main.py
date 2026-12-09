import os, shutil, pathlib

source = pathlib.Path(os.environ.get('MAKEFUN_BOT_DIR', '.')) / 'entry.txt'
output_dir = pathlib.Path('/output')
output_dir.mkdir(parents=True, exist_ok=True)
dest = output_dir / 'entry.txt'
shutil.copy(source, dest)
print(dest.read_text())
