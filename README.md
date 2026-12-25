# Sherlock 2.2 · ProxyRules

[下载 Loon](https://raw.githubusercontent.com/sherlock817/ProxyRules/main/Loon/Sherlock.conf) · [下载 Quantumult X](https://raw.githubusercontent.com/sherlock817/ProxyRules/main/QuantumultX/Sherlock.conf) · [构建状态](https://github.com/sherlock817/ProxyRules/actions) · [编辑规则](routes.txt)

## 从旧版升级

备份配置和订阅，在客户端将上方链接导入为新的本地副本，添加自己的节点订阅并刷新。Loon 现在按所有订阅的节点名筛选，无需命名为 Subs。切换至规则模式，首次检查 All 是否有可用节点。整份配置更新前先备份，节点地址、密钥和自定义私有域名请保留在本机。

| 目的 | 选择 | 行为 |
|---|---|---|
| 国内直连 | DIRECT 或 Main | 默认直连。控制普通国内域名、ChinaMax 和 GEOIP CN，局域网仍直连，独立服务保持原策略 |
| 漏网之鱼 | Main、DIRECT 或 REJECT | 默认 Main，仅控制未匹配流量。选 DIRECT 会让这些请求直接发出，REJECT 会阻断 |
| 平时上网 | Main → Failover | 600 秒可用性检查，按顺序故障转移 |
| 自动测速 | Main → AutoAll 或 AutoJP 等 | 900 秒周期，容差 80 毫秒，实际调度由客户端决定 |
| 固定节点 | Pinned → All → 具体节点 | 默认供七组 AI 服务共用，切勿选自动组 |
| AI 分开走 | 例如 Claude → JP，OpenAI → US | 再分别进入 JP、US 手选节点。节点运营商仍可能更换出口 |
| 广告误拦 | Block → DIRECT | 临时放行整组，定位后恢复 REJECT |
| 回退旧版 | 切回原本地副本 | [旧版提交](https://github.com/sherlock817/ProxyRules/tree/7e2c5d1ac3c7e2e3204ea34d7178bffbfd21c4f5) |

![手选日本](Icons/JP.png) ![自动日本](Icons/AutoJP.png) ![固定](Icons/Pinned.png) ![广告](Icons/Block.png)

七个地区的手选组使用旗帜，自动组使用地区缩写。42 个图标来自 [Koolson/Qure Color](https://github.com/Koolson/Qure)，仅供非商业学习参考，权利归原作者。另有 8 个沿用 Sherlock 图标。[完整图标对照与出处](Icons/README.md)。支持 HK、TW、JP、SG、US、KR、UK、Other。按名称识别，地区混写可能重复，空组请勿选用。自动测试可能增加耗电和流量。

## 服务去向

| 默认首选 | 服务 |
|---|---|
| Pinned | OpenAI、Claude、Gemini、Grok、Perplexity、Copilot、Cursor |
| DIRECT | FinanceCN、Apple、Microsoft、中国域名及 IP、局域网 |
| Main | FinanceGlobal、News、GitHub、CloudDev、OneDrive、AppleGlobal、Google |
| Main | YouTube、Netflix、Disney、Spotify、Steam、Discord、Reddit、Telegram、X 及兜底流量 |

以上按配置首选项列出。客户端可记忆之前的选择。按域名分流，多个应用共享的认证与 CDN 域名无法逐个应用隔离。Codex 共享 OpenAI 相关域名。AppleGlobal 包含 App Store、TestFlight、开发者和播客，若下载变慢，可单独选 DIRECT。微软与 Apple 的其他匹配项优先直连。

## 验收与隐私

1. 看请求日志，核对 chatgpt.com → OpenAI、finance.google.com → FinanceGlobal、sse.com.cn → FinanceCN、onedrive.live.com → OneDrive、doubleclick.net → Block。远程 [blackmatrix7](https://github.com/blackmatrix7/ios_rule_script) 的 Advertising、ChinaMax、Telegram 列表由客户端更新，冲突以客户端日志为准。
2. 默认 Cloudflare DoH，.cn 及清单中的国内直连、金融域名使用阿里 DoH。此范围不覆盖 ChinaMax 全部条目。若默认解析不可达，在本地更换。分别用 Wi-Fi、蜂窝检查 [DNS](https://www.dnsleaktest.com/) 与 [IPv6](https://test-ipv6.com/)，核对解析商和双栈出口。应用内 DNS 和系统例外仍可能影响结果。
3. GitHub HTTP 链接升级为 HTTPS。默认无 MITM。两项脚本均已注释，审阅后按需取消对应行注释。09:00 的 [check.js](check.js) 检查公开规则文件，失败通知。10:00 的 [exit.js](exit.js) 请求 Cloudflare 并在本机通知中显示此次请求的公网 IP、地区和机房，注意锁屏隐私。结果只代表该请求，不代表 AI 出口。
4. 编辑 routes.txt，每行填已有策略名和空格分开的域名后缀。构建自动优先排列更具体的域名。Actions 每天北京时间 04:27、手动或源文件变化时重建并检查两端一致性和上游列表。需允许工作流写入 main。生成文件不宜直接编辑，自定义规则变化后重新导入。

## 语法与设计参考

[Loon 示例](https://github.com/Loon0x00/LoonExampleConfig/blob/master/example.conf) · [QX 示例](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf) · [Repcz](https://github.com/Repcz/Tool/blob/X/Loon/Loon.conf) · [ByteTimes](https://github.com/ByteTimes/FilterRules/blob/Rules/QuantumultX.conf)
