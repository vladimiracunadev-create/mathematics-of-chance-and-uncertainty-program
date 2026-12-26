"""Comprueba enlaces e imágenes relativos (y anclas) de los documentos Markdown. Sin red."""
import os, re, sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.audit_curriculum import strip_fences  # noqa: E402
SKIP_DIRS = {'.git', '.claude', 'node_modules', 'legacy'}
LINK = re.compile(r'!?\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)')


def strip_code(text):
    text = strip_fences(text)
    return re.sub(r'`[^`\n]*`', '', text)


def slug(heading):
    h = re.sub(r'<[^>]+>|`|\*|\[([^\]]*)\]\([^)]*\)', r'\1', heading).strip().lower()
    h = re.sub(r'[^\w\- ]', '', h, flags=re.UNICODE)
    return h.replace(' ', '-')


def anchors(path, cache={}):
    if path not in cache:
        text = strip_code(path.read_text(encoding='utf-8'))
        seen, out = {}, set()
        for h in re.findall(r'(?m)^#{1,6}\s+(.+?)\s*#*$', text):
            s = slug(h)
            n = seen.get(s, 0)
            seen[s] = n + 1
            out.add(s if n == 0 else f'{s}-{n}')
        cache[path] = out
    return cache[path]


def check(root=ROOT):
    root = Path(os.path.normpath(root))
    errors = []
    for md in sorted(root.rglob('*.md')):
        if SKIP_DIRS & set(md.relative_to(root).parts):
            continue
        for target in LINK.findall(strip_code(md.read_text(encoding='utf-8'))):
            if re.match(r'^(https?:|mailto:|data:)', target):
                continue
            path, _, frag = target.partition('#')
            dest = md if not path else Path(os.path.normpath(md.parent / unquote(path)))
            if not str(dest).startswith(str(root)):
                errors.append(f'{md.relative_to(root)}: sale del repositorio → {target}')
                continue
            if not dest.exists():
                errors.append(f'{md.relative_to(root)}: no existe → {target}')
            elif frag and dest.suffix == '.md' and dest.is_file() and unquote(frag).lower() not in anchors(dest):
                errors.append(f'{md.relative_to(root)}: ancla inexistente → {target}')
    return errors


if __name__ == '__main__':
    errs = check()
    for e in errs:
        print(e)
    print(f'{len(errs)} enlaces rotos')
    sys.exit(1 if errs else 0)
