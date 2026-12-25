from pathlib import Path
import re,sys,os
os.chdir(Path(__file__).resolve().parent)
base='https://raw.githubusercontent.com/sherlock817/ProxyRules/main/'
regions=dict(HK='香港|港岛|Hong ?Kong|🇭🇰|HK',TW='台湾|台灣|臺灣|台北|Taiwan|🇹🇼|TW',JP='日本|东京|大阪|Japan|Tokyo|🇯🇵|JP',SG='新加坡|狮城|Singapore|🇸🇬|SG',US='美国|美國|洛杉矶|纽约|USA?|United States|🇺🇸',KR='韩国|韓國|首尔|Korea|🇰🇷|KR',UK='英国|英國|伦敦|London|Britain|🇬🇧|UK|GB')
for k,v in regions.items():
 regions[k]='|'.join('(?<![a-z])'+w+'(?![a-z])' if w.isascii() else w for w in v.split('|'))
regions['Other']='^(?!.*(?:'+'|'.join(regions.values())+')).*$'
regions['All']='.+'
for k in regions:
 regions[k]='^(?!.*(?:剩余流量|到期时间|流量重置|套餐到期|官网地址|订阅过期|Traffic Left|Expire Date))(?=.*(?:'+regions[k]+')).+$'
assert not re.search(regions['All'],'剩余流量 20GB',re.I)
for sample,key in [('香港01','HK'),('USA 2','US'),('DE 03','Other'),('东京','JP'),('Russia','Other')]:
 assert re.search(regions[key],sample,re.I)
routes={}
for l in Path('routes.txt').read_text(encoding='utf8').splitlines():
 if not l.strip() or l.startswith('#'): continue
 g,*ds=l.split()
 assert g in 'Grok Perplexity Cursor Copilot OneDrive AppleGlobal CloudDev Steam Discord Reddit Disney News Block OpenAI Claude Gemini FinanceCN FinanceGlobal YouTube Spotify Netflix Telegram X GitHub Google Microsoft Apple DIRECT Main'.split() and ds
 for d in ds:
  assert re.fullmatch('[a-z0-9.-]+',d) and d not in routes
  routes[d]=g
for q,folder in enumerate(['Loon','QuantumultX']):
 a=['# Sherlock 2.2 | Add subscriptions locally. Never commit credentials.']
 domestic=['cn']+[d for d,g in routes.items() if g in ('DIRECT','FinanceCN') and d!='cn' and not d.endswith('.cn')]
 localdns='https://dns.alidns.com/dns-query'
 if q:
  a+=['[general]','server_check_url = https://www.gstatic.com/generate_204','[dns]','no-system','doh-server = https://1.1.1.1/dns-query',*[f'doh-server = /{h}/'+localdns for d in domestic for h in ([d] if d!='cn' else [])+['*.'+d]],'[server_remote]','[server_local]','[policy]']
 else:
  a+=['[General]','ip-mode = dual','doh-server = https://1.1.1.1/dns-query','[Host]',*[h+' = server:'+localdns for d in domestic for h in ([d] if d!='cn' else [])+['*.'+d]],'[Remote Proxy]','[Proxy]','[Remote Filter]']
  a += [f'F{k} = NameRegex, FilterKey = "(?i){v}"' for k,v in regions.items()]
  a+=['[Proxy Group]']
 def group(k,members,kind=None):
  key={'国内直连':'Direct','漏网之鱼':'Final'}.get(k,k)
  icon=base+'Icons/'+key+'.png?v=21'
  assert Path('Icons/'+key+'.png').exists(),k
  if q: a.append(f'{kind or "static"} = {k}, {members}, img-url={icon}')
  else: a.append(f'{k} = {kind or "select"},{members},img-url={icon}')
 for k,v in regions.items():
  selector='server-tag-regex=(?i)'+v if q else 'F'+k
  group(k,selector)
  group('Auto'+k,selector+(', check-interval=900, tolerance=80' if q else ',url=https://www.gstatic.com/generate_204,interval=900,tolerance=80'),'url-latency-benchmark' if q else 'url-test')
 group('Failover','server-tag-regex=(?i)'+regions['All']+', check-interval=600' if q else 'FAll,url=https://www.gstatic.com/generate_204,interval=600','available' if q else 'fallback')
 group('Main','Failover,AutoAll,'+','.join('Auto'+k for k in regions if k!='All')+','+','.join(regions))
 group('国内直连','DIRECT,Main')
 group('漏网之鱼','Main,DIRECT,REJECT')
 group('Pinned','All,US,JP,SG,TW,HK,KR,UK,Other')
 for g in dict.fromkeys(routes.values()):
  if g in ('DIRECT','Main'):continue
  group(g,'reject,direct' if q and g=='Block' else 'REJECT,DIRECT' if g=='Block' else 'Pinned,Main,US,JP,SG,TW,HK,KR,UK,Other' if g in ['OpenAI','Claude','Gemini','Grok','Cursor','Copilot','Perplexity'] else 'DIRECT,Main' if g in ['FinanceCN','Apple','Microsoft'] else 'Main,Pinned,AutoHK,AutoTW,AutoJP,AutoSG,AutoUS,AutoKR,AutoUK,AutoOther,HK,TW,JP,SG,US,KR,UK,Other,DIRECT')
 a+=['[filter_local]' if q else '[Rule]']
 for d,g in sorted(routes.items(),key=lambda x:-x[0].count('.')):a.append(('host-suffix' if q else 'DOMAIN-SUFFIX')+','+d+','+('国内直连' if g=='DIRECT' else g))
 for ip in ['10.0.0.0/8','172.16.0.0/12','192.168.0.0/16','127.0.0.0/8','::1/128','fc00::/7','fe80::/10']:
  a.append((('ip6-cidr' if q else 'IP-CIDR6') if ':' in ip else 'IP-CIDR')+','+ip+',DIRECT'+('' if q else ',no-resolve'))
 a+=['GEOIP,CN,国内直连','FINAL,漏网之鱼']
 a+=['[filter_remote]' if q else '[Remote Rule]']
 for name,g in [('Advertising','Block'),('Telegram','Telegram'),('ChinaMax','国内直连')]:
  url=f'https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/{folder}/{name}/{name}.list'
  a.append(url+f', tag={name}, '+('force-policy='+g+', update-interval=86400' if q else 'policy='+g)+', enabled=true')
 a+=['[rewrite_local]',r'^http://github\.com/(.*) url 302 https://github.com/$1','[task_local]','# 0 9 * * * '+base+'check.js, tag=RulesCheck, enabled=true'] if q else ['[URL Rewrite]',r'^http://github\.com/(.*) https://github.com/$1 302','[Script]','# cron "0 9 * * *" script-path='+base+'check.js,tag=RulesCheck,enable=true']
 a.append('# 0 10 * * * '+base+'exit.js, tag=ExitCheck, enabled=true' if q else '# cron "0 10 * * *" script-path='+base+'exit.js,tag=ExitCheck,enable=true')
 Path(folder+'/Sherlock.conf').write_text('\n'.join(a)+'\n',encoding='utf8')
 print(folder,len(routes),len(a))
