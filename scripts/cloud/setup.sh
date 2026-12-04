#!/usr/bin/env bash
# Setup script for the Claude Code cloud environment of this repo.
# Paste the whole file into the environment's "Setup script" field on claude.ai/code
# (or load it from this file). It runs as root on Ubuntu 24.04 BEFORE the repo is cloned,
# so it must not read anything from the repo. If it finishes in about 5 minutes, the
# result is snapshotted and reused for about 7 days.
#
# Network: "Limited" with package managers is enough (archive.ubuntu.com, github.com,
# pypi.org are on the default allowlist). CTAN is not, which is why TeX comes from apt.
#
# It always exits 0: a failing setup script stops the session from starting at all.
# The SessionStart hook (scripts/cloud/session_start.sh) reports anything still missing.

QUARTO_VERSION=1.10.18   # keep equal to the laptop's `quarto --version` (matters for _freeze/)

log() { echo "[setup] $*"; }
export DEBIAN_FRONTEND=noninteractive

log "apt: make, poppler-utils, fonts, TeX (xelatex + what Quarto's PDF template loads)"
apt-get update -qq || log "apt-get update failed"
# texlive-fonts-extra is big, but it is the only Ubuntu package with fontawesome5,
# which Quarto's PDF callouts need. texlive-latex-recommended has KOMA-Script (scrbook,
# scrreprt), fontspec and unicode-math; texlive-latex-extra has tcolorbox, fvextra, framed.
apt-get install -y -qq --no-install-recommends \
  make poppler-utils fonts-dejavu fontconfig lmodern \
  texlive-xetex texlive-latex-base texlive-latex-recommended texlive-latex-extra \
  texlive-fonts-recommended texlive-fonts-extra texlive-pictures texlive-plain-generic \
  || log "apt-get install failed"

if ! quarto --version 2>/dev/null | grep -qx "$QUARTO_VERSION"; then
  log "Quarto $QUARTO_VERSION"
  deb=/tmp/quarto-$QUARTO_VERSION.deb
  curl -fsSL -o "$deb" \
    "https://github.com/quarto-dev/quarto-cli/releases/download/v$QUARTO_VERSION/quarto-$QUARTO_VERSION-linux-amd64.deb" \
    && dpkg -i "$deb" || log "Quarto install failed"
  rm -f "$deb"
fi

# The repo's .python-version says 3.14 (any recent Python is fine). Installing it here puts it
# in the cached snapshot, so `uv sync` at session start doesn't download it every time.
log "Python 3.14 for uv (python-build-standalone, from github.com)"
uv python install 3.14 || log "uv python install failed"

log "done: $(quarto --version 2>/dev/null || echo 'no quarto'), $(xelatex --version 2>/dev/null | head -1 || echo 'no xelatex')"
exit 0
