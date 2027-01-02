Finish my GitHub profile in bebo99-BA/bebo99-BA. I authorize commits and a push to main.

1. Create .github/workflows/analytics.yml with exactly the YAML below. Do not change README.md.
2. Commit and push to main. If you can only push a branch, open a pull request and merge it.
3. The workflow unpacks ahmed-github-profile.zip into assets/ and scripts/, then draws the stats card. Watch the run, fix any failure and retry.
4. Pull main and check that every local image path in README.md exists and the profile renders on GitHub.
5. Report the commit URL, run status, files changed and anything left unverified.

```yaml
name: Refresh analytics card
on:
  schedule:
    - cron: "17 3 * * *"
  workflow_dispatch:
  push:
    branches: [main]
    paths: ["scripts/analytics.py", ".github/workflows/analytics.yml", "ahmed-github-profile.zip"]
permissions:
  contents: write
concurrency:
  group: analytics
jobs:
  refresh:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Restore folders if the flat upload is still present
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          [ -f ahmed-github-profile.zip ] || exit 0
          # Never overwrites an existing file
          unzip -nq ahmed-github-profile.zip -x '.github/*'
          # Removes a loose root copy only when it is byte-identical to its restored file
          find assets scripts -type f | while read -r f; do
            b=$(basename "$f")
            if [ -f "$b" ] && cmp -s "$b" "$f"; then rm "$b"; fi
          done
          rm ahmed-github-profile.zip   # still recoverable from git history
          git add -A
          git commit -m "Restore profile folder structure"
          git push
      - name: Draw the analytics card
        run: python3 scripts/analytics.py
        env:
          GITHUB_TOKEN: ${{ github.token }}
          GH_LOGIN: ${{ github.repository_owner }}
      - name: Commit the card if it changed
        run: |
          git add assets/visuals/analytics.svg
          git diff --cached --quiet || (git commit -m "Refresh analytics card" && git push)
```
