"""Puerta local de revisión; no invoca LLM ni agentes externos."""
import json,sys

def validate(record):
    required={'claim','evidence_ids','assumptions','limitations','status','author','reviewer'}
    if not required <= record.keys(): return False
    return bool(record['claim'] and record['evidence_ids'] and record['author'] and record['reviewer'] and record['author']!=record['reviewer'] and record['status']=='human-reviewed')
if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8') as f: record=json.load(f)
    print('PASS' if validate(record) else 'REVIEW REQUIRED');sys.exit(0 if validate(record) else 1)
