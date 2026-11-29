# Shadowrocket

Shadowrocket 专用规则目录。仅存放 Shadowrocket 可识别的规则格式。

## 规则分类
AI、Google、Apple、Social、Messaging、Streaming、Music、Productivity、Developer、Gaming、Payment、China、Advertising。

## 发布要求
保持独立的 .list 文件；检查规则类型、策略名和语法，不将 Quantumult X 专属字段直接复制过来。

## AI service rules (initial conversion)

- [ChatGPT.list](./ChatGPT.list)
- [Claude.list](./Claude.list)
- [Gemini.list](./Gemini.list)
- [Muse.list](./Muse.list)

The files above contain domain-only rules converted from the curated inventory in the Quantumult X directory. They do not include IP ranges, user-agent rules, or all service endpoints. Policy names such as `ChatGPT`, `Claude`, `Gemini`, and `Muse` must correspond to policies/groups configured in your client.


## Curated rule files

- [ChatGPT.list](./ChatGPT.list)
- [Claude.list](./Claude.list)
- [Gemini.list](./Gemini.list)
- [Muse.list](./Muse.list)
- [Google.list](./Google.list)
- [Apple.list](./Apple.list)
- [Telegram.list](./Telegram.list)
- [YouTube.list](./YouTube.list)
- [Netflix.list](./Netflix.list)
- [Instagram.list](./Instagram.list)
- [Facebook.list](./Facebook.list)
- [GitHub.list](./GitHub.list)
- [Discord.list](./Discord.list)
- [Spotify.list](./Spotify.list)
- [WhatsApp.list](./WhatsApp.list)
- [Threads.list](./Threads.list)
- [X.list](./X.list)
- [Microsoft.list](./Microsoft.list)
- [OneDrive.list](./OneDrive.list)
- [Notion.list](./Notion.list)
- [PayPal.list](./PayPal.list)

These are domain-only rules converted from the curated Quantumult X inventory. Clash/Stash YAML files use a classical `payload` format; list files use typed domain rules with the matching policy name. They do not include IP ranges or guarantee complete endpoint coverage. Shared infrastructure (especially Google and Meta domains) can overlap across products. Confirm policy/group names in your client before use.
