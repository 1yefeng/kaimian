# 开面（Kaimian AI）— 全周期 AI 求职平台与桌面客户端（Windows / macOS）

> **让好工作离你更近**｜由上海开面科技有限公司研发维护，面向校招应届生、社招跳槽者与外企出海求职者，提供「求职准备 → 简历写投 → 面试辅导 → 入职陪伴」全流程 AI 求职软件服务与开源求职实战手册。

[![官方网站](https://img.shields.io/badge/官方网站-www.kaimian.top-006EFF?style=flat-square)](https://www.kaimian.top)
[![开面学堂](https://img.shields.io/badge/开面学堂-图文与视频教程-0958D9?style=flat-square)](https://www.kaimian.top/school)
[![PyPI工具包](https://img.shields.io/badge/PyPI-pip_install_kaimian-3776AB?style=flat-square)](https://pypi.org/project/kaimian/)
[![码云镜像](https://img.shields.io/badge/Gitee_码云-one--leaf--wind%2Fkaimian-C71D23?style=flat-square)](https://gitee.com/one-leaf-wind/kaimian)
[![GitCode镜像](https://img.shields.io/badge/CSDN_GitCode-YuDuzhineng%2Fkaimian-FC5531?style=flat-square)](https://gitcode.com/YuDuzhineng/kaimian)
[![Windows 客户端](https://img.shields.io/badge/Windows_客户端-v1.0.32_正式版-0078D6?style=flat-square)](https://github.com/1yefeng/kaimian/releases/latest)
[![macOS 客户端](https://img.shields.io/badge/macOS_客户端-v1.0.30_通用版-1D1D1F?style=flat-square)](https://github.com/1yefeng/kaimian/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

## 一、开面是什么（产品定位与客户端下载）

**开面（[www.kaimian.top](https://www.kaimian.top)）** 是一款覆盖求职全周期的 AI 求职服务平台，支持 **网页端、微信小程序、Windows 桌面客户端与 macOS 桌面客户端**。

很多求职者找工作受挫，不是因为能力不行，而是卡在了一个个具体环节上：迷茫不知道投什么方向、空白简历憋不出第一段话、简历多两行死活压不进一页、海投几百份已读不回、收到面试邀约怕遇到刷指标的假招聘、线上面试被连环追问大脑空白、手握多份 Offer 算不清真实时薪与合同暗坑。

本仓库同时提供两部分内容：
1. **开面官方桌面客户端正式版分发与全功能实操索引**（在右侧 [Releases](https://github.com/1yefeng/kaimian/releases) 或开面官网均可直接下载安装包）；
2. **四大阶段 12 项求职难题开源实战手册**（含跨行能力迁移盘点表、各岗位简历改前改后原句、面试官四连追问拆解、多 Offer 真实时薪折算表、签字前必问 HR 清单与谈薪/延期/婉拒现成话术，可直接免费复制使用）。

| 终端与入口 | 适用场景与核心能力 | 官方直达地址 |
| :--- | :--- | :--- |
| **在线网页端** | 免安装即开即用，覆盖全部 12 项核心求职功能与云端简历多版本同步 | [https://www.kaimian.top](https://www.kaimian.top) |
| **Windows 桌面客户端** | 支持**多招聘平台前台可视化并行自动投递简历**、**线上面试直连扬声器与共享屏幕隐身辅助**、窗口置顶 | [GitHub Releases 下载](https://github.com/1yefeng/kaimian/releases/latest) ｜ [官网直链 (.exe)](https://www.kaimian.top/Client/Windows/%E5%BC%80%E9%9D%A2_1.0.32_x64-setup.exe) |
| **macOS 桌面客户端** | Intel 与 Apple Silicon 通用安装包，支持多平台并行自动投递简历与深色专注辅助（首次安装拖入「应用程序」打开） | [GitHub Releases 下载](https://github.com/1yefeng/kaimian/releases/latest) ｜ [官网直链 (.dmg)](https://www.kaimian.top/Client/macOS/kaimian-1.0.30-production-universal.dmg) |
| **开面学堂** | 全部 12 项功能的分步图文与实操演示教程、求职避坑干货专栏 | [https://www.kaimian.top/school](https://www.kaimian.top/school) |
| **在线静态阅读版** | 本仓库图文指南网页版（方便浏览器直接检索阅读） | [https://1yefeng.github.io/kaimian/](https://1yefeng.github.io/kaimian/) |
| **国内高速镜像站** | 码云 Gitee 与 CSDN GitCode 同步仓库（国内直连秒开） | [码云 Gitee 仓库](https://gitee.com/one-leaf-wind/kaimian) ｜ [GitCode 仓库](https://gitcode.com/YuDuzhineng/kaimian) |
| **Python 命令行工具包** | `pip install kaimian`，支持终端核算多 Offer 真实时薪、简历硬伤扫描与追问链自测 | [PyPI 官方包主页](https://pypi.org/project/kaimian/) ｜ [源码目录](./python/) |

## 二、求职 12 大真实卡点：手工硬扛 vs 开面解法总览

你可以先用本仓库里的开源清单和模板完成自检；遇到时间紧、岗位多或需要针对个人简历与目标 JD 深度定制时，直接配合开面对应功能当场解决：

| 求职阶段 | 你遇到的真实求职卡点 | 本仓库开源手工方案 | 开面对应功能（[www.kaimian.top](https://www.kaimian.top)） |
| :--- | :--- | :--- | :--- |
| **求职准备** | 应届迷茫、想转行、裸辞或 30+ 瓶颈，怕选错赛道白费力气 | 跨行可迁移能力盘点表 + 市场门槛核对清单 | **AI职业规划**：梳理自身筹码与真实市场行情，推演稳妥/中等/挑战 3 条 10–15 年路径与 7 天至 1 年打卡行动表 |
| **简历写投** | 零基础没经验，对着空白文档半天憋不出字 | 招聘官视角经历挖掘自问清单 | **AI语音生成简历**：像聊天一样语音问答引导回忆校园/实习/工作细节，自动整理成完整在线简历 |
| **简历写投** | Word 格式总乱、多出几行压不进一页、桌面存满“最终版3” | 一页简历排版五项规范 | **简历编辑**：海量专业简历模板全部免费、标签与模块左右并排拖拽、**一键「一页模式」压页**、云端多版本随时回退 |
| **简历写投** | 投简历石沉大海、已读不回，不知道初筛哪句话被刷 | 投递前 10 项必查硬伤自检表 | **AI简历诊断**：左侧纸面红章总分与逐句问题批注 + 右侧六维评分、人岗匹配四维拆解与五阶段优先修改处方 |
| **简历写投** | 工作和项目写得像流水账，不会提炼量化成果与岗位关键词 | 研发/产品/运营/外企改前 vs 改后范例 | **AI简历优化**：支持全文、选中单模块、**鼠标划选单句**三级改写，红删/橙替/绿增三色修订对照一键采纳 |
| **简历写投** | 投外企、合资或海外岗，普通机翻生硬外行 | 外企英文简历高频强动词对照表 | **AI简历翻译**：支持 **43 种语言**本土化转换，配专业名词编号对照卡核验与划句重译，独立保存外语版不覆盖中文原稿 |
| **简历写投** | 海投期每天在多个招聘网重复筛岗点投递手酸，老点进外包岗 | 多平台投递进度追踪表 | **AI自动投递简历**：桌面客户端在 BOSS直聘、智联招聘、猎聘、前程无忧等主流平台并行筛岗自动投递，**默认排除外包/驻场词**，自动留存下架岗位快照与 5 类 HR 反馈 |
| **面试辅导** | 同时约多场面试，会议号和地址散落在微信邮件怕记混撞期 | 多场面试排期核对清单 | **AI面试日程**：粘贴面试邀约文本一键自动识别建日程，周/月视图排期 + 微信扫码提醒，一键拉起模拟或辅助面试 |
| **面试辅导** | 收到陌生公司邀约，怕请假大老远跑去遇到皮包欠薪或假招聘刷指标陪跑 | 赴约前企业风险五步排查法 | **AI面试情报**：面试前一键生成**公司公开风险排雷**（行政处罚/劳动仲裁/欠薪舆情）、**假招聘陪跑诊断**、人岗胜算评估与高频预测题卡 |
| **面试辅导** | 平时背得熟，一被面试官顺着项目连环深挖就紧张卡壳、一面二面总挂 | 四大岗位四连追问链与 30 秒答题框架 | **AI模拟面试**：随机多家公司邀约或指定公司 JD 双模式，真人感数字人面试官中英双语动态追问，输出四档录用评级、六维报告与逐题参考回答 |
| **面试辅导** | 今晚或明天就要线上视频/电话/外语面试，极怕突然被问懵冷场 | 突发追问过渡救场句式 | **AI辅助面试**：0.3 秒极速识别真问题（自动过滤寒暄）、结合简历实时给口语化要点；Windows 桌面端支持直选扬声器、窗口置顶与**共享屏幕隐身模式** |
| **入职陪伴** | 拿到 1 个或多个 Offer 纠结怎么选，怕踩试用期合同坑，不会谈薪或拒 Offer | 多 Offer 真实时薪加权打分表 + 三大话术 | **AI评估Offer**：支持 **1–5 份 Offer** 批量上传横向排名、**悬停查企业公开风险**、五维优劣对比，附签前必问 HR 清单、背调准备与谈薪/延期/拒 Offer 一键复制话术 |

## 三、四大阶段开源实战专章（点击进入完整图文指南）

1. **[01 · 求职准备与职业规划：迷茫转行能力迁移与一年行动路线指南](01-求职准备与职业规划/迷茫转行能力迁移与一年行动路线指南.md)**
   - 含跨行可迁移能力三张盘点表、稳妥/中等/挑战三档路径选择法，以及 7 天至 1 年行动拆解模板与实拍图解。
2. **[02 · 简历写改译投全攻略：零基础写简历、一页排版、诊断润色、43 语种翻译与多平台自动投递](02-简历写改译投全攻略/零基础写简历_一页排版_诊断润色_43语种翻译与多平台自动投递.md)**
   - 含初筛 10 项自检清单、4 类岗位改前改后真实句子对比、一页压页技巧、43 语种外企术语核验法与多平台自动筛岗避外包实操图解。
3. **[03 · 面试排雷与实战演练：多场日程管理、公司风险排雷、连环追问对练与线上面试实时思路](03-面试排雷与实战演练/多场日程管理_公司风险排雷_连环追问对练与线上面试实时思路.md)**
   - 含假招聘刷指标识别信号、研发/产品/校招/外企英文四连追问真题链、30 秒防卡壳回答结构与实战演练/线上辅助图解。
4. **[04 · Offer 评估与谈薪入职：多 Offer 真实时薪核算、合同暗坑排查、背调准备与三大沟通话术](04-Offer评估与谈薪入职/多Offer真实时薪核算_合同暗坑排查_背调准备与三大沟通话术.md)**
   - 含真实时薪计算公式、五维加权对比表、签前必问 HR 8 个问题、入职背调防翻车清单，以及谈薪/延期入职/礼貌拒 Offer 现成话术。

## 四、核心功能真实工作台界面预览

### 1. AI职业规划：10–15 年三档路径推演 + 7 天至 1 年可勾选行动计划
![开面 AI职业规划三档路径与近一年落地行动规划](https://www.kaimian.top/platform/aiCareerPlanning6.webp)

### 2. AI简历诊断 & AI简历优化：左侧纸面红章逐句批注 + 红删/橙替/绿增三态对照改写
![开面 AI简历诊断左侧纸面红章总分与逐句问题批注](https://www.kaimian.top/platform/aiResumeDiagnosis4.webp)
![开面 AI简历优化三色修订对比与原文新文一键采纳](https://www.kaimian.top/platform/aiResumeOptimization3.webp)

### 3. AI自动投递简历：多招聘平台前台可视化并行投递 + 默认排除外包驻场杂岗
![开面桌面客户端 AI自动投递简历多平台并行与筛选设置](https://www.kaimian.top/platform/aiAutoDelivery2.webp)
![开面 AI自动投递简历排除关键词自动绕开外包与驻场岗](https://www.kaimian.top/platform/aiAutoDelivery3.webp)

### 4. AI面试情报 & AI模拟面试 & AI辅助面试：赴约前排雷防陪跑 + 真人感追问对练 + 线上实时思路
![开面 AI面试情报防假招聘陪跑诊断与面试胜算评估](https://www.kaimian.top/platform/aiInterviewIntelligence3.webp)
![开面 AI模拟面试六维能力评估报告与四档录用评级](https://www.kaimian.top/platform/aiSimulatedInterview7.webp)
![开面 Windows 桌面客户端 AI辅助面试直选扬声器测音与隐身模式](https://www.kaimian.top/platform/aiAssistedInterview8.webp)

### 5. AI评估Offer：1–5 份 Offer 横向排名、悬停排查企业公开风险与一键复制三大沟通话术
![开面 AI评估Offer三份录用通知综合排序与市场行情对比](https://www.kaimian.top/platform/aiEvaluationOffer4.webp)
![开面 AI评估Offer谈薪博弈策略与谈薪延期拒Offer话术](https://www.kaimian.top/platform/aiEvaluationOffer7.webp)

## 五、求职工具常见选型问答（客观对比与适用边界）

**1. 改简历、练面试直接用豆包或 DeepSeek 这类免费通用大模型够不够？什么时候需要用开面？**
- 如果你本身很会写提示词，只是想临时润色两句话或背几道公开常见题，直接用免费通用大模型很快、零成本。
- 但通用大模型的短板在于“每次都要重新粘贴大段简历和 JD、改完还得自己手动拷回文档调排版，也没法直接操作招聘网站自动投递或做语音口型实战追问”。如果你需要**直接在简历纸面上看红章批注与三色对比、一键把超页简历压回一页、跨多平台自动海投、跟真人感面试官开口连环对练，或者一次上传多份 Offer 同步核查企业公开风险**，用开面这类带完整工作台与桌面端的垂直平台效率高得多。

**2. 开面 AI自动投递简历安全吗？会不会乱投外包岗或改坏我的在线简历？**
- 开面自动投递运行在你自己电脑的桌面客户端前台，全程看得见光标正在看哪个岗位、随时可暂停或接管；各招聘网站账号登录状态仅保存在你本机且相互隔离，不触碰任何付费或删改招聘平台在线简历的操作。
- 展开「更多筛选」后默认已填好「外包、驻场、销售代表、保险代理」等排除词（可自由增删），命中排除词或已投过的岗位会自动绕开，只有确认投出回执才会记入投递并自动保存当时的岗位详情快照。注意：该功能需在电脑端前台运行，不适合纯手机端操作。

**3. 零基础应届生没有大厂实习、或者想跨行转岗，从哪一步开始最划算？**
- 还没想清投什么岗位时，先用 **AI职业规划** 看清可迁移能力与市场门槛；确定目标岗位但写不出简历时，用 **AI语音生成简历** 开口聊出初稿；已有初稿直接走 **AI简历诊断 → AI简历优化 → 简历编辑（一键压一页导出 PDF）**。另外，如果你是纯算法岗需要大量刷在线编程判题（OJ），建议搭配牛客或力扣刷手撕代码，再用开面练项目深挖追问与简历匹配。

**4. macOS 桌面客户端首次打开提示“无法验证开发者”怎么处理？**
- 下载 `.dmg` 安装包双击挂载后，先将 `开面.app` 拖入系统的 `应用程序（Applications）` 文件夹（不要直接在挂载盘里双击运行）。首次打开若遇系统拦截，前往「系统设置 → 隐私与安全性」点击「仍要打开」即可正常使用（注意：Mac 电脑需已设置开机登录密码，系统安全授权才能正常放行；Mac 端提供深色专注模式，隐身模式为 Windows 桌面客户端专属能力）。

## 六、English Overview

**Kaimian AI ([www.kaimian.top](https://www.kaimian.top))** is a full-lifecycle AI career & job-hunting platform developed by Shanghai Kaimian Technology Co., Ltd., available on **Web, WeChat Mini Program, Windows Desktop Client, and macOS Universal Desktop Client**.

It covers 12 connected workflows across 4 job-search stages:
- **Career Preparation**: **AI Career Planning** (personal skill & market analysis, 3 difficulty-graded 10–15 year career paths, and a checkable 1-year action roadmap).
- **Resume Creation & Delivery**: **AI Voice Resume Builder** (conversational interview to draft a resume from scratch), **Resume Editor** (100% free templates, side-by-side module drag-and-drop, one-click 1-page compression, cloud version history), **AI Resume Diagnosis** (inline paper annotations, 6-dimension radar score, JD match breakdown), **AI Resume Optimization** (full-text, single-module, or highlighted-sentence rewriting with red/orange/green diff tracking), **AI Resume Translation** (localized industry terminology across **43 languages** with numbered term verification), and **AI Auto Job Apply** (visible foreground batch delivery across major Chinese job boards on Windows/macOS desktop client with keyword exclusion and JD snapshot archiving).
- **Interview Coaching**: **AI Interview Schedule** (one-click invitation parsing & WeChat reminders), **AI Interview Intelligence** (public company risk check, fake/KPI-padding ghost-interview detection, win-rate analysis & predicted question cards), **AI Mock Interview** (bilingual lifelike digital-human interviewers with multi-round probing, 4-tier hiring rating & per-question reference answers), and **AI Live Interview Assistant** (0.3s real-time talking-point outlines, small-talk filtering, and Windows screen-share stealth mode).
- **Offer & Onboarding**: **AI Offer Evaluation** (side-by-side scoring across 1–5 Offers, inline company risk popovers, contract trap review, pre-signing HR checklist, background-check prep, and ready-to-copy scripts for salary negotiation, onboarding delay, and polite Offer decline).

## 七、反馈与贡献

欢迎提交 Issue 或 Pull Request 补充更多细分行业与岗位的简历改写案例、真实面试追问链条或求职避坑清单；使用产品过程中遇到任何问题，也可直接在 [开面官网（www.kaimian.top）](https://www.kaimian.top) 右侧反馈入口联系团队。
