# 高招 · 2.0

[![Python 3.9–3.14 CI](https://github.com/SofinaWu/gaozhao/actions/workflows/validate-handbook.yml/badge.svg?branch=main)](https://github.com/SofinaWu/gaozhao/actions/workflows/validate-handbook.yml?query=branch%3Amain)

## 全部文件导航

**[打开 GitHub 文件链接清单](GitHub文件链接清单.md)**

> 第一次用？先看 [5分钟上手.md](5分钟上手.md)。

给招聘同事和 HRBP 用的高端招聘方法论，分两种形态：

- **[高招2.0-完整版.md](高招2.0-完整版.md)**：给人通读的单文件版（1.0 版 [高招1.0-完整版.md](高招1.0-完整版.md) 留作历史对照）。
- **[skills/](skills/)**：给 AI 助手用的 skill 版，内容与完整版一致。

## 核心内容

- **两条线**：岗位线（把合适的人招进来）和行业交流线（围绕关键业务伙伴的问题连接外部实践者，为判断提供信息与启发；只交流、不招聘也是完整结果）。
- **硬规则**：比如没有已确认的硬门槛不以岗位名义触达、核实「为什么动」是强制环节、不当业务和薪酬的调解人。
- **八个步骤**：需求澄清 → 寻源 → 触达 → 动机核实 → 评估分层 → 递给用人方 → Offer 与内部结构 → 复盘与沉淀。每一步分四层：目标与完成标准 / 判断点 / 模板 / 案例。判断点是核心。
- **长期人才关系（2.0 新增）**：相识于微时、每月 Star Candidate 深聊与复盘、年度关键链接人；一段关系可以在高招、校招、行业交流之间反复产生价值。

## 本次更新（2026-12-10）

- **招聘与 HRBP 协作**：从业务线索到人才标准、内部匹配和外部交流，沿用既有八步。
- **AI 人才标准与案例**：关注作品、审美、判断力和实践，补充三个匿名案例。
- **入职后的招聘闭环**：结合用人方与新同事反馈，更新人才标准；持续经营未来人才关系。
- **[16 页 HR 分享演示](https://sofinawu.github.io/gaozhao/)**：为什么做 skill、具体案例，以及如何整理自己的经验；含独立构造的模拟看板。

## skill 怎么用

`skills/` 下有四个 skill：

| skill | 作用 |
|---|---|
| `gaozhao` | 入口：先定位卡在哪一步，再进对应步骤 |
| `vuca-intake` | 需求说不清时的需求澄清 |
| `star-engage` | 怎么让好的人愿意和你聊 |
| `talent-read` | 按属性读人、分层、与用人方校准 |

把这四个目录一起复制到 AI 助手支持的 skills 目录，对它说「我在高招上卡住了」即可。项目里的 `.claude/skills/` 是 Claude Code 的示例，其他工具按其安装说明选择位置。四个目录要放在同一层，`gaozhao` 会按需调用另外三个。

## 修改方法论后，生成完整版

### 所需环境

- **Python**：已验证 CPython 3.9–3.14，新安装建议使用 3.11–3.14。Python 2 不支持，其他版本尚未验证。
- **依赖**：仅使用 Python 标准库，无需 `pip install`、虚拟环境、AI 账号或 API Key；生成过程不联网。
- **文件**：下载或克隆完整仓库，保留 `scripts/` 和 `skills/` 的目录结构；源文件使用 UTF-8 编码，仓库目录需要有写入权限。
- **验证范围**：在 macOS（Apple Silicon）上实测 Python 3.9.6、3.10.20、3.11.15、3.12.13、3.13.13、3.14.4，生成结果逐字节一致；中文与空格路径、从仓库外启动均已通过。Linux 的持续验证见下文，Windows 尚未实机验证。

### 运行命令

修改 `skills/` 下的源文件后，在仓库根目录运行（macOS / Linux）：

```bash
python3 scripts/build-gaozhao-handbook.py
```

Windows 安装 Python 3 后，可使用 Python 启动器：

```powershell
py -3 scripts/build-gaozhao-handbook.py
```

可先用 `python3 --version`（Windows：`py -3 --version`）确认版本。从其他目录启动时，将脚本路径换成完整路径；路径含空格时加引号。

脚本从 `skills/gaozhao/SKILL.md` 的标题读取版本号，合并主 Skill 与三个配套环节包，生成根目录的 `高招<版本>-完整版.md`（当前为 `高招2.0-完整版.md`）。同版本文件会更新，历史版本保留；请勿直接修改生成文件。

提交共创修改时，请一起提交修改后的 Skill 源文件与重新生成的完整版。脚本不需要 Obsidian 或个人目录配置。

### 自动验证

[Validate handbook](https://github.com/SofinaWu/gaozhao/actions/workflows/validate-handbook.yml) 在 Ubuntu 22.04 上分别使用 Python 3.9、3.10、3.11、3.12、3.13、3.14 运行生成脚本，并检查生成结果是否与已提交的完整版一致。固定系统版本是为了兼容 Python 3.9，避免 `ubuntu-latest` 升级后旧解释器无法安装。

向 `main` 推送或提交 PR 时，只要改动涉及 `skills/`、生成脚本、完整版或该工作流，就会自动检查；也可在 Actions 页面点击 **Run workflow** 手动运行。脚本报错、漏更新完整版或新版本文件未提交都会导致检查失败。检查只报告结果，不会自动修改或提交文件。

## 说明

- 内容已去公司化：不含具体公司、项目和人名，换一家公司也能用。
- AI 只给清单、假设和动作建议；不确定的主观判断由人来做，不自动对外联系任何人。
- 版本变化见 [skills/gaozhao/CHANGELOG.md](skills/gaozhao/CHANGELOG.md)。
