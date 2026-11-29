# Loon

Loon 专用规则目录。仅存放 Loon 支持的规则集和插件格式。

## 规则分类
AI、Google、Apple、Social、Messaging、Streaming、Music、Productivity、Developer、Gaming、Payment、China、Advertising。

## 发布要求
普通分流规则与插件（.plugin）分开；验证策略名、规则类型和 Loon 语法。

## AI service rules (initial conversion)

- [ChatGPT.list](./ChatGPT.list)
- [Claude.list](./Claude.list)
- [Gemini.list](./Gemini.list)
- [Muse.list](./Muse.list)

The files above contain domain-only rules converted from the curated inventory in the Quantumult X directory. They do not include IP ranges, user-agent rules, or all service endpoints. Policy names such as `ChatGPT`, `Claude`, `Gemini`, and `Muse` must correspond to policies/groups configured in your client.
