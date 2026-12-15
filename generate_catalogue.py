from pathlib import Path
import json
p = Path(__file__).resolve().parent
records = json.loads((p / 'opportunities.json').read_text(encoding='utf-8'))
assert len({o['id'] for o in records}) == len(records), 'Duplicate ID'
assert all(o['source'].startswith('https://') for o in records), 'Missing HTTPS source'
(p / 'catalogue.js').write_text('/* Generated from opportunities.json. Stable IDs; do not renumber. */\nwindow.PATHWAY_CATALOGUE = ' + json.dumps(records, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8')
