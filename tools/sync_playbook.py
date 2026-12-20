#!/usr/bin/env python3
"""Keep README.md and machine/playbook.json in sync.

Usage: sync_playbook.py BEFORE_SHA AFTER_SHA [--dry-run]

If exactly one of the two files changed between the commits, ask Claude to apply the
same change to the other file, validate the result, and write it. If both changed (the
author synced them) or neither did, do nothing. Needs ANTHROPIC_API_KEY in the environment.
"""
import json, os, subprocess, sys, urllib.request

HUMAN, MACHINE = "README.md", "machine/playbook.json"
MODEL = os.environ.get("SYNC_MODEL", "claude-sonnet-5-5")

def sh(*a):
    return subprocess.run(a, capture_output=True, text=True, check=True).stdout

def main():
    before, after = sys.argv[1], sys.argv[2]
    dry = "--dry-run" in sys.argv
    if set(before) == {"0"}:  # new branch / first push
        before = sh("git", "rev-list", "--max-parents=0", after).split()[0]
    changed = set(sh("git", "diff", "--name-only", before, after).split())
    h, m = HUMAN in changed, MACHINE in changed
    if h == m:
        print("both or neither changed; nothing to do"); return
    src, dst = (HUMAN, MACHINE) if h else (MACHINE, HUMAN)
    diff = sh("git", "diff", "-U2", before, after, "--", src)
    target = open(dst).read()
    kind = "valid JSON, same keys and structure style" if dst == MACHINE else "Markdown, same section structure and tone"
    prompt = (
        f"Two files describe the same website playbook: {HUMAN} (human-readable) and {MACHINE} (machine-readable JSON).\n"
        f"{src} just changed. Here is the diff:\n\n<diff>\n{diff}\n</diff>\n\n"
        f"Here is the current {dst}:\n\n<current>\n{target}\n</current>\n\n"
        f"Apply the equivalent change to {dst}. Change only what the diff requires; keep everything else byte-for-byte. "
        f"Output must be {kind}. Return the complete updated file and nothing else: no code fences, no commentary."
    )
    if dry:
        print(f"{src} -> {dst}; prompt {len(prompt)} chars"); return
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit(f"ANTHROPIC_API_KEY is not set. {src} changed but {dst} was not updated; update it by hand.")
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=json.dumps({"model": MODEL, "max_tokens": 32000, "messages": [{"role": "user", "content": prompt}]}).encode(),
        headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    out = json.load(urllib.request.urlopen(req, timeout=900))
    text = "".join(b.get("text", "") for b in out["content"] if b["type"] == "text").strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    if out.get("stop_reason") == "max_tokens":
        sys.exit("model output was cut off; not writing")
    if dst == MACHINE:
        json.loads(text)  # must parse
    if len(text) < 0.8 * len(target):
        sys.exit("updated file is suspiciously short; not writing")
    if text == target.strip():
        print("no change needed"); return
    open(dst, "w").write(text + "\n")
    print(f"updated {dst}")

main()
