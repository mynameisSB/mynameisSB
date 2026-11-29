# Quantumult X

Quantumult X 专用规则目录。规则使用 Quantumult X 支持的原生格式，和其他客户端文件分开维护。

## 规则分类
AI、Google、Apple、Social、Messaging、Streaming、Music、Productivity、Developer、Gaming、Payment、China、Advertising。

## 现有规则
- [Muse.list](../../QuantumultX/Muse.list)
- [Gemini.list](../../QuantumultX/Gemini.list)

这两份是仓库原有文件，暂时保留原路径，后续整理时再决定是否迁入本目录，避免旧订阅链接失效。

## 规则格式
使用 Quantumult X 原生规则语法；规则策略名由使用者在订阅配置中指定或按文件说明配置。发布前检查规则类型、字段数量和策略名称。

## First published rules

- [ChatGPT.list](./ChatGPT.list) — OpenAI web, API, static assets and user-content domains.
- [Claude.list](./Claude.list) — Claude and Anthropic parent domains.
- Existing legacy files at repository root: [Muse](../../QuantumultX/Muse.list), [Gemini](../../QuantumultX/Gemini.list).

These are initial curated lists, not exhaustive endpoint inventories. Review traffic logs before adding additional domains; shared parent domains can affect other services.

## Core service rules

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

These are compact, independently curated domain-suffix lists, not copies of upstream full rule files. They intentionally omit large IP/CIDR inventories and many low-confidence auxiliary domains. Check actual traffic and client logs before relying on them for strict application separation.

## More service rules

- [WhatsApp.list](./WhatsApp.list)
- [Threads.list](./Threads.list)
- [X.list](./X.list)
- [Microsoft.list](./Microsoft.list)
- [OneDrive.list](./OneDrive.list)
- [Notion.list](./Notion.list)
- [PayPal.list](./PayPal.list)

The rules above are compact domain selections. Meta and Microsoft products share some infrastructure, so app-level separation is not guaranteed by domain suffix rules alone.
