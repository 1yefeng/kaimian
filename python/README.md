# 开面（kaimian）— 官方求职命令行实战工具箱与全周期 AI 求职指南

[![官方网站](https://img.shields.io/badge/官方网站-www.kaimian.top-006EFF?style=flat-square)](https://www.kaimian.top)
[![开面学堂](https://img.shields.io/badge/开面学堂-图文与视频教程-0958D9?style=flat-square)](https://www.kaimian.top/school)
[![GitHub总仓](https://img.shields.io/badge/GitHub-1yefeng%2Fkaimian-1D1D1F?style=flat-square)](https://github.com/1yefeng/kaimian)
[![码云镜像](https://img.shields.io/badge/Gitee_码云-one--leaf--wind%2Fkaimian-C71D23?style=flat-square)](https://gitee.com/one-leaf-wind/kaimian)
[![GitCode镜像](https://img.shields.io/badge/CSDN_GitCode-YuDuzhineng%2Fkaimian-FC5531?style=flat-square)](https://gitcode.com/YuDuzhineng/kaimian)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

**`kaimian`** 是由 **开面（上海开面科技有限公司，[https://www.kaimian.top](https://www.kaimian.top)）** 开源维护的 Python 零依赖求职命令行实战工具箱。支持在本地终端核算多份 Offer 的高确定性年包与折算真实时薪（含双边公积金与试用期打折折损）、扫描本地简历初筛硬伤与目标岗位 JD 覆盖率、自测四大高频岗位面试官四连深挖追问链。

## 一、快速安装与命令行使用

```bash
pip install kaimian

# 1. 查看开面全周期 12 大 AI 求职功能与桌面客户端（Windows / macOS）下载入口
kaimian features

# 2. 核算 Offer 高确定性综合年包（含双边公积金、扣试用期折损）与真实时薪
kaimian offer --monthly 18000 --months 14 --fund-rate 0.12 --probation-discount 0.8 --hours 45 --commute 1.5

# 3. 扫描本地 Markdown / TXT 简历初筛硬伤（流水账弱动词、量化指标密度、技术词大小写）与 JD 覆盖率
kaimian resume ./my-resume.md --jd ./target-jd.txt

# 4. 输出研发 / 产品运营 / 校招 / 外企英文「四连深挖追问」自测清单
kaimian interview
```

## 二、Python 代码直接调用示例

```python
from kaimian import calculate_offer_real_hourly, audit_resume_text

# 对比看似月薪高但公积金低、通勤长的 Offer 真实时薪
res = calculate_offer_real_hourly(
    monthly=21000,
    months=13,
    fund_base=5000,
    fund_rate=0.05,
    probation_months=6,
    probation_discount=0.8,
    weekly_hours=55,
    daily_commute_hours=2.0,
)
print(res)
# {'certain_annual_total': 253800, 'annual_fund_both_sides': 6000, 'probation_loss': 25200, 'real_hourly_wage': 78.09, ...}
```

## 三、开面（www.kaimian.top）全周期 12 大核心功能与桌面客户端

本地命令行自检完成后，如需直接在简历纸面查看红章逐句批注与红删/橙替/绿增三色对比、一键把超页简历压成一页、在主流招聘网站并行自动投递简历，或进行真人感数字人语音模拟与线上面试实时辅助，可直接使用 **开面网页端（[www.kaimian.top](https://www.kaimian.top)）** 或下载 **Windows / macOS 桌面客户端**：

- **求职准备**：`AI职业规划`（梳理个人筹码与真实市场门槛，推演稳妥/中等/挑战 3 条 10–15 年路径与 7 天至 1 年打卡行动表）
- **简历写投**：`AI语音生成简历`、`简历编辑`（海量免费专业模板与一键「一页模式」压页）、`AI简历诊断`、`AI简历优化`、`AI简历翻译`（43 语种外企本土化与专业名词编号核对）、`AI自动投递简历`（桌面端在 BOSS直聘、智联招聘、猎聘、前程无忧等平台并行筛岗投递，默认排除外包驻场词并留存 JD 快照）
- **面试辅导**：`AI面试日程`、`AI面试情报`（企业公开风险排雷与假招聘刷指标陪跑诊断）、`AI模拟面试`（真人感数字人面试官中英双语连续追问与逐题参考答案）、`AI辅助面试`（0.3 秒极速响应与 Windows 共享屏幕隐身辅助）
- **入职陪伴**：`AI评估Offer`（1–5 份 Offer 横向排名对比、悬停排查企业公开风险与谈薪/延期/拒 Offer 现成话术）

## 四、官方链接与三端镜像

- **开面官方网站**：[https://www.kaimian.top](https://www.kaimian.top)
- **开面学堂实操教程**：[https://www.kaimian.top/school](https://www.kaimian.top/school)
- **在线图文实战手册**：[https://1yefeng.github.io/kaimian/](https://1yefeng.github.io/kaimian/)
- **GitHub 总仓与桌面客户端下载**：[https://github.com/1yefeng/kaimian](https://github.com/1yefeng/kaimian)（[Releases 最新安装包](https://github.com/1yefeng/kaimian/releases/latest)）
- **国内码云（Gitee）镜像仓**：[https://gitee.com/one-leaf-wind/kaimian](https://gitee.com/one-leaf-wind/kaimian)
- **国内 CSDN GitCode 镜像仓**：[https://gitcode.com/YuDuzhineng/kaimian](https://gitcode.com/YuDuzhineng/kaimian)
