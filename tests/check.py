"""在專案根目錄執行，僅需 Python 3.9 以上。"""
import csv,re
from pathlib import Path
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[1]
case=root/'examples/life-game'
skills=case/'skills'
def check(ok,msg):
    if not ok: raise ValueError(str(msg))
for doc in root.rglob('*.md'):
    for url in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf8')):
        check((doc.parent/url).exists(),(doc,url))
for folder,n in [(root/'assets/guide',6),(case/'cards',14)]:
    pics=list(folder.glob('*.png'))
    check(len(pics)==n,folder)
    for f in pics: check(f.read_bytes()[1:4]==b'PNG',f)
edits=list((case/'cards/editable').glob('*.svg'))
check(len(edits)==4,'SVG')
for f in edits: ET.parse(f)
files=list(skills.glob('*/SKILL.md'))
check(len(files)==11,'skills')
dispatch=skills/'life-game-agent'
rules=(dispatch/'SKILL.md').read_text(encoding='utf8')
chapter=set()
for f in files:
    name=f.parent.name
    header,body=f.read_text(encoding='utf8').split('---',2)[1:]
    check('name: '+name+'\n' in header and 'description: ' in header,f)
    if f.parent==dispatch: continue
    num=re.search(r'# 第(\d+)章',body)[1]
    chapter.add(num)
    check('|'+num+'|'+name+'|' in rules,name)
    check((dispatch/'references'/(num+'.md')).read_text(encoding='utf8').strip()==body.strip(),num)
    check((case/'cards'/('05-VSC-'+num+'.png')).exists(),num)
check(chapter=={f'{i:02}' for i in range(1,11)},chapter)
with (root/'tests/cases.csv').open(encoding='utf8') as f: rows=list(csv.reader(f))[1:]
check(len(rows)==30 and all(len(row)==4 for row in rows),'cases')
for row in rows[:20]:check(set(row[2].split('+'))<=chapter,row)
print('OK: local links / 20 PNG / 4 SVG / 11 skills / 10 snapshots / 30 case definitions')
