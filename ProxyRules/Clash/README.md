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
