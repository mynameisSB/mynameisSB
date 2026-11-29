# Clash / Mihomo

Clash 与 Mihomo 专用规则目录。仅存放适用于相应内核的 YAML 规则集，不直接复用 Quantumult X 或 Shadowrocket 语法。

## 规则分类
AI、Google、Apple、Social、Messaging、Streaming、Music、Productivity、Developer、Gaming、Payment、China、Advertising。

## 发布要求
标明 rule-provider 类型（如 domain、ipcidr、classical）、行为与更新间隔；验证 YAML 结构及目标内核兼容性。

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
