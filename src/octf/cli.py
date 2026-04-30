"""
OCTF CLI: 命令行入口
"""

import argparse
import sys

from octf.core.executor import run_scenarios
from octf.suites import SkillPackage, Loader
from octf.reports import ReportGenerator


def main():
    parser = argparse.ArgumentParser(prog="octf", description="OpenClaw Testing Framework")
    sub = parser.add_subparsers(dest="command")

    # octf run
    run_p = sub.add_parser("run", help="运行场景/技能包")
    run_p.add_argument("--suite", help="技能包名称或路径")
    run_p.add_argument("--scenarios", nargs="+", help="指定场景名")
    run_p.add_argument("--tags", nargs="+", help="按标签筛选")
    run_p.add_argument("--heartbeat", help="心跳间隔，如30s")
    run_p.add_argument("--model", help="模型配置")

    # octf report
    report_p = sub.add_parser("report", help="生成报告")
    report_p.add_argument("--format", choices=["html", "json", "markdown"], default="html")
    report_p.add_argument("--output", default="./reports")
    report_p.add_argument("--result", required=True, help="之前运行的结果路径")

    # octf list
    list_p = sub.add_parser("list", help="列出可用场景")
    list_p.add_argument("--suite", help="技能包路径")

    args = parser.parse_args()

    if args.command == "run":
        if args.suite:
            result = run_suite(args.suite)
        else:
            print("Error: --suite required for run command")
            sys.exit(1)
        print(result.summary())

    elif args.command == "report":
        print(f"Report generation: {args.format} -> {args.output}")

    elif args.command == "list":
        if args.suite:
            pkg = SkillPackage.load(args.suite)
            for s in pkg.scenarios:
                print(f"  - {s.name} [{', '.join(s.tags)}]")
        else:
            print("Usage: octf list --suite <path>")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
