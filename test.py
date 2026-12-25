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
   assert name not in groups and Path('Icons/'+name+'.png').exists()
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
 assert lines.count('FINAL,Main')==1 and len(groups)==48
 profiles.append(domains)
 print(folder,len(groups),'groups checked')
assert profiles[0]==profiles[1]
