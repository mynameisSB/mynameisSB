# Surge

Surge 专用规则目录。规则集与模块分开维护。

## 规则分类
AI、Google、Apple、Social、Messaging、Streaming、Music、Productivity、Developer、Gaming、Payment、China、Advertising。

## 发布要求
按 Surge 支持的规则集格式编写；模块（.sgmodule）只用于确实需要复写、脚本或其他模块能力的场景，不把普通分流规则伪装成模块。

## AI service rules (initial conversion)

- [ChatGPT.list](./ChatGPT.list)
- [Claude.list](./Claude.list)
- [Gemini.list](./Gemini.list)
- [Muse.list](./Muse.list)

The files above contain domain-only rules converted from the curated inventory in the Quantumult X directory. They do not include IP ranges, user-agent rules, or all service endpoints. Policy names such as `ChatGPT`, `Claude`, `Gemini`, and `Muse` must correspond to policies/groups configured in your client.
