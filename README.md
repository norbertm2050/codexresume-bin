# codexresume-bin

[codexresume](https://github.com/daquexian/codexresume) 的第三方 Linux 预编译发行仓库。支持 x86_64 和 ARM64。目标服务器只需常见的 Linux 命令行工具，无需安装 Rust 或 Cargo。恢复会话需要服务器上已有 `codex` CLI。

## 新服务器安装

在 Linux x86_64 或 ARM64 服务器上，以平时运行 `codex` 的用户执行。需要 `curl` 和常见 Linux 工具，无需 `sudo`、Rust 或 Cargo。

```sh
curl -fsSL https://raw.githubusercontent.com/norbertm2050/codexresume-bin/main/install.sh | sh
```

脚本自动识别架构、校验 SHA-256，并将程序装到 `~/.local/bin`。它会为服务器上已有的 Bash 和 Zsh 添加启动配置。**重新打开终端或重新 SSH 登录**后，直接运行：

```sh
codexresume --version
codexresume --all
```

输入 `codexres` 后按 **Tab** 可补全命令名。输入 `codexresume --la` 后按 **Tab** 可补全 `--last`。如果想让当前 Bash 或 Zsh 会话立即生效，执行：

```sh
. "$HOME/.local/share/codexresume/shell-init.sh"
```

可用 `CODEXRESUME_INSTALL_DIR` 指定安装目录。用 `CODEXRESUME_NO_SHELL_SETUP=1` 可跳过启动配置和补全安装，适合 CI 或自行管理 shell 配置的环境。如果 Zsh 配置放在自定义目录，请在执行安装时让 `ZDOTDIR` 在环境中可用。

## 升级与回退

再次运行安装命令即可升级到最新打包版本。历史发行保留在 [Releases](https://github.com/norbertm2050/codexresume-bin/releases)。在安装命令中指定标签即可回退，以下命令会安装 `v0.1.1-1` 并配置 shell 补全：


```sh
curl -fsSL https://raw.githubusercontent.com/norbertm2050/codexresume-bin/main/install.sh | sh -s -- v0.1.1-1
```

离线部署时，可在联网机器从 [Releases](https://github.com/norbertm2050/codexresume-bin/releases) 下载对应架构的 `.tar.gz` 和 `.sha256`，校验后将归档复制到服务器。解压并把 `codexresume` 放进 `~/.local/bin` 即可。

## 自动发版

[GitHub Actions](https://github.com/norbertm2050/codexresume-bin/actions/workflows/release.yml) 每天在北京时间 10:23 检查 crates.io 上未被撤回的最新稳定版。发现更新后，校验上游源码、按其 Cargo 锁文件构建两个架构，均通过静态链接、`--version` 和 `--help` 检查后，以 `v<上游版本>-1` 发布。每次发行都附带 SHA-256 和记录源码版本与校验值的 `upstream.txt`。已覆盖的版本会跳过，旧版本始终可按标签安装。

维护者可在 Actions 中选择 **Run workflow** 立即检查。如果需要为同一上游版本重打包，可填写新的 `package_revision`，例如 `2`。也可更新仓库中的 `upstream.txt` 后推送匹配的 `v<上游版本>-<打包序号>` 标签，手动打包指定版本。自动流程使用 GitHub 提供的内置令牌。仓库 45 天无推送时，流程会在 `automation-keepalive` 分支提交一个空提交，以保持公开仓库的计划任务活跃。

上游许可证为 [Apache-2.0](LICENSE)。归档附带上游许可证。
