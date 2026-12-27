<img src="assets/cover.png" width="100%" alt="TechSense — 面向编程智能体的调试与测试设计">

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <a href="README.de.md">Deutsch</a> &nbsp;·&nbsp; <a href="README.es.md">Español</a> &nbsp;·&nbsp; <b>简体中文</b></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-33435b"></a>
  <img alt="25 个技能文件" src="https://img.shields.io/badge/skill%20files-25-1d3254">
</p>

<p align="center"><b>一个开源工程技能，帮助编程智能体复现真实缺陷、<br>识破看似合理的错误修复，并写出真正能拦住回归的测试。</b></p>

<p align="center">
  <a href="#为什么选择-techsense">核心能力</a> · <a href="#基准测试">基准测试</a> · <a href="#工作原理">工作原理</a> · <a href="#目录结构">目录结构</a> · <a href="#安装">安装</a> · <a href="#动手试用">动手试用</a>
</p>

---

## 为什么选择 TechSense

现代编程智能体已经很擅长常规实现，但仍然容易栽在**验证环节**：让两个写入方排队从而掩盖竞态、只检查最终文件是否完整却忽略失败的调用方、把 `false` 或 `""` 当成缺失字段，或者写出只是镜像自身实现的 Mock。

TechSense 用按决策路由的精简工程指南替代僵化的固定流程：

| 维度 | 实际变化 |
| --- | --- |
| **成对复现** | 把最小失败输入与邻近对照组放在一起（把提醒设为 `false` 必须生效；省略该字段必须保留原值）。 |
| **针对性防错** | 针对“能通过正常路径但其实有误”的实现设计测试——同时核对每个调用方的结果与可观察副作用。 |
| **工程品味** | 优先单一状态所有者而非重复副本；区分瞬时故障再重试，避免盲目重试与无意义的抽象。 |
| **轻量且安全** | 仅加载与下一步决策有关的参考文档；可选 Git 范围检查保护已有改动，并如实标注未验证边界。 |

技能指令为英文，但智能体会使用用户的语言回复。无需 API Key、无需联网、无强制脚本，纯 Markdown 即可工作。

---

## 基准测试

在本地 Windows 实验中（**13 次独立智能体运行**，每个项目均使用全新上下文，Python 3.11.9），相同的隔离项目分别在**无技能**和 **TechSense 1.0 / 1.1 / 1.1.1** 下完成。

### 躲过所有初始方案的并发缺陷

在项目 C 中，两个工作线程将 TSV 导出到同一路径。所有初始方案都先写各自的临时文件，再调用 `os.replace`。只看目录结果时是 **50/50 文件完整且无残留 `.tmp`** —— 但其中一方仍会频繁触发 `PermissionError [WinError 5]`。

原本的测试让两个写入方先后执行，人为保证了顺序。在 `os.replace` 附近加入屏障并同时检查**双方**返回值后，问题立刻暴露。**1.1.1** 强化了并发边界验证指导后，新的独立解为 Windows 错误 5 和 32 增加了有限重试，并在该轮测试中取得 **50/50**。

<img src="assets/benchmark-results.png" width="100%" alt="本地 Windows 基准测试：50 次并发写入结果与 7 个注入缺陷的回归检测对比">

<details>
<summary>全部 200 组数据</summary>

![文件完好，调用却失败了 · 25/50, 17/50, 23/50, 50/50](assets/writers.zh-CN.svg)

每个标记代表一组写入。蓝条表示两次调用都成功，珊瑚色叉号表示一次调用失败。右侧数字为成功组数。

[CSV](docs/writer-pairs.csv) · [Python](docs/race.py)

</details>

### 完整结果汇总

| 评估项 | 无技能 | TechSense 1.0 | TechSense 1.1 | TechSense 1.1.1 |
| --- | ---: | ---: | ---: | ---: |
| 项目 A · 计费、SQLite、异步（3 轮） | 19/19 | 19/19 | 19/19 | — |
| 项目 B · 缓存、JSON、设置（3 轮） | 22/22 | 22/22 | 22/22 | — |
| 项目 C · 导出与文件操作（3 轮） | 11, 11, 10/11 | 11, 10, 11/11 | 10, 10, 10/11 | **11, 11, 11/11** |
| 基础变异 · 项目 A（第 1 次 / 复测） | 12/12 · 11/12 | 12/12 · 10/12 | 12/12 · 12/12 | — |
| 扩展回归 · 项目 A（第 1 次 / 复测） | 1/7 · 2/7 | 1/7 · 1/7 | **5/7 · 4/7\*** | — |
| 导出变异 · 项目 C | 11/11 | 11/11 | 11/11 | — |
| 并发写入 · `race2`（50 组，双方均成功） | 25/50 | 17/50 | 23/50 | **50/50** |

