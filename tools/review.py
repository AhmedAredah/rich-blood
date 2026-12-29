"""Compare declared source names with native declarations. Never infer behavioral parity."""
import json, re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
api=json.loads((root/'api.json').read_text())
declared=set()
for source in root.glob('*.blood'):
    namespace = ''
    owner = None
    for line in source.read_text().splitlines():
        if match := re.match(r'namespace (\S+)', line):
            namespace = match[1]
            owner = None
        if match := re.match(r'pub (fn|struct|enum|trait|service|const|type) ([\w.#]+)', line):
            name = namespace + '.' + match[2].replace('r#', '')
            declared.add(name)
            if match[1] in ('struct','enum','trait','service'):
                owner, kind = name, match[1]
                line = line.partition('{')[2]
        elif match := re.match(r'impl(?:<.*?>)? [\w.]+(?:<.+?>)? for ([\w.]+)', line):
            owner = match[1]
            if '.' not in owner:
                owner = namespace + '.' + owner
            kind = 'impl'
            line = line.partition('{')[2]
        if owner:
            if kind == 'struct':
                fields = re.findall(r'\bpub (?:r#)?(\w+):',line)
            elif kind == 'enum':
                fields = re.findall(r'(?:^|,)\s*(?:r#)?(\w+)',line)
            else:
                fields = re.findall(r'\bfn (?:r#)?(\w+)',line)
            declared.update(owner+'.'+field for field in fields)
            if line.startswith('}') or line.rstrip().endswith('}') and not line.startswith('    '):
                owner = None
result={}
for module,items in api.items():
    if module.startswith('rich._'):continue
    missing=[]
    matched=[]
    for item in items:
        name=module+'.'+item['name']
        if name.endswith('.__init__'):name=name[:-8]+'new'
        (matched if name in declared else missing).append(item['name'])
    result[module]={'names_found':matched,'needs_review':missing}
report=['# Public name review','', 'Source declarations matched by spelling only. Properties, inheritance, constructors, defaults, generated methods and dynamic behavior still need manual review. See api.json for signatures.','', '| Module | Found | Unmatched |','|---|---:|---|']
for name,row in result.items():
    report.append(f"| {name} | {len(row['names_found'])} | "+', '.join('`'+s+'`' for s in row['needs_review'])+' |')
(root/'REVIEW.md').write_text('\n'.join(report)+'\n')
print('Names found:',sum(len(r['names_found']) for r in result.values()))
print('Names needing review:',sum(len(r['needs_review']) for r in result.values()))
