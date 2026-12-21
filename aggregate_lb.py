#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
星轮猎手 · 持久排行榜聚合器
由 GitHub Actions 定时运行：从 ntfy 公共通道拉取近 12 小时的新成绩，
与仓库里已有的 leaderboard.json 合并、去重、按分数排序后写回。
这样成绩一旦上报，就永久固化在 Git 仓库里，不再受 ntfy 12 小时过期限制。
"""
import json, urllib.request, urllib.error, os, sys, time

TOPIC = "xl6_lb_v1_r8m4t2q9w5x3"
HOSTS = ["https://ntfy.envs.net", "https://ntfy.sh"]
LB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "leaderboard.json")
MAX_ROWS = 100


def key_of(e):
    """去重键：名字|分数|时长|击杀|时间戳（与游戏内 lbRank 一致）"""
    return "|".join([
        str(e.get("n", "")), str(e.get("s", 0)), str(e.get("d", 0)),
        str(e.get("k", 0)), str(e.get("ts", e.get("at", 0)))
    ])


def normalize(o):
    if not isinstance(o, dict) or o.get("v") != 1:
        return None
    n = str(o.get("n", "")).strip()[:12]
    s = o.get("s")
    if not n or not isinstance(s, (int, float)) or not (0 <= s <= 9999999):
        return None
    return {
        "id": str(o.get("id") or (n + "|" + str(round(s)) + "|" + str(o.get("ts", 0)))),
        "n": n,
        "s": int(s),
        "t": max(0, min(10, int(o.get("t", 0) or 0))),
        "c": max(0, min(3, int(o.get("c", 0) or 0))),
        "w": 1 if o.get("w") else 0,
        "d": max(0, int(o.get("d", 0) or 0)),
        "k": max(0, int(o.get("k", 0) or 0)),
        "ts": int(o.get("ts", 0) or 0),
    }


def fetch_host(host):
    url = f"{host}/{TOPIC}/json?poll=1&since=all"
    req = urllib.request.Request(url, headers={"User-Agent": "XL-LB-Aggregator/1.0"})
    out = []
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            for line in r.read().decode("utf-8", "replace").splitlines():
                line = line.strip()
                if not line:
                    continue
                try:
                    env = json.loads(line)
                except Exception:
                    continue
                msg = env.get("message")
                try:
                    d = json.loads(msg) if isinstance(msg, str) else msg
                except Exception:
                    continue
                rec = normalize(d)
                if rec:
                    rec["at"] = int(env.get("time", rec["ts"]) or 0)
                    out.append(rec)
    except Exception as e:
        print(f"[warn] fetch {host}: {e}")
    return out


def load_existing():
    try:
        with open(LB_FILE, encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except Exception:
        return []


def main():
    existing = load_existing()
    fresh = []
    for h in HOSTS:
        fresh.extend(fetch_host(h))
    print(f"existing={len(existing)} fresh={len(fresh)}")

    seen = set()
    merged = []
    # 新成绩优先（带实时时间戳），再补历史
    for e in fresh + existing:
        k = key_of(e)
        if k in seen:
            continue
        seen.add(k)
        merged.append(e)

    merged.sort(key=lambda x: (-int(x.get("s", 0)), int(x.get("d", 0))))
    merged = merged[:MAX_ROWS]

    with open(LB_FILE, "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False, separators=(",", ":"))
    print(f"written {len(merged)} rows -> {LB_FILE}")


if __name__ == "__main__":
    main()
