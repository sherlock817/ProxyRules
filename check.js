// Checks only the public rules file. No device metadata is added.
const url="https://raw.githubusercontent.com/sherlock817/ProxyRules/main/routes.txt";
const q=typeof $task!=="undefined";
function finish(ok){
 if(!ok){
  if(q) $notify("ProxyRules","规则检查失败","请检查 GitHub 连通性和仓库状态");
  else $notification.post("ProxyRules","规则检查失败","请检查 GitHub 连通性和仓库状态");
 }
 $done({});
}
if(q) $task.fetch({url}).then(r=>finish(r.statusCode===200 && r.body.includes("OpenAI ")),()=>finish(false));
else $httpClient.get(url,(err,r,b)=>finish(!err && !!b && b.includes("OpenAI ")));
