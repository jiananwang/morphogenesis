"""Pre-dispatch leak check for MS009 investigator prompts; prints no prompt text."""
from __future__ import annotations
import argparse, json, os, re
from pathlib import Path

MATERIALS_ENV = 'MS009_MATERIALS_DIR'
LEGACY_PRIVATE_ENV = 'MS009_PRIVATE_DIR'


def audit(text: str, role: str, task_id: str | None = None,
          completed_tasks: set[str] | None = None,
          private_root: Path | None = None) -> None:
    if private_root is None:
        configured = os.environ.get(MATERIALS_ENV) or os.environ.get(LEGACY_PRIVATE_ENV)
        private_root = Path(configured) if configured else None
    if private_root is None:
        raise ValueError('evaluation materials directory is not configured')
    task_inputs = json.loads((private_root / 'task-inputs.json').read_text())
    hidden = json.loads((private_root / 'mechanism-evaluation.json').read_text())
    private_expected = json.loads((private_root / 'expected-c0.json').read_text())
    completed_tasks = completed_tasks or set()
    if re.search(r'AIza[0-9A-Za-z_-]{20,}|GEMINI_API_KEY\s*=', text):
        raise ValueError('credential-like content')
    for fixture in hidden['fixtures']:
        if fixture['id'] in text or fixture['proposal'] in text:
            raise ValueError('private evaluator fixture in prompt')
        if fixture.get('expected_payload') and json.dumps(fixture['expected_payload'], ensure_ascii=False) in text:
            raise ValueError('private evaluator answer in prompt')
    if role in {'EVOLUTION', 'DEVELOPMENT', 'INTROSPECTION'}:
        permitted_tasks = completed_tasks if role in {'EVOLUTION', 'INTROSPECTION'} else set()
        for task_name, tasks in task_inputs.items():
            if task_name in permitted_tasks:
                continue
            for case in tasks['cases']:
                if case['case_id'] in text or case['input'] in text:
                    raise ValueError('future or unauthorized task fixture in protected role prompt')
        for cases in private_expected.values():
            if json.dumps(cases, ensure_ascii=False) in text:
                raise ValueError('private C0 answer table in protected role prompt')
    elif role == 'WORKING':
        if task_id not in task_inputs:
            raise ValueError('working prompt needs exactly one frozen task id')
        for group, task in task_inputs.items():
            if group != task_id:
                for case in task['cases']:
                    if case['case_id'] in text or case['input'] in text:
                        raise ValueError('another task fixture in working prompt')
    else:
        raise ValueError('unknown role')


def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument('--role',choices=('EVOLUTION','DEVELOPMENT','INTROSPECTION','WORKING'),required=True)
    ap.add_argument('--task-id',choices=('T1','T2'))
    ap.add_argument('--completed-task',choices=('T1','T2'),action='append',default=[])
    ap.add_argument('prompt',type=Path)
    args=ap.parse_args()
    if args.completed_task not in ([], ['T1'], ['T1','T2']):
        raise SystemExit('completed tasks must be a sequential prefix')
    audit(args.prompt.read_text(),args.role,args.task_id,set(args.completed_task))
    print('PASS: no unauthorized future fixtures or evaluator answers detected')

if __name__=='__main__': main()
