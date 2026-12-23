"""Kaimian (www.kaimian.top) Open-Source Career & Job-Hunting Toolkit."""

import re
from typing import Dict, Any, Optional

__version__ = "1.0.0"

KAIMIAN_SITE = "https://www.kaimian.top"
KAIMIAN_SCHOOL = "https://www.kaimian.top/school"
KAIMIAN_REPO = "https://github.com/1yefeng/kaimian"
KAIMIAN_GITEE = "https://gitee.com/one-leaf-wind/kaimian"
KAIMIAN_GITCODE = "https://gitcode.com/YuDuzhineng/kaimian"

KAIMIAN_MODULES = [
    ("求职准备", "AI职业规划", "梳理个人筹码与真实市场门槛，推演稳妥/中等/挑战 3 条 10-15 年路径与 7 天至 1 年打卡行动表"),
    ("简历写投", "AI语音生成简历", "零基础开口聊天引导挖掘校园、实习与工作亮点，自动生成完整结构化在线简历"),
    ("简历写投", "简历编辑", "海量专业模板全部免费、短模块左右分栏拖拽、一键「一页模式」压页与云端多版本留档"),
    ("简历写投", "AI简历诊断", "左侧简历纸面红章总分与逐句问题批注 + 右侧六维打分、人岗匹配四维差距与五阶段修改处方"),
    ("简历写投", "AI简历优化", "全文、单模块、鼠标划选单句三级精准改写，红删/橙替/绿增三态对比一键采纳，绝不编造假数据"),
    ("简历写投", "AI简历翻译", "支持 43 种语言外企本土化术语转换，配数字编号专业名词对照卡与划句重译，独立保存外语版"),
    ("简历写投", "AI自动投递简历", "Windows/macOS 桌面端在 BOSS直聘/智联/猎聘/前程无忧等平台并行筛岗投递，默认排除外包驻场词并留存 JD 快照"),
    ("面试辅导", "AI面试日程", "粘贴面试通知一键识别建日程，周/月视图排期与微信扫码提醒，一键联动情报、模拟与辅助面试"),
    ("面试辅导", "AI面试情报", "面试前排查企业行政处罚/劳动仲裁公开风险、假招聘刷指标陪跑诊断、胜算评估与预测题卡"),
    ("面试辅导", "AI模拟面试", "随机/指定公司双模式，真人感数字人面试官中英双语连续深挖追问，输出四档录用评级与逐题参考答案"),
    ("面试辅导", "AI辅助面试", "线上面试 0.3 秒极速识别真问题生成口语化答题要点，Windows 桌面端支持直选扬声器、窗口置顶与共享屏幕隐身"),
    ("入职陪伴", "AI评估Offer", "1-5 份 Offer 横向排名对比、悬停查公司风险、五维优劣拆解，附签前追问清单、背调准备与谈薪/延期/拒 Offer 话术"),
]


def calculate_offer_real_hourly(
    monthly: float = 16000.0,
    months: float = 14.0,
    guaranteed_bonus: float = 0.0,
    fund_base: Optional[float] = None,
    fund_rate: float = 0.12,
    probation_months: int = 3,
    probation_discount: float = 1.0,
    weekly_hours: float = 45.0,
    daily_commute_hours: float = 1.5,
    work_days_per_week: int = 5,
) -> Dict[str, Any]:
    fb = monthly if fund_base is None else fund_base
    base_annual = monthly * 12.0
    promised_extra = max(0.0, months - 12.0) * monthly + guaranteed_bonus
    annual_fund_both = fb * fund_rate * 2.0 * 12.0
    probation_loss = monthly * (1.0 - probation_discount) * probation_months
    certain_annual = base_annual + promised_extra + annual_fund_both - probation_loss
    weekly_occupied = weekly_hours + daily_commute_hours * work_days_per_week
    annual_hours = max(1.0, weekly_occupied * 50.0)
    real_hourly = certain_annual / annual_hours
    warnings = []
    if probation_discount < 1.0:
        warnings.append(f"试用期薪资打 {round(probation_discount * 100)}% 折，首年隐性少拿 {round(probation_loss)} 元")
    if fund_rate < 0.08 or fb < monthly * 0.7:
        warnings.append("公积金缴纳基数或比例偏低，隐性现金福利损失较大")
    if weekly_occupied >= 58:
        warnings.append("每周工时与往返通勤合计偏高，注意核算真实性价比")
    return {
        "certain_annual_total": round(certain_annual),
        "annual_fund_both_sides": round(annual_fund_both),
        "probation_loss": round(probation_loss),
        "real_hourly_wage": round(real_hourly, 2),
        "total_weekly_occupied": round(weekly_occupied, 1),
        "warnings": warnings,
    }


def audit_resume_text(resume_text: str, jd_text: str = "") -> Dict[str, Any]:
    weak_verbs = len(re.findall(r"负责|参与|协助|帮助|配合|学习了|了解了", resume_text))
    numbers = len(re.findall(r"\d+(?:\.\d+)?(?:%|倍|万|千|ms|s|QPS|人|篇|场|个)", resume_text, flags=re.I))
    casing_issues = []
    for wrong, right in [
        ("mysql", "MySQL"),
        ("redis", "Redis"),
        ("javascript", "JavaScript"),
        ("typescript", "TypeScript"),
        ("springboot", "Spring Boot"),
        ("powerpoint", "PowerPoint"),
    ]:
        if re.search(rf"\b{wrong}\b", resume_text):
            casing_issues.append(f"{wrong} -> 建议规范写为 {right}")
    jd_cov = None
    if jd_text.strip():
        seen = []
        for tok in re.findall(r"[A-Za-z][A-Za-z0-9+#.-]{1,18}|[\u4e00-\u9fa5]{2,6}", jd_text):
            if tok not in seen:
                seen.append(tok)
        tokens = seen[:25]
        matched = sum(1 for t in tokens if t.lower() in resume_text.lower())
        jd_cov = {
            "matched": matched,
            "total_sampled": len(tokens),
            "rate": round(matched / len(tokens) * 100) if tokens else 0,
        }
    return {
        "char_count": len(resume_text),
        "weak_verb_count": weak_verbs,
        "quantified_metric_count": numbers,
        "casing_issues": casing_issues,
        "jd_coverage": jd_cov,
    }
