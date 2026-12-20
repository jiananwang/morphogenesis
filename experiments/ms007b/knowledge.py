"""Frozen literal extraction from the decoded T1 edition. No grading inputs."""
import json
from pathlib import Path

here = Path(__file__).resolve().parent
runs = here.parent/'ms006/runs'
notes = json.loads((runs/'B/T1/feedback.json').read_text())['notes']
full = json.loads((runs/'C/T1/published.json').read_text())
compressed = (here/'C2.md').read_text()

def retrieve(inputs):
    flags = {
        'quoted': ('"', [15,16,17,25,26,27,28,29,30,33,55,56]),
        'crlf': ('\r\n',[15,16,17,25,26,29,35,55,56]),
        'slash': ('\\',[18,34,*range(37,44),57]),
        'spaces': (' ',[19,35,44,46,48,58]),
        'empty': (None,[19,31,32,44,45,47,58]),
        'eof': (None,[36,49,51,58]),
        'unicode': (None,[49,52,58]),
        'multiple': (None,[49,50,58])}
    hits = {}
    selected = {4,5,6,7,8,9,10,11,14,20,23,59}
    for key, raw in inputs.items():
        special = dict(empty=raw.startswith(',') or ',,' in raw or '""' in raw
                       or raw.rstrip('\r\n').endswith(','),
                       eof=not raw.endswith('\n'), unicode=not raw.isascii(),
                       multiple='\n' in raw.rstrip('\r\n'))
        hits[key] = []
        for name,(marker,ids) in flags.items():
            if (marker in raw if marker else special[name]):
                hits[key].append(name)
                selected.update(ids)
    ids = sorted(selected)
    return '\n'.join(full.splitlines()[i-1] for i in ids), dict(features=hits,lines=ids)

def reference(arm, inputs):
    if arm == 'C3':
        return retrieve(inputs)
    return {'A':None,'B':notes,'C1':full,'C2':compressed}[arm], None