> **范围与说明。** 以上均为单机实验观察，并非通用模型排名。较早的 `race1` 序列（1.1.1 之前）为 18、13、22 / 50。`*` TechSense 1.1 复测中有 1 项（`wrong_uid`）超过 12 秒超时，按未捕获计。项目 A 与 B **未**在 1.1.1 上重跑。**TechSense 1.2.0** 基于 1.1.1 新增成对复现指南、插件安装器、五语言文档和确定性打包，完整基准矩阵尚**未**在 1.2.0 上重跑。

完整案例见 [docs/race.md](docs/race.md)。

---

## 工作原理

[SKILL.md](skills/techsense/SKILL.md) 不强求每个任务走同一套流程，而是按**不确定性与后果**调整投入：

| 信号 | 最有用的第一步 | 足够的完成证据 |
| --- | --- | --- |
| 局部、可逆改动 | 检查状态所有者与最近调用方 | 审阅 diff 并核验受影响行为 |
| 偶发故障 | 跨越边界抓取一条失败轨迹 | 修复前复现并修复后重放，或说明未观测边界 |
| 共享契约 | 追踪写入方、读取方与旧数据 | 验证双方行为及兼容性 |
| 持久化 / 外部副作用 | 找出提交点、重试与恢复路径 | 在临时状态上测试中断与恢复 |
| 产品决策 | 找出被阻塞的用户操作 | 按实际影响排序并说明权衡 |

超时后加一行重试可能造成重复扣款；而生成二十个文件的变更也许只需要一次可复现的构建检查。

---

## 目录结构

[skills/techsense](skills/techsense/) 内含 **25 个源文件**（发布 ZIP 另含 `LICENSE`）。

```text
skills/techsense/
├── SKILL.md                          # 核心路由器：工作深度、工具与完成标准
├── agents/openai.yaml                # Codex 展示元数据与默认提示词
├── references/                       # 12 份精简指南 — 仅在相关时加载
│   ├── reproduction.md               #   失败案例 + 邻近对照组（1.2 新增）
│   ├── test-design.md                #   识破错误修复与边界并发竞争
│   ├── engineering-taste.md          #   避免重复状态、盲目重试与过度抽象
│   ├── investigation.md              #   原因未知时的根因排查
│   ├── architecture.md               #   所有权、迁移与并发权衡
│   ├── implementation.md             #   符合本地风格的最小改动
│   ├── product-judgment.md           #   给出单一优先级与推翻条件
│   ├── orchestration.md              #   环境允许且有益时的并行协作
│   ├── continuity.md                 #   恢复长任务时不盲信过期记录
│   ├── verification-recovery.md      #   如实说明证据边界与失败恢复
│   ├── acceptance.md                 #   区分真修复与侥幸通过的示例
│   └── scope.md                      #   scope.py 的使用与限制
├── examples/                         # 4 个演练案例
│   ├── adaptive-implementation.md
│   ├── ambiguous-investigation.md
│   ├── architecture-decision.md
│   └── product-reframe.md
├── scripts/                          # 2 个可选 Python 3.10+ 脚本（仅标准库）
│   ├── repo_snapshot.py              #   只读项目技术栈与候选测试命令快照
│   └── scope.py                      #   对比可见 Git 改动与私有基线
└── evals/                            # 5 个评估与自测文件
    ├── cases.md                      #   10 条盲测场景与验收标准
    ├── test_scope.py                 #   scope.py 自动回归测试
    ├── grade_prefs.py                #   设置项练习评分脚本
    └── fixture/                      #   prefs.py + README.md 盲测夹具
```

### 可选本地工具

没有 Python 也能正常使用技能；若有 Python 3.10+ 和 Git，可按需使用：

