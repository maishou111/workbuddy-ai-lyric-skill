#!/usr/bin/env bash
set -e
REPO="https://github.com/maishou111/workbuddy-ai-lyric-skill.git"
DEST="$HOME/.workbuddy/skills/ai-lyric-producer"

if ! command -v git >/dev/null 2>&1; then
  echo "[ERROR] Git is not installed. Download ZIP from $REPO and unpack to: $DEST"
  exit 1
fi

if [ -d "$DEST/.git" ]; then
  echo "[UPDATE] $DEST"
  git -C "$DEST" pull
else
  if [ -d "$DEST" ]; then
    mv "$DEST" "${DEST}.bak.$(date +%s)"
    echo "[MOVE] Backed up existing folder."
  fi
  mkdir -p "$(dirname "$DEST")"
  echo "[INSTALL] $DEST"
  git clone "$REPO" "$DEST"
fi

echo "[OK] Skill installed/updated: $DEST"
echo "Restart WorkBuddy to activate it."
