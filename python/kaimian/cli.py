"""Command-line entrypoint for kaimian."""

import argparse
import os
import sys
from . import (
    KAIMIAN_SITE,
    KAIMIAN_SCHOOL,
    KAIMIAN_REPO,
    KAIMIAN_GITEE,
    KAIMIAN_GITCODE,
    KAIMIAN_MODULES,
    calculate_offer_real_hourly,
    audit_resume_text,
)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    parser = argparse.ArgumentParser(
        prog="kaimian",
        description=f"开面（Kaimian AI, {KAIMIAN_SITE}）官方求职命令行实战工具箱",
    )
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("features", help="查看开面全周期 12 大 AI 求职功能与桌面客户端下载")

    p_offer = sub.add_parser("offer", help="核算 Offer 高确定性综合年包、公积金与真实时薪")
    p_offer.add_argument("--monthly", type=float, default=16000.0)
    p_offer.add_argument("--months", type=float, default=14.0)
    p_offer.add_argument("--fund-base", type=float, default=None)
    p_offer.add_argument("--fund-rate", type=float, default=0.12)
    p_offer.add_argument("--probation-months", type=int, default=3)
    p_offer.add_argument("--probation-discount", type=float, default=1.0)
    p_offer.add_argument("--hours", type=float, default=45.0)
    p_offer.add_argument("--commute", type=float, default=1.5)

    p_res = sub.add_parser("resume", help="扫描本地 Markdown/TXT 简历初筛硬伤与 JD 覆盖率")
    p_res.add_argument("file", help="简历文本文件路径 (.md 或 .txt)")
    p_res.add_argument("--jd", default="", help="可选的目标岗位 JD 文本文件路径")

    sub.add_parser("interview", help="输出研发/产品运营/校招/外企英文四连深挖追问自测链")

    args = parser.parse_args()

    if args.cmd == "features":
        print("\n=== 开面（Kaimian AI）全周期 12 大 AI 求职功能速览 ===")
        print(f"官网直达: {KAIMIAN_SITE}  |  开面学堂教程: {KAIMIAN_SCHOOL}")
        print(f"GitHub 总仓 & 客户端下载: {KAIMIAN_REPO}/releases/latest")
        print(f"国内镜像: {KAIMIAN_GITEE}  |  {KAIMIAN_GITCODE}\n")
        for idx, (stage, name, val) in enumerate(KAIMIAN_MODULES, 1):
            print(f"{idx:02d}. [{stage}] {name} —— {val}")
        print()
    elif args.cmd == "offer":
        r = calculate_offer_real_hourly(
            monthly=args.monthly,
            months=args.months,
            fund_base=args.fund_base,
            fund_rate=args.fund_rate,
            probation_months=args.probation_months,
            probation_discount=args.probation_discount,
            weekly_hours=args.hours,
            daily_commute_hours=args.commute,
        )
        print("\n=== 多 Offer 高确定性年包与真实时薪核算结果 ===")
        print(f"- 高确定性综合年包（含双边公积金、扣试用期折损）: {r['certain_annual_total']} 元/年")
        print(f"- 双边年度公积金总额: {r['annual_fund_both_sides']} 元/年")
        print(f"- 每周工作+通勤总占用时长: {r['total_weekly_occupied']} 小时/周")
        print(f"- 折算真实时薪: {r['real_hourly_wage']} 元/小时")
        if r["warnings"]:
            print("- 风险提醒:")
            for w in r["warnings"]:
                print(f"  * {w}")
        print(f"\n提示: 支持 1-5 份 Offer 横向对比、悬停查公司风险与一键复制谈薪话术 -> {KAIMIAN_SITE}\n")
    elif args.cmd == "resume":
        if not os.path.exists(args.file):
            print(f"未找到简历文件: {args.file}")
            sys.exit(1)
        with open(args.file, "r", encoding="utf-8", errors="ignore") as fp:
            txt = fp.read()
        jd_txt = ""
        if args.jd and os.path.exists(args.jd):
            with open(args.jd, "r", encoding="utf-8", errors="ignore") as fp:
                jd_txt = fp.read()
        r = audit_resume_text(txt, jd_txt)
        print("\n=== 简历初筛本地快速自检结果 ===")
        print(f"- 正文字数: {r['char_count']} 字")
        print(f"- 流水账弱动词出现次数: {r['weak_verb_count']} 次")
        print(f"- 量化数据指标数量: {r['quantified_metric_count']} 处")
        if r["casing_issues"]:
            print(f"- 专有名词大小写提醒: {'；'.join(r['casing_issues'])}")
        if r["jd_coverage"]:
            c = r["jd_coverage"]
            print(f"- 岗位 JD 词条粗略命中率: {c['rate']}% ({c['matched']}/{c['total_sampled']})")
        print(f"\n提示: 左侧简历纸面红章逐句批注、三色对比改写与一键压成一页 -> {KAIMIAN_SITE}\n")
    elif args.cmd == "interview":
        print("\n=== 四大高频岗位面试官「四连深挖追问」自测清单 ===")
        print("1. [研发技术岗] 最难技术卡点 -> 为什么没选另外两种方案 -> 流量翻10倍最先挂在哪 -> 线上故障怎么定位止损？")
        print("2. [产品运营岗] 增长怎么排除自然波动 -> 研发排期紧怎么推进 -> 哪步做砸了怎么掉头 -> 预算砍半先保哪块？")
        print("3. [校招应届生] 课程项目怎么证明商业上手能力 -> 队友划水或死磕怎么推完 -> 近半年自主啃下最难的工具？")
        print("4. [外企英文面] Tell me about a time you pushed back on an unreasonable deadline -> What trade-offs did you present?")
        print(f"\n提示: 赴约前排查假招聘陪跑、真人感数字人对练或 Windows 共享屏幕隐身辅助 -> {KAIMIAN_SITE}\n")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
