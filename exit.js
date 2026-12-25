// Optional: show the exit used for this Cloudflare request.
const url="https://www.cloudflare.com/cdn-cgi/trace";
const q=typeof $task!=="undefined";
function show(body){
 const read=k=>((body||"").match(new RegExp("^"+k+"=(.+)$","m"))||[])[1]||"?";
 const title="Sherlock · "+read("loc");
 const msg=read("ip")==="?"?"出口检测失败":read("ip")+" · "+read("colo");
 if(q)$notify(title,"Cloudflare",msg);
 else $notification.post(title,"Cloudflare",msg);
 $done({});
}
if(q)$task.fetch({url}).then(r=>show(r.body),()=>show(""));
else $httpClient.get(url,(err,r,b)=>show(err?"":b));
