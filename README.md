# codexresume-bin

[codexresume](https://github.com/daquexian/codexresume) 的第三方 Linux 预编译发行仓库。支持 x86_64 和 ARM64。目标服务器只需常见的 Linux 命令行工具，无需安装 Rust 或 Cargo。恢复会话需要服务器上已有 `codex` CLI。

## 安装

```sh
curl -fsSL https://raw.githubusercontent.com/norbertm2050/codexresume-bin/main/install.sh | sh
$HOME/.local/bin/codexresume --version
```

脚本自动检测架构，下载最新 GitHub Release，验证 SHA-256，并将 `codexresume` 安装到 `~/.local/bin`。如果该目录已在 `PATH` 中，可以直接运行 `codexresume --all`。

固定安装版本时，将发行标签传给脚本。也可以用 `CODEXRESUME_INSTALL_DIR` 指定安装目录。

```sh
curl -fsSL https://raw.githubusercontent.com/norbertm2050/codexresume-bin/v0.1.1-1/install.sh | sh -s -- v0.1.1-1
```

离线部署时，可在联网机器从 [Releases](https://github.com/norbertm2050/codexresume-bin/releases) 下载对应架构的 `.tar.gz` 和 `.sha256`，校验后将归档复制到服务器。解压并把 `codexresume` 放进 `~/.local/bin` 即可。

## 打包

`upstream.txt` 固定 crates.io 的源码版本和 SHA-256。当前源码对应上游提交 [`eb54ff0`](https://github.com/daquexian/codexresume/commit/eb54ff0e612016a5333537163ab9e3192415ce4f)。GitHub Actions 校验源码归档并使用其中的 Cargo 锁文件构建，在两种架构上检查静态链接及 `--version`、`--help`。推送 `v<上游版本>-<打包序号>` 标签会发布归档和各自的 SHA-256。

上游许可证为 [Apache-2.0](LICENSE)。归档附带上游许可证。
