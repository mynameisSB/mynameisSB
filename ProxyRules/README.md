# Proxy Rules

多平台代理分流规则精选与维护项目。采用混合维护方式：参考上游规则项目、核对其他公开来源，并维护本项目自己的补充规则。

## 设计原则

- **平台分开**：每种客户端使用独立目录和原生规则格式，不混用语法。
- **混合来源**：以 blackmatrix7/ios_rule_script 作为重要参考来源，同时交叉核对其他规则项目；缺失部分自行补充。
- **尊重许可**：不把上游规则文件未经许可整包复制到本仓库。对许可不允许或不明确的内容，提供上游引用或重新独立验证编写。
- **可追溯**：每条规则记录来源、用途、最后核验时间。
- **先验证再发布**：不为凑数量添加未经验证的域名；区分精确主机、域名后缀、关键词和 IP/CIDR。
- **避免误分流**：登录、CDN、云服务等共享域名需标注可能影响的其他应用。

## 客户端目录

| 客户端 | 目录 | 主要格式 |
|---|---|---|
| Quantumult X | [QuantumultX](./QuantumultX/README.md) | .list / .conf |
| Clash / Mihomo | [Clash](./Clash/README.md) | YAML |
| Shadowrocket | [Shadowrocket](./Shadowrocket/README.md) | .list |
| Surge | [Surge](./Surge/README.md) | .list / .sgmodule |
| Loon | [Loon](./Loon/README.md) | .list / .plugin |
| Stash | [Stash](./Stash/README.md) | YAML |

## 规则分类规划

AI、Google、Apple、社交、即时通讯、影音、音乐、办公、开发、游戏、支付、中国大陆直连、广告与隐私。

## 上游参考

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)
- 其他来源将在对应分类 README 中逐项注明。

## 现有独立规则

原仓库已有的 Muse 与 Gemini 规则先保留，不覆盖、不删除：
- [Quantumult X Muse](../QuantumultX/Muse.list)
- [Quantumult X Gemini](../QuantumultX/Gemini.list)

## 订阅入口与自动检查

- [全部客户端 Raw 订阅链接](./SUBSCRIPTIONS.md)
- [规则格式检查脚本](../scripts/validate_rules.py)
- [GitHub Actions 自动检查](../.github/workflows/validate-rules.yml)

每次修改规则目录或检查脚本时，GitHub Actions 会自动检查规则格式、YAML 结构和文件内重复项；也可在 Actions 页面手动运行。自动检查通过不等于客户端实机兼容性测试通过。

## 当前进度

- Quantumult X：已整理 ChatGPT、Claude、Google、Apple、Telegram、YouTube、Netflix、Instagram、Facebook、GitHub、Discord、Spotify、WhatsApp、Threads、X、Microsoft、OneDrive、Notion、PayPal 等精选规则；原有 Muse 与 Gemini 文件保留在仓库根目录旧路径。
- Clash / Mihomo、Shadowrocket、Surge、Loon、Stash：上述服务规则已按各客户端格式转换并建立目录索引；AI 类 ChatGPT、Claude、Gemini、Muse 也已完成首批转换。
- 当前跨平台规则以域名规则为主，不包含完整 IP/CIDR 库；尚未声称通过所有客户端实机测试。共享域名可能造成产品间交叉匹配，使用前应结合 DNS/连接日志验证。
- 后续工作：补充中国大陆直连、广告与隐私、游戏等分类；完善来源记录、自动化格式检查与 Raw 订阅示例。

