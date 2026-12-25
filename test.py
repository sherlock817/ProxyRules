from pathlib import Path
import re
profiles=[]
for folder in ('Loon','QuantumultX'):
 lines=Path(folder+'/Sherlock.conf').read_text().splitlines()
 groups={}
 domains={}
 for line in lines:
  if 'img-url=' in line:
   name,rest=line.split(' = ',1)
   fields=[x.strip() for x in rest.split(',')]
   if folder=='QuantumultX': name=fields.pop(0)
   else:fields.pop(0)
   assert name not in groups and Path('Icons/'+line.split('/Icons/')[-1].split('?')[0]).exists()
   groups[name]=[v for v in fields if '=' not in v and not v.startswith('FAll')]
  if line.lower().startswith(('domain-suffix,','host-suffix,')):
   _,d,g=line.split(',')
   assert d not in domains and (g in groups or g=='DIRECT')
   domains[d]=g
 for name,children in groups.items():
  for child in children:
   assert child in groups or child.upper() in ('DIRECT','REJECT') or any(x.startswith(child+' = NameRegex') for x in lines),(name,child)
 def visit(k,seen):
  assert k not in seen,k
  for child in groups.get(k,[]):visit(child,seen|{k})
 for k in groups:visit(k,set())
 for d,g in domains.items():
  assert next(v for key,v in domains.items() if d==key or d.endswith('.'+key))==g,d
 for d,g in [('copilot.microsoft.com','Copilot'),('gemini.google.com','Gemini'),('onedrive.live.com','OneDrive'),('ads.youtube.com','Block'),('sse.com.cn','FinanceCN'),('finance.google.com','FinanceGlobal'),('apps.apple.com','AppleGlobal')]:
  assert domains[d]==g
 assert lines.count('FINAL,漏网之鱼')==1 and len(groups)==50
 assert groups['国内直连']==['DIRECT','Main']
 assert groups['漏网之鱼']==['Main','DIRECT','REJECT']
 assert 'GEOIP,CN,国内直连' in lines
 assert any('ChinaMax.list' in l and 'policy=国内直连,' in l for l in lines)
 assert domains['baidu.com']==domains['cn']=='国内直连'
 assert sum(l.lower().startswith(('ip-cidr','ip6-cidr')) and ',DIRECT' in l for l in lines)==7
 profiles.append(domains)
 print(folder,len(groups),'groups checked')
assert profiles[0]==profiles[1]
