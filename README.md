# gallerylock-ci

这只是一个 **CI 外壳**，不含任何应用源码。

用途：借公开仓库的免费 macOS runner，编译另一个**私有仓库**里的 iOS 工程，产出未签名 ipa。

## 为什么这样拆

GitHub Actions 对公开仓库的 macOS runner 免费。把编译放在这里、源码放在私有仓库，既省钱又不暴露代码。

## 安全边界

- 仓库里**没有**任何源码、token、证书、密码。
- 唯一需要的两个 secret 配在仓库 Settings → Secrets 里，不会出现在代码和日志中：
  - `SRC_REPO`：私有源码仓库，形如 `owner/name`
  - `SRC_TOKEN`：仅对该私有仓库有读权限的 token
- workflow **只支持手动触发**（`workflow_dispatch`），刻意不加 `pull_request` / `push` 触发。否则别人 fork 后开 PR，可能借运行机会把 secret 带出去。

## 使用

Actions → `build-ipa` → Run workflow → 跑完在 Artifacts 里下载 `GalleryLock-ipa`。

## 换 token

如果怀疑泄露，直接在 GitHub 设置里吊销，然后更新 `SRC_TOKEN`。源码不受影响。

## 上架包（release.yml）

`build.yml` 只出**未签名**侧载包。要出能提审的包，走 `release.yml`（同样只手动触发）：

1. Settings → Secrets 里补这几项：
   - `BUILD_CERT_P12_BASE64` / `P12_PASSWORD`：Apple Distribution 证书
   - `PROFILE_BASE64` / `PROFILE_NAME`：App Store 描述文件及其中 Name 字段
   - `TEAM_ID`
   - `ASC_KEY_ID` / `ASC_ISSUER_ID` / `ASC_KEY_P8_BASE64`：App Store Connect API Key
2. Actions → release-ipa → Run workflow，`upload=true` 时直接推到 App Store Connect。

产物里会带 `codesign.log`，没看到 `Authority=Apple Distribution` 就说明签名没成，脚本会直接失败而不是产出一个假的上架包。

## 静态页面（docs/）

`privacy.html` / `support.html` / `index.html` 由 GitHub Pages 从 `docs/` 目录发布。
**这个仓库不要改名、不要转私有、不要动 `docs/` 路径**：App Store Connect 里填的隐私政策 URL 就指向这里，一旦 404 变成审核问题。
