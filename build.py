from pathlib import Path
import re,sys,os
os.chdir(Path(__file__).resolve().parent)
base='https://raw.githubusercontent.com/sherlock817/ProxyRules/main/'
regions=dict(HK='香港|港岛|Hong ?Kong|🇭🇰|HK',TW='台湾|台灣|臺灣|台北|Taiwan|🇹🇼|TW',JP='日本|东京|大阪|Japan|Tokyo|🇯🇵|JP',SG='新加坡|狮城|Singapore|🇸🇬|SG',US='美国|美國|洛杉矶|纽约|USA?|United States|🇺🇸',KR='韩国|韓國|首尔|Korea|🇰🇷|KR',UK='英国|英國|伦敦|London|Britain|🇬🇧|UK|GB')
for k,v in regions.items():
 regions[k]='|'.join('(?<![a-z])'+w+'(?![a-z])' if w.isascii() else w for w in v.split('|'))
regions['Other']='^(?!.*(?:'+'|'.join(regions.values())+')).*$'
regions['All']='.+'
for sample,key in [('香港01','HK'),('USA 2','US'),('DE 03','Other'),('东京','JP'),('Russia','Other')]:
 assert re.search(regions[key],sample,re.I)
routes={}
for l in Path('routes.txt').read_text(encoding='utf8').splitlines():
 if not l.strip() or l.startswith('#'): continue
 g,*ds=l.split()
 assert g in 'Block OpenAI Claude Gemini FinanceCN FinanceGlobal YouTube Spotify Netflix Telegram X GitHub Google Microsoft Apple DIRECT Main'.split() and ds
 for d in ds:
  assert re.fullmatch('[a-z0-9.-]+',d) and d not in routes
  routes[d]=g
for q,folder in enumerate(['Loon','QuantumultX']):
 a=['# Sherlock | Add subscription locally as Subs']
 if q:
  a+=['[general]','server_check_url = https://www.gstatic.com/generate_204','[dns]','no-system','doh-server = https://1.1.1.1/dns-query','doh-server = /*.cn/https://dns.alidns.com/dns-query','[server_remote]','[server_local]','[policy]']
 else:
  a+=['[General]','ip-mode = dual','doh-server = https://1.1.1.1/dns-query','[Remote Proxy]','[Proxy]','[Remote Filter]']
  a += [f'F{k} = NameRegex,Subs,FilterKey = "(?i){v}"' for k,v in regions.items()]
  a+=['[Proxy Group]']
 def group(k,members,kind=None):
  icon=base+'Icons/'+k+'.png'
  if q: a.append(f'{kind or "static"} = {k}, {members}, img-url={icon}')
  else: a.append(f'{k} = {kind or "select"},{members},img-url={icon}')
 for k,v in regions.items():
  group(k,'server-tag-regex=(?i)'+v if q else 'F'+k)
 group('Failover','server-tag-regex=.+, check-interval=600' if q else 'FAll,url=https://www.gstatic.com/generate_204,interval=600','available' if q else 'fallback')
 group('Main','Failover,'+','.join(regions))
 group('Pinned','All,US,JP,SG,TW,HK,KR,UK,Other')
 for g in dict.fromkeys(routes.values()):
  if g in ('DIRECT','Main'):continue
  group(g,'reject,direct' if q and g=='Block' else 'REJECT,DIRECT' if g=='Block' else 'Pinned,Main' if g in ['OpenAI','Claude','Gemini'] else 'DIRECT,Main' if g in ['FinanceCN','Apple','Microsoft'] else 'Main,Pinned,HK,TW,JP,SG,US,KR,UK,Other,DIRECT')
 a+=['[filter_local]' if q else '[Rule]']
 for d,g in routes.items():a.append(('host-suffix' if q else 'DOMAIN-SUFFIX')+','+d+','+g)
 for ip in ['10.0.0.0/8','172.16.0.0/12','192.168.0.0/16','127.0.0.0/8','::1/128','fc00::/7','fe80::/10']:
  a.append((('ip6-cidr' if q else 'IP-CIDR6') if ':' in ip else 'IP-CIDR')+','+ip+',DIRECT'+('' if q else ',no-resolve'))
 a+=['GEOIP,CN,DIRECT','FINAL,Main']
 a+=['[filter_remote]' if q else '[Remote Rule]']
 for name,g in [('Advertising','Block'),('Telegram','Telegram'),('ChinaMax','DIRECT')]:
  url=f'https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/{folder}/{name}/{name}.list'
  a.append(url+f', tag={name}, '+('force-policy='+g+', update-interval=86400' if q else 'policy='+g)+', enabled=true')
 a+=['[rewrite_local]',r'^http://github\.com/(.*) url 302 https://github.com/$1','[task_local]','# 0 9 * * * '+base+'check.js, tag=RulesCheck, enabled=true'] if q else ['[URL Rewrite]',r'^http://github\.com/(.*) https://github.com/$1 302','[Script]','# cron "0 9 * * *" script-path='+base+'check.js,tag=RulesCheck,enable=true']
 Path(folder+'/Sherlock.conf').write_text('\n'.join(a)+'\n',encoding='utf8')
 print(folder,len(routes),len(a))
