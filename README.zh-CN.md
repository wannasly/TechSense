<img src="assets/cover.png" width="100%" alt="TechSense">

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <a href="README.de.md">Deutsch</a> &nbsp;·&nbsp; <a href="README.es.md">Español</a> &nbsp;·&nbsp; <b>简体中文</b></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-33435b"></a>
</p>

**TechSense 是面向编程智能体的工程技能。** 它帮助智能体定位问题、选择修复方案，并设计能识别错误修复的测试。

两个导出任务写入同一个文件。文件可以正常打开，但其中一次调用失败了。TechSense 会引导智能体分别检查两个调用的结果，并重现触发故障的条件。

[安装](#setup) · [适用场景](#use) · [示例](#examples) · [基准测试](#benchmark) · [架构](#architecture) · [参与贡献](#participate)

<a name="setup"></a>

## 安装

```sh
npx skills add wannasly/TechSense --skill techsense
```

[下载技能 ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [本地示例 ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip)

Codex 和 Claude Code 支持以下插件安装方式。其他支持 `SKILL.md` 的智能体可使用 CLI 或手动安装 ZIP。

<details>
<summary>插件安装与手动安装</summary>

选择一种方式，安装后重启智能体。

**Codex**

```sh
codex plugin marketplace add wannasly/TechSense
codex plugin add techsense@techsense
```

**Claude Code**

```text
/plugin marketplace add wannasly/TechSense
/plugin install techsense@techsense
```

**ZIP**

将技能压缩包解压到技能目录。对于 Codex，最终文件路径应为 `~/.agents/skills/techsense/SKILL.md`.

使用说明本身没有依赖。可选工具需要 Python 3.10+ 和 Git。

</details>

<details>
<summary>1.2 新功能</summary>

新版指南将失败输入与对照用例配对。此版本还提供插件、五种语言的安装说明和单独的练习压缩包。

[TechSense 1.2.0](https://github.com/wannasly/TechSense/releases/tag/v1.2.0)

</details>

<a name="use"></a>

## 它如何改变智能体的工作方式

局部修改通常只要检查调用方并运行有针对性的测试。超时后重试则要格外小心，因为第一次请求可能已经写入了数据。

| 任务 | 智能体检查什么 | 结果 |
| --- | --- | --- |
| 故障排查 | 正常请求与失败请求最早出现差异的位置 | 最小复现和应当正常工作的对照用例 |
| 架构决策 | 谁读写数据、需要兼容哪些旧版本 | 明确的建议、取舍和重新评估的条件 |
| 实现功能 | 已有修改、公共接口和失败路径 | 针对性补丁和回归测试 |
| 确定优先级 | 哪项操作受阻、频率和影响 | 有依据的第一步 |
| 恢复工作 | 暂停后哪些判断仍然成立 | 保留现有修改的最新计划 |

<a name="examples"></a>

## 在项目中试用

以下示例适用于通过 skills CLI 安装后的 Codex。在其他环境中选择 TechSense 并发送相同的请求。

**排查并发故障**

> $techsense 两个导出任务同时运行时，文件看起来完好，但有时其中一个调用会失败。请复现并修复这个问题，然后分别验证两个调用的结果。

**规划迁移**

> $techsense 两个客户端仍会读取旧设置。现在需要保存一个新筛选条件。请比较方案，推荐一种迁移方式，说明如何测试旧配置。暂时不要修改代码。

**审查修改**

> $techsense 审查我尚未提交的修改。找出一个能通过现有测试的真实缺陷，并给出最小复现输入。不要编辑文件。

### 本地复现一个小问题

用户关闭了通知，服务器却保留了原来的值，因为更新逻辑把显式传入的 false 当作缺失字段。

```python
previous = True
patch = {"alerts": False}
new = patch.get("alerts") or previous  # True → True  ✗

value = patch.get("alerts")
new = previous if value is None else value  # True → False  ✓
```

这个接口只在字段缺失或为 null 时保留原值。测试应同时覆盖这两类行为。

解压示例包，进入 `examples` 目录，用 Python 3.11+ 运行以下命令。第一次会出现四处不匹配。第二次会保留所有四个显式传入的值。

```sh
python settings.py
python settings.py --fixed
```

[独立练习](docs/quickstart.md) · [查看修复](examples/settings.py)

<a name="benchmark"></a>

## 文件完好，调用却失败了

在一次 Windows 本地实验中，两个线程同时替换同一文件。**所有最终文件都完好无损。** 只检查文件会漏掉每一次调用失败。

![文件完好，调用却失败了 · 25/50, 21/50, 17/50, 23/50, 50/50](assets/writers.zh-CN.svg)

每个标记代表一组写入。蓝条表示两次调用都成功，珊瑚色叉号表示一次调用失败。右侧数字为成功组数。

使用 1.1.1 生成的方案对两种 Windows 错误进行了有限次数的重试。持续锁定仍可能导致失败。结果来自同一台电脑上的五个程序。**本轮实验没有测试 1.2 版本。**

[实验说明](docs/race.md) · [全部 250 组数据](docs/writer-pairs.csv) · [复现代码](docs/race.py)

<details>
<summary>17 次智能体运行的评分方式</summary>

四种配置分别处理三个 Python 项目。第一个项目在新会话中重复了一轮。最后单独用 1.1.1 复测了导出任务。

| Codex · Python 3.11 | 预订服务 | 设置、缓存与 JSON | TSV 导出 |
| --- | ---: | ---: | ---: |
| 未启用技能 | 19/19 | 22/22 | 10/11 |
| Fable 2 | 19/19 | 22/22 | 10/11 |
| TechSense 1.0 | 19/19 | 22/22 | 10/11 |
| TechSense 1.1 | 19/19 | 22/22 | 10/11 |
| TechSense 1.1.1 | — | — | 11/11 |

四种初始配置通过的功能检查数量相同。每项检查都必须在同一份代码上连续通过三次。改进并发测试指导后，1.1.1 只复测了导出。样本量不足以给模型排名。

</details>

<a name="architecture"></a>

## 技能架构

智能体从入口文件开始，根据当前决策按需读取指南。技能指令使用英语，智能体用你的语言回答。

- [`SKILL.md`](skills/techsense/SKILL.md) — 入口
- [`references/`](skills/techsense/references/) — 决策指南 (12)
- [`examples/`](skills/techsense/examples/) — 案例 (4)
- [`scripts/`](skills/techsense/scripts/) — Git 工具 (2)
- [`evals/`](skills/techsense/evals/) — 评估

[复现故障](skills/techsense/references/reproduction.md) · [选择架构](skills/techsense/references/architecture.md) · [验证结果](skills/techsense/references/test-design.md)

两个可选的 Python 工具分别用于识别项目技术栈和可用检查，以及将 Git 可见的变化与本地基线比较。后者不能判断修改者，也不检查被忽略的文件。

[项目概览](skills/techsense/scripts/repo_snapshot.py) · [检查范围](skills/techsense/references/scope.md) · [安全](SECURITY.md)

<a name="participate"></a>

## 参与贡献

测试通过了，但用户仍然遇到故障？欢迎分享去除隐私数据的最小复现，并指出测试遗漏了什么。

[提交案例](https://github.com/wannasly/TechSense/issues/new?template=case.md) · [贡献指南](CONTRIBUTING.md) · [更新日志](CHANGELOG.md) · [MIT](LICENSE)
