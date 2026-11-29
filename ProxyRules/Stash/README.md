# Stash

Stash 专用规则目录。仅存放 Stash / Mihomo 兼容的 YAML 规则集，并记录 Stash 版本或内核兼容要求。

## 规则分类
AI、Google、Apple、Social、Messaging、Streaming、Music、Productivity、Developer、Gaming、Payment、China、Advertising。

## 发布要求
验证 YAML、规则类型与引用方式；不假定其他客户端 YAML 文件可直接无修改使用。

## AI service rules (initial conversion)

- [ChatGPT.yaml](./ChatGPT.yaml)
- [Claude.yaml](./Claude.yaml)
- [Gemini.yaml](./Gemini.yaml)
- [Muse.yaml](./Muse.yaml)

The files above contain domain-only rules converted from the curated inventory in the Quantumult X directory. They do not include IP ranges, user-agent rules, or all service endpoints. Policy names such as `ChatGPT`, `Claude`, `Gemini`, and `Muse` must correspond to policies/groups configured in your client.


## Curated rule-provider files

- [ChatGPT.yaml](./ChatGPT.yaml)
- [Claude.yaml](./Claude.yaml)
- [Gemini.yaml](./Gemini.yaml)
- [Muse.yaml](./Muse.yaml)
- [Google.yaml](./Google.yaml)
- [Apple.yaml](./Apple.yaml)
- [Telegram.yaml](./Telegram.yaml)
- [YouTube.yaml](./YouTube.yaml)
- [Netflix.yaml](./Netflix.yaml)
- [Instagram.yaml](./Instagram.yaml)
- [Facebook.yaml](./Facebook.yaml)
- [GitHub.yaml](./GitHub.yaml)
- [Discord.yaml](./Discord.yaml)
- [Spotify.yaml](./Spotify.yaml)
- [WhatsApp.yaml](./WhatsApp.yaml)
- [Threads.yaml](./Threads.yaml)
- [X.yaml](./X.yaml)
- [Microsoft.yaml](./Microsoft.yaml)
- [OneDrive.yaml](./OneDrive.yaml)
- [Notion.yaml](./Notion.yaml)
- [PayPal.yaml](./PayPal.yaml)

These are domain-only rules converted from the curated Quantumult X inventory. Clash/Stash YAML files use a classical `payload` format; list files use typed domain rules with the matching policy name. They do not include IP ranges or guarantee complete endpoint coverage. Shared infrastructure (especially Google and Meta domains) can overlap across products. Confirm policy/group names in your client before use.
