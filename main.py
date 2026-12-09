import os, shutil, pathlib, sys

source = pathlib.Path(os.environ.get('MAKEFUN_BOT_DIR', '.')) / 'entry.txt'
if not source.exists():
    print(f"Error: {source} is missing.", file=sys.stderr)
    sys.exit(1)

output_dir = pathlib.Path('/output')
output_dir.mkdir(parents=True, exist_ok=True)
dest = output_dir / 'entry.txt'
shutil.copy(source, dest)

print(dest.read_text())
print(f"Byte length: {len(dest.read_bytes())}")
