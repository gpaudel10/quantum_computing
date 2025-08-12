import json
from pathlib import Path

def debug_and_fix_qgate(notebook_path):
    with open(notebook_path, 'r', encoding='utf-8') as f:
        notebook = json.load(f)

    changed = False
    found_qgate = False

    print(f"--- Checking notebook: {notebook_path} ---")

    for cell in notebook.get('cells', []):
        if cell.get('cell_type') == 'markdown':
            new_source = []
            for line in cell['source']:
                if 'qgate' in line:
                    found_qgate = True
                    print(f"Original line with 'qgate': {line!r}")

                    # Use raw strings to safely replace \qgate{
                    new_line = line.replace(r'\qgate{', r'\mathrm{')

                    if new_line != line:
                        changed = True
                        print(f"Replaced line: {new_line!r}")
                    else:
                        print("No replacement made for this line.")

                    new_source.append(new_line)
                else:
                    new_source.append(line)
            cell['source'] = new_source

    if not found_qgate:
        print("No occurrences of 'qgate' found in this notebook.")

    if changed:
        backup_path = notebook_path.with_suffix('.ipynb.bak')
        notebook_path.rename(backup_path)
        with open(notebook_path, 'w', encoding='utf-8') as f:
            json.dump(notebook, f, indent=2)
        print(f"Fixed: {notebook_path} (backup saved as {backup_path.name})")
    else:
        print("No changes made to the notebook.")

for notebook_file in Path('.').glob('*.ipynb'):
    debug_and_fix_qgate(notebook_file)
