"""Inventario preliminar local. No acredita calidad ni completitud científica."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def count_words(text):
    """Conteo conservador: prosa Markdown, sin código, tablas ni bibliografía final."""
    text = re.sub(r'\A---\s*\n.*?\n---\s*\n', '', text, flags=re.S)
    text = re.sub(r'(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$', '', text)
    text = re.sub(r'(?im)^#{1,6}\s+(referencias|bibliograf[ií]a|fuentes)(?:\s.*)?\n[\s\S]*', '', text)
    text = re.sub(r'\$\$[\s\S]*?\$\$|\$[^\n$]*\$|`[^`\n]*`', '', text)
    text = re.sub(r'!\[[^\]]*\]\([^)]*\)|<[^>]*>|https?://\S+', '', text)
    text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
    text = '\n'.join(line for line in text.splitlines() if not line.lstrip().startswith(('#', '|', '>', 'Estado:', 'Licencia:')))
    return len(re.findall(r'[^\W\d_]+(?:[-’\'][^\W\d_]+)*', text, re.UNICODE))


def audit(root=ROOT):
    records = []
    manifest=json.loads((root/'curriculum/lessons.json').read_text(encoding='utf8'))
    for lesson in manifest:
        p=root/'curriculum'/('B'+lesson['block'])/(lesson['id']+'.md')
        data = p.read_bytes()
        text = data.decode('utf-8')
        words = count_words(text)
        declared = bool(re.search(r'^Estado:\s*completa\s*$', text, re.M | re.I))
        developed = bool(re.search(r'^Estado:\s*desarrollada', text, re.M | re.I))
        records.append(dict(id=p.stem, path=p.relative_to(root).as_posix(), words_preliminary=words, sha256=hashlib.sha256(data).hexdigest(), declared_complete=declared, developed=developed, meets_length=words>=5000, other_criteria='not_certified'))
    return dict(total=len(records), meets_length=sum(x['meets_length'] for x in records), declared_complete=sum(x['declared_complete'] for x in records), developed=sum(x['developed'] for x in records), certified_complete=0, lessons=records)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--strict', action='store_true', help='Rechaza cualquier clase declarada completa hasta revisión integral.')
    parser.add_argument('--json', type=Path, help='Escribe inventario detallado.')
    args=parser.parse_args()
    result=audit()
    if args.json:
        args.json.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='lessons'}, ensure_ascii=False))
    manifest=json.loads((ROOT/'curriculum/lessons.json').read_text(encoding='utf8'))
    if result['total']!=len(manifest) or len({x['id'] for x in result['lessons']})!=len(manifest) or (args.strict and result['declared_complete']):
        return 1
    return 0

if __name__=='__main__':
    raise SystemExit(main())
