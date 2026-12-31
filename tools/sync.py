"""Synchronise self-contained packages. Python 3.9+, no runtime dependencies."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path('skills/musikprompt')
HOSTS = ('chatgpt','antigravity','claude','meta')
LOCK = ROOT/'tools/generated.json'

def encode(data):
    return (json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True)+'\n').encode()

def generate():
    version = json.loads((ROOT/'plugin.json').read_text())['version']
    common = [Path('LICENSE'), *sorted([p.relative_to(ROOT) for p in (ROOT/SKILL/'references').glob('*.md')])]
    for host in HOSTS:
        target = Path('plugins')/host
        for path in common:
            yield target/path, (ROOT/path).read_bytes()
        skill = (ROOT/SKILL/'SKILL.md').read_text()
        if host=='claude':
            # Keep the host-specific trigger and instructions independent of the musical rules.
            adapter = json.loads((ROOT/'tools/claude.json').read_text())
            lines = skill.splitlines(keepends=True)
            index = next(i for i,l in enumerate(lines) if l.startswith('description:'))
            lines[index] = adapter['description']+'\n'
            lines.insert(next(i for i,l in enumerate(lines) if l.startswith('## ')), adapter['instructions'])
            skill = ''.join(lines)
        yield target/SKILL/'SKILL.md',skill.encode()
        if host in ('chatgpt','meta'):
            path=SKILL/'agents/openai.yaml'
            yield target/path,(ROOT/path).read_bytes()
        if host in ('chatgpt','antigravity'):
            yield target/'assets/note.svg',(ROOT/'assets/note.svg').read_bytes()
        if host=='chatgpt':
            for name in ['plugin.json','.codex-plugin/plugin.json']:
                data=(ROOT/name).read_bytes()
                if json.loads(data)['version']!=version:
                    raise SystemExit('Versionskonflikt im Hauptpaket')
                yield target/name,data
        if host in ('claude','antigravity'):
            path=target/('.claude-plugin/plugin.json' if host=='claude' else 'plugin.json')
            data=json.loads((ROOT/path).read_text())
            data['version']=version
            yield path,(json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--zip',type=Path,metavar='DIR')
    args=parser.parse_args()
    outputs=dict(generate())
    hashes={str(p):hashlib.sha256(v).hexdigest() for p,v in outputs.items()
            if p.name!='plugin.json' or p.parts[1]=='chatgpt'}
    previous=json.loads(LOCK.read_text())
    stale=set(previous)-set(hashes)
    if stale:
        raise SystemExit('Entfernte Dateien vor dem Abgleich manuell prüfen: '+str(sorted(stale)))
    outputs[LOCK.relative_to(ROOT)]=encode(hashes)
    pending=[]
    for path,data in outputs.items():
        dest=ROOT/path
        if dest.is_symlink() or dest.resolve()!=dest:
            raise SystemExit('Unerwartete Verknüpfung: '+str(path))
        if dest.exists():
            old=dest.read_bytes()
            if old==data:
                continue
            if str(path) in hashes and hashlib.sha256(old).hexdigest()!=previous.get(str(path)):
                raise SystemExit('Lokale Änderung, zuerst abgleichen: '+str(path))
        pending.append((dest,data))
    if pending and not args.write:
        raise SystemExit('Abgleich nötig: '+', '.join(str(p.relative_to(ROOT)) for p,_ in pending))
    for path,data in pending:
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(data)
    if args.zip:
        if (ROOT/'plugins') in (args.zip.resolve(),*args.zip.resolve().parents):
            raise SystemExit('ZIP-Ziel außerhalb von plugins wählen')
        args.zip.mkdir(parents=True,exist_ok=True)
        for host in HOSTS:
            base=ROOT/'plugins'/host
            with ZipFile(args.zip/f'Musik-Universal-Prompt-Ersteller-{host}.zip','w',ZIP_DEFLATED) as z:
                files={ROOT/p for p in outputs if base in (ROOT/p).parents}
                files.add(base/'README.md')
                if host=='claude':
                    files.add(base/'.claude-plugin/marketplace.json')
                for p in sorted(files):
                    if p.is_symlink() or p.resolve()!=p:
                        raise SystemExit('Unerwartete Verknüpfung: '+str(p))
                    z.write(p,p.relative_to(base))
    print(f'{len(HOSTS)} Varianten geprüft, {len(pending)} Dateien aktualisiert.')

if __name__=='__main__':
    main()
