# Sherlock · ProxyRules

[Loon 配置](https://raw.githubusercontent.com/sherlock817/ProxyRules/main/Loon/Sherlock.conf) · [Quantumult X 配置](https://raw.githubusercontent.com/sherlock817/ProxyRules/main/QuantumultX/Sherlock.conf)

发布前直接使用压缩包里的两个 Sherlock.conf。远程图标和可选检查脚本需要仓库上线。先备份旧配置，再导入为新的本地副本。整个配置更新前请备份本地订阅，避免覆盖。

1. Loon 在「订阅节点」添加服务商地址，名称严格填 Subs，更新节点。若导入时提示缺少 Subs，在本地副本 [Remote Proxy] 下一行填 Subs = 你的订阅网址 再导入。QX 在节点资源添加兼容的订阅并刷新。不要把本地副本提交到 GitHub。
2. 开启规则分流。检查 All 的节点，Pinned 选 All，在 All 里点一个具体节点。OpenAI、Claude、Gemini 选择 Pinned。切换 All 会同时影响三者。若供应商轮换出口，请使用静态出口服务。Main 默认 Failover，按可用性切换，不保证挑选最低延迟。地区组按节点名称筛选，Other 收纳未识别名称。空组请勿选用。
3. 检查请求日志，chatgpt.com 应走 OpenAI，eastmoney.com 走 FinanceCN，tradingview.com 走 FinanceGlobal，doubleclick.net 走 Block。误拦时临时切换 Block 到 DIRECT 会放行整组。第三方列表来自 [blackmatrix7](https://github.com/blackmatrix7/ios_rule_script)，按客户端更新，可单独关闭。规则冲突以日志为准。
4. 默认 DoH 为 Cloudflare 1.1.1.1，QX 对 .cn 另指定阿里 DNS。不可达时在本地更换可用 DoH。双栈下本地 IPv6 直连，其他按域名、地理位置和兜底策略处理。应用内 DNS、系统例外和节点能力都会影响结果。分别用 Wi-Fi 和蜂窝网络检查 [DNS](https://www.dnsleaktest.com/) 与 [IPv6](https://test-ipv6.com/)，核对解析商和出口，异常时先停用配置。
5. HTTP GitHub 链接自动跳转 HTTPS。未启用 MITM。可选脚本每日 09:00 检查公开规则是否可读，失败才通知。检查 check.js 后去掉配置中 cron 或 0 9 行的注释即可。脚本从 main 获取，请保护仓库写权限。
6. 定制时在 routes.txt 按原有格式增加域名后缀，每行以已有策略名开头，子域名放在父域名前。Actions 每日北京时间 04:27、手动或修改源文件时重建配置并检测上游，需允许 Actions 写入 main。自定义改动需重新导入配置。上游列表由客户端直接订阅，工作流不会复制第三方内容。
