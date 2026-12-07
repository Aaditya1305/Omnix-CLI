# Omnix CLI packaging

The release workflow builds a Rust `omnix` frontend and a Python engine wheel into
one archive for each supported target. Downloads are attached to the
[GitHub release](https://github.com/bibek200620/Omnix-CLI/releases).

## Supported release targets

| Target | Frontend | Engine runtime |
| --- | --- | --- |
| macOS arm64 | Rust release binary | Python 3.12+ in an isolated venv |
| Linux x86_64 (Ubuntu 22.04 baseline) | Rust release binary | Python 3.12+ in an isolated venv |

Intel macOS, Linux arm64, and Windows are not release targets yet. Add a target only
after its clean-machine CI and terminal-interaction checks pass.

## Install and upgrade

The installer selects the matching release archive, verifies its SHA-256 checksum,
creates an isolated Python virtual environment, installs the engine wheel with the
dependency versions and hashes exported from `cli/engine/uv.lock`, and puts a small
`omnix` launcher in `~/.local/bin`. Python 3.12 or newer, `curl`, and a SHA-256 utility
must be available. Add `~/.local/bin` to `PATH` if the installer reports it is missing.

Install or upgrade with:

```sh
curl -fL https://github.com/bibek200620/Omnix-CLI/releases/latest/download/install.sh -o omnix-install.sh
sh omnix-install.sh
```

Run `sh omnix-install.sh --help` to see the requirements and install directories.

Running the same command again upgrades the application runtime in place. The CLI
keeps project state in each workspace's `.project/` directory and credentials in the
operating system keyring; installation does not modify either.

## Uninstall

After installation, remove the CLI runtime and launcher with:

```sh
sh "${XDG_DATA_HOME:-$HOME/.local/share}/omnix/uninstall.sh"
```

Uninstall removes the app runtime only. It leaves project folders, `.project/` data,
and account credentials unchanged.

## Release verification

Download an archive and `SHA256SUMS` from the same release. Verify the archive
using the matching checksum entry. For releases with build attestations, verify provenance using
`gh attestation verify ARCHIVE --repo bibek200620/Omnix-CLI`.

Maintainers can follow the [release checklist](../CONTRIBUTING.md#maintainer-release-checklist).
The dispatch workflow builds and tests the archives on native runners, then
attaches them, the standalone Python distributions, the installer, and checksums
to the draft. CI verifies the installer lifecycle independently for pull requests.
