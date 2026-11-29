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
