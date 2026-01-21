#!/bin/bash

set -e

BRANCH=$(git branch --show-current)

if [ -z "$BRANCH" ]; then
  echo "❌ Not on any git branch"
  exit 1
fi

FILES=$(git status --porcelain | awk '{print $2}')

if [ -z "$FILES" ]; then
  echo "✅ No changes to commit"
  exit 0
fi

echo "🚀 Committing changes one by one on branch: $BRANCH"
echo "---------------------------------------------"

for FILE in $FILES; do
  git add "$FILE"

  MESSAGE="feat: update $(basename "$FILE")"

  if [[ "$FILE" == *.md ]]; then
    MESSAGE="docs: update $(basename "$FILE")"
  elif [[ "$FILE" == *.vue ]]; then
    MESSAGE="ui: update $(basename "$FILE") component"
  elif [[ "$FILE" == *.py ]]; then
    MESSAGE="backend: update $(basename "$FILE")"
  elif [[ "$FILE" == *.js ]]; then
    MESSAGE="frontend: update $(basename "$FILE")"
  elif [[ "$FILE" == *.json ]]; then
    MESSAGE="chore: update $(basename "$FILE")"
  fi

  echo "📦 Committing $FILE"
  git commit -m "$MESSAGE"
done

echo "⬆️ Pushing to origin/$BRANCH"
git push origin "$BRANCH"

echo "✅ All files committed and pushed successfully"
