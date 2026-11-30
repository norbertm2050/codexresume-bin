# codexresume-bin

简体中文 · [English](README.en.md)

[codexresume](https://github.com/daquexian/codexresume) 的第三方预编译发行仓库。恢复会话需要本机已有 `codex` CLI。

## 新机安装

| 系统 | 架构 | 构建和验证 |
| --- | --- | --- |
| Linux | x86_64、ARM64（aarch64） | 静态链接，在对应架构的 Ubuntu 24.04 上验证 |
| macOS | Intel（x86_64）、Apple 芯片（ARM64） | 部署目标为 macOS 11.0，在对应架构的 macOS 15 上验证 |

以平时运行 `codex` 的用户在 Bash 或 Zsh 中执行下面整段命令。需要 `curl` 和系统自带的常用命令，无需 `sudo`、Rust 或 Cargo。Apple 芯片上的终端请以原生模式运行，安装脚本根据终端报告的架构选择安装包。

```sh
(set -o pipefail
 curl -fsSL https://raw.githubusercontent.com/norbertm2050/codexresume-bin/main/install.sh |
   ZDOTDIR="${ZDOTDIR:-$HOME}" sh
) && . "$HOME/.local/share/codexresume/shell-init.sh"
```

脚本会识别架构、校验 SHA-256，将程序装到 `~/.local/bin`，并为 Bash 和 Zsh 添加启动配置。最后一行在当前终端立即加载补全。以后新开的终端和 SSH 会话也会自动加载。可以用以下命令验证安装并打开会话选择器。

```sh
codexresume --version
codexresume --all
```

输入 `codexres` 后按 **Tab** 可补全命令名。输入 `codexresume --la` 后按 **Tab** 可补全 `--last`。如果之前只运行了 `curl … | sh`，直接在同一终端运行下面这一行即可加载补全，无需重新安装。

```sh
. "$HOME/.local/share/codexresume/shell-init.sh"
```

可用 `CODEXRESUME_INSTALL_DIR` 指定安装目录。安装命令会把当前的 `ZDOTDIR` 传给安装脚本，因此也支持自定义的 Zsh 配置目录。CI 或自行管理 shell 配置时，可使用 `curl … | CODEXRESUME_NO_SHELL_SETUP=1 sh` 仅安装二进制。

## 升级与回退

再次运行安装命令即可升级到[最新发行](https://github.com/norbertm2050/codexresume-bin/releases/latest)。[Releases](https://github.com/norbertm2050/codexresume-bin/releases) 的标题显示上游版本。标签 `v0.1.1-3` 表示上游 `0.1.1` 的第三次打包。安装时可指定带有所需系统和架构的标签。以下命令在 Linux 和 macOS 上安装上游 `0.1.0` 并配置 shell 补全。

```sh
(set -o pipefail
 curl -fsSL https://raw.githubusercontent.com/norbertm2050/codexresume-bin/main/install.sh |
   ZDOTDIR="${ZDOTDIR:-$HOME}" sh -s -- v0.1.0-1
) && . "$HOME/.local/share/codexresume/shell-init.sh"
```

离线部署时，可在联网机器从 [Releases](https://github.com/norbertm2050/codexresume-bin/releases) 下载对应系统和架构的 `.tar.gz` 和 `.sha256`，校验后将归档复制到目标机器。解压并把 `codexresume` 放进 `~/.local/bin` 即可。早期的 `v0.1.1-1` 和 `v0.1.1-2` 已下架，固定到这两个标签的安装命令可改用 `v0.1.1-3`。

## 自动发版

[GitHub Actions](https://github.com/norbertm2050/codexresume-bin/actions/workflows/release.yml) 每天在北京时间 10:23 检查 crates.io 上未被撤回的全部稳定版，并为尚未覆盖的版本打包。每个版本都会校验上游源码，按其 Cargo 锁文件构建四个目标，在各目标上验证二进制和安装脚本，再发布为 `v<上游版本>-<打包序号>`。每次发行都附带 SHA-256 和记录源码版本与校验值的 `upstream.txt`。补发历史版本时，默认安装仍会选择最新上游版本。

维护者可在 Actions 中选择 **Run workflow** 立即检查。如果需要为同一上游版本重打包，请填写尚未使用的 `package_revision`。也可更新仓库中的 `upstream.txt` 后推送匹配的 `v<上游版本>-<打包序号>` 标签，手动打包指定版本。自动流程使用 GitHub 提供的内置令牌。仓库 45 天无推送时，流程会在 `automation-keepalive` 分支提交一个空提交，以保持公开仓库的计划任务活跃。

上游许可证为 [Apache-2.0](LICENSE)。归档附带上游许可证。
