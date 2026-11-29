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
