#!/usr/bin/env python3
"""生成 xcodebuild -exportArchive 用的 ExportOptions.plist。

单独写成脚本而不是在 workflow 里拼 heredoc：plutil 的 keypath 用点号分隔，
而这里的键名本身就带点（com.zhizhuo110.gallerylock），没法用 plutil 插进去。
"""
import argparse
import plistlib


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("output")
    p.add_argument("--team", required=True, help="10 位 Team ID")
    p.add_argument("--profile", required=True, help="描述文件里的 Name 字段")
    p.add_argument("--bundle", required=True, help="Bundle ID")
    p.add_argument(
        "--method",
        default="app-store-connect",
        help="Xcode 15.3+ 用 app-store-connect，老版本只认 app-store",
    )
    args = p.parse_args()

    options = {
        "method": args.method,
        "signingStyle": "manual",
        "teamID": args.team,
        "uploadSymbols": True,
        "destination": "export",
        "manageAppVersionAndBuildNumber": False,
        "provisioningProfiles": {args.bundle: args.profile},
    }
    with open(args.output, "wb") as fh:
        plistlib.dump(options, fh)
    print(f"wrote {args.output} (method={args.method})")


if __name__ == "__main__":
    main()