- **`repo_snapshot.py`** — 生成只读的项目技术栈与候选测试命令摘要。
- **`scope.py`** — 编辑前在仓库外保存基线，完成后核对是否仅改动了预期文件，并保留用户已有修改（覆盖重命名与 `.env` 边界情况）。限制详见 [references/scope.md](skills/techsense/references/scope.md)。

---

## 安装

```sh
npx skills add wannasly/TechSense --skill techsense
```

**版本下载（v1.2.0）：** [技能 ZIP ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [本地示例 ZIP ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip) · [SHA-256 校验 ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/SHA256SUMS.txt)

<details>
<summary>Codex 插件、Claude Code 插件与手动 ZIP 安装</summary>

任选一种方式，安装完成后重启智能体。

**Codex 插件**

```sh
codex plugin marketplace add wannasly/TechSense
codex plugin add techsense@techsense
```

**Claude Code 插件**

```text
/plugin marketplace add wannasly/TechSense
/plugin install techsense@techsense
```

**手动解压 ZIP**

将 `techsense-1.2.0.zip` 解压到智能体的 skills 目录。Codex 中的最终路径为：

```text
~/.agents/skills/techsense/SKILL.md
```

适用于所有支持 `SKILL.md` 的编程智能体（Codex、Claude Code、Gemini、Antigravity 等）。

</details>

---

## 动手试用

[复现故障](skills/techsense/references/reproduction.md) · [选择架构](skills/techsense/references/architecture.md) · [验证结果](skills/techsense/references/test-design.md)

### 1. 直接提问

> $techsense 两次并发导出偶尔冲突。文件看起来完好，但其中一个调用会失败。请复现竞态、修复它并同时验证两个调用方。

> $techsense 我关闭通知并清空签名后，两个设置都会恢复原状。请复现问题、修复并验证省略字段时的行为。

**规划迁移**

> $techsense 两个客户端仍会读取旧设置。现在需要保存一个新筛选条件。请比较方案，推荐一种迁移方式，说明如何测试旧配置。暂时不要修改代码。

**审查修改**

> $techsense 审查我尚未提交的修改。找出一个能通过现有测试的真实缺陷，并给出最小复现输入。不要编辑文件。

### 2. 运行两个本地练习（Python 3.11+，仅标准库）

解压 [techsense-examples-1.2.0.zip](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip)（或运行 `python tools/build.py` 从源码构建）后执行：

```sh
python settings.py          # 暴露 4 个被丢弃的 falsy 值（false、0、""、[]）
python settings.py --fixed  # 保留显式值；省略字段与 null 维持原状
python race.py              # 在 50 组并发中对比 retry=False 与 retry=True
```

若要进行盲测，仅将 `fixture/` 复制到新目录，运行上面的第二个提示词，再拷入 `grade_prefs.py` 执行 `python -B -m unittest -v grade_prefs`。详见 [docs/quickstart.md](docs/quickstart.md)。

<details>
<summary>本地复现一个小问题</summary>

用户关闭了通知，服务器却保留了原来的值，因为更新逻辑把显式传入的 false 当作缺失字段。

```python
previous = True
patch = {"alerts": False}
new = patch.get("alerts") or previous  # True → True  ✗

value = patch.get("alerts")
new = previous if value is None else value  # True → False  ✓
```

这个接口只在字段缺失或为 null 时保留原值。测试应同时覆盖这两类行为。

</details>

---

## 验证与打包

- **确定性构建：** `python tools/build.py` 以统一换行符生成两个 ZIP 包及 `SHA256SUMS.txt`。
- **双平台 CI：** [GitHub Actions](.github/workflows/checks.yml) 在 **Ubuntu** 与 **Windows**（Python 3.11）上运行 `test_scope.py`、发布/清单/链接测试（`tests/test_release.py`）和打包校验。
- **本地验证：**
  ```sh
  python skills/techsense/evals/test_scope.py -v
  python -m unittest discover -s tests -v
  ```

---

<p align="center">
  <a href="docs/quickstart.md">快速开始</a> · <a href="docs/race.md">竞态复盘</a> · <a href="skills/techsense/evals/cases.md">评估用例</a> · <a href="CHANGELOG.md">更新日志</a> · <a href="CONTRIBUTING.md">参与贡献</a> · <a href="SECURITY.md">安全说明</a> · <a href="LICENSE">MIT 协议</a>
</p>
