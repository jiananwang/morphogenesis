"""Build the bounded MS009 historical input packet from public dev evidence only."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
CURATED = [
    'experiments/ms005/README.md', 'experiments/ms005b/README.md',
    'experiments/ms006/README.md', 'experiments/ms006/findings.md',
    'experiments/ms006/activation.md', 'experiments/ms006/scores.jsonl',
    'experiments/ms006/calls.jsonl', 'experiments/ms006/runs/C/T1/evolve1/result.json',
    'experiments/ms006/runs/C/T1/evolve2/result.json',
    'experiments/ms006/runs/C/T2/evolve1/result.json',
    'experiments/ms006/runs/C/T2/evolve2/result.json',
    'experiments/ms007a/README.md', 'experiments/ms007a/PROTOCOL.md',
    'experiments/ms007a/audit.jsonl', 'experiments/ms007b/README.md',
    'experiments/ms007b/RESULTS.md', 'experiments/ms007b/C2.md',
    'experiments/ms007b/coding.json', 'experiments/ms007b/scores.jsonl',
    'experiments/ms007c/README.md', 'experiments/ms007c/gemini-resume/RESULTS.md',
    'experiments/ms007c/gemini-resume/scores.json',
    'experiments/ms008a/REPORT.md', 'experiments/ms008a/transformation_loss.md',
    'experiments/ms008a/limitations.md', 'experiments/ms008a/knowledge_units.json',
    'experiments/ms008b/PLAN.md',
    'experiments/ms008b/candidate_c4.md', 'experiments/ms008b/mutation_candidates.json',
    'experiments/ms008d/README.md', 'experiments/ms008d/PLAN.md',
    'experiments/ms008d/EXECUTION.md', 'experiments/ms008d/REPORT.md',
    'experiments/ms008d/feedback_loop_protocol.md', 'experiments/ms008d/introspection_protocol.md',
    'experiments/ms008d/feedback_corpus.json', 'experiments/ms008d/resume_loop.py',
    'experiments/ms008d/execute_loop.py', 'experiments/ms008d/runs/budget-ledger.json',
    'experiments/ms008d/runs/20261219T100915Z-v2/feedback-boundaries.json',
    'experiments/ms008d/runs/20261219T100915Z-v2/publication-audit.json',
    'experiments/ms008d/runs/20261219T100915Z-v2/evolution/MS008D-E2-result.json',
    'experiments/ms008d/runs/20261219T100915Z-v2/tasks/MS008D-E1/worker-record.json',
    'experiments/ms008d/runs/20261219T100915Z-v2/tasks/MS008D-E1/raw.jsonl',
    'experiments/ms008d/runs/20261219T100915Z-v2/tasks/MS008D-E2/worker-record.json',
    'experiments/ms008d/runs/20261219T100915Z-v2/tasks/MS008D-E2/raw.jsonl',
    'experiments/ms008d/runs/20261219T100915Z-v2/calls/03-knowledge-evolution/usage.json',
    'experiments/ms008d/runs/20261219T100915Z-v2/calls/04-evolution-introspection/operator-interruption.json',
    'experiments/ms008d/runs/20261219T100915Z-v2/calls/04-evolution-introspection/reservation.json',
    'experiments/ms008d/runs/20261219T100915Z-v2/evolution/MS008D-E1/cycle-resume/runner-error.json',
    'experiments/ms008d/runs/20261219T100915Z-v2/evolution/MS008D-E1/cycle-resume/runner-error-02.json',
    'experiments/ms008d/runs/20261219T100915Z-v2/calls/05-e1-evolution-continuation/visible.txt',
    'experiments/ms008d/runs/20261219T100915Z-v2/calls/06-e1-evolution-introspection/visible.txt',
    'experiments/ms008d/runs/20261219T100915Z-v2/calls/07-e1-evolution-cycle-2/visible.txt',
    'experiments/ms008d/runs/20261219T100915Z-v2/calls/08-e1-introspection-cycle-2/visible.txt',
    'experiments/ms008d/runs/20261219T100915Z-v2/calls/11-e2-knowledge-evolution/visible.txt',
    'experiments/ms008d/runs/20261219T100915Z-v2/calls/12-e2-evolution-introspection/visible.txt',
]


def main() -> None:
    items=[]
    for rel in CURATED:
        if rel.startswith('experiments/ms008c/') or '/holdout' in rel:
            raise SystemExit(f'reserved source is not permitted: {rel}')
        p=ROOT/rel
        raw=p.read_bytes()
        try: content=raw.decode('utf-8')
        except UnicodeDecodeError: raise SystemExit(f'non-text source requires explicit review: {rel}')
        items.append({'source':rel,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'content':content})
    packet={'packet_id':'MS009-PUBLIC-HISTORY-v1','starting_commit':'3c610e94952913e8b773488326fa879c6c53b9ff','records':items}
    out=OUT/'evidence_packet.json'
    out.write_text(json.dumps(packet,ensure_ascii=False,separators=(',',':'))+'\n')
    print(json.dumps({'records':len(items),'bytes':out.stat().st_size,'sha256':hashlib.sha256(out.read_bytes()).hexdigest()},indent=2))

if __name__=='__main__': main()
