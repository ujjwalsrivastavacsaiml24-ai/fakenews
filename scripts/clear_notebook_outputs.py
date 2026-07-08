import json
from pathlib import Path

nb_path = Path(__file__).resolve().parents[1] / 'fake_news.ipynb'
print('Notebook path:', nb_path)
with nb_path.open('r', encoding='utf-8') as f:
    nb = json.load(f)

changed = False
for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'code':
        if cell.get('outputs'):
            cell['outputs'] = []
            changed = True
        if cell.get('execution_count') is not None:
            cell['execution_count'] = None
            changed = True

if changed:
    with nb_path.open('w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1, ensure_ascii=False)
    print('Stripped outputs/execution counts from notebook')
else:
    print('No outputs found to strip')
