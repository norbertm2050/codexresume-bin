# codexresume-bin

[简体中文](README.md) · English

Unofficial prebuilt releases of [codexresume](https://github.com/daquexian/codexresume). The `codex` CLI must be available on the machine to resume a session.

## Install on a new machine

| Operating system | Architectures | Build and test coverage |
| --- | --- | --- |
| Linux | x86_64, ARM64 (aarch64) | Statically linked and tested on Ubuntu 24.04 for each architecture |
| macOS | Intel (x86_64), Apple silicon (ARM64) | macOS 11.0 deployment target, tested on macOS 15 for each architecture |

Run the entire command below in Bash or Zsh as the user who normally runs `codex`. Installation requires `curl` and standard shell utilities, with no `sudo`, Rust, or Cargo. On Apple silicon, run the installer in a native terminal to select the ARM64 binary.

```sh
(set -o pipefail
 curl -fsSL https://raw.githubusercontent.com/norbertm2050/codexresume-bin/main/install.sh |
   ZDOTDIR="${ZDOTDIR:-$HOME}" sh
) && . "$HOME/.local/share/codexresume/shell-init.sh"
```

The installer detects your architecture, verifies the SHA-256 checksum, installs to `~/.local/bin`, and configures Bash and Zsh startup files. The last line enables `PATH` and Tab completion in your current shell. New terminals and interactive SSH sessions load them automatically. Run the following commands to verify the installation and open the session picker.

```sh
codexresume --version
codexresume --all
```

Press Tab after `codexres` to complete the command name, or after `codexresume --la` to complete `--last`. If you previously ran only `curl … | sh`, run the following line in that same terminal to load completion without reinstalling.

```sh
. "$HOME/.local/share/codexresume/shell-init.sh"
```

Set `CODEXRESUME_INSTALL_DIR` in the installer's environment to use a different directory. The installation command passes your current `ZDOTDIR` to the installer to support custom Zsh configuration directories. For CI or a binary-only installation, use `curl … | CODEXRESUME_NO_SHELL_SETUP=1 sh`.

## Upgrade or roll back

Run the installer again to upgrade to the [latest release](https://github.com/norbertm2050/codexresume-bin/releases/latest). Titles on the [Releases page](https://github.com/norbertm2050/codexresume-bin/releases) show the upstream version. A tag such as `v0.1.1-3` identifies the third packaging revision of upstream `0.1.1`. To install an older upstream version for your platform, pass its full release tag.

```sh
(set -o pipefail
 curl -fsSL https://raw.githubusercontent.com/norbertm2050/codexresume-bin/main/install.sh |
   ZDOTDIR="${ZDOTDIR:-$HOME}" sh -s -- v0.1.0-1
) && . "$HOME/.local/share/codexresume/shell-init.sh"
```

For offline deployment, download the matching `.tar.gz` and `.sha256` on a connected machine. Verify the checksum, transfer the archive, and install its `codexresume` binary into `~/.local/bin` on the target machine. Use `v0.1.1-3` in scripts that previously pinned the retired `v0.1.1-1` or `v0.1.1-2` builds.

## Automated releases

[GitHub Actions](https://github.com/norbertm2050/codexresume-bin/actions/workflows/release.yml) checks for missing, non-yanked stable versions on crates.io daily at 02:23 UTC. It verifies the source checksum, builds with the upstream Cargo lockfile, and tests the binary and installer on each of the four targets. Releases include per-archive SHA-256 checksums and an `upstream.txt` manifest. Backfilling an older version preserves the default latest release.

Maintainers can select **Run workflow** to check immediately. To rebuild the latest upstream version, set `package_revision` to an unused revision number. To package a specific version, update the repository's `upstream.txt` and push a matching `v<upstream version>-<packaging revision>` tag. The workflow uses the built-in GitHub token. After 45 days without a push, it records an empty commit on the `automation-keepalive` branch to keep the public repository's schedule active.

The upstream project is licensed under [Apache-2.0](LICENSE), which is included in each archive.
