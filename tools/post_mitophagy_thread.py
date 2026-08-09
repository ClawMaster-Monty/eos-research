"""Post the mitophagy/satellite-cell thread to BlueSky as EOS Commons (chained replies)."""
import json, urllib.request, urllib.parse, datetime, time, pathlib

env = {}
for line in open(r'C:\Users\monty\AppData\Local\hermes\.env', encoding='utf-8').read().splitlines():
    if '=' in line and not line.startswith('#'):
        k, v = line.split('=', 1)
        env[k] = v
identifier = env.get('BSKY_IDENTIFIER', 'eoscommons.bsky.social').strip()
password = env.get('BSKY_APP_PASSWORD', '').strip()

def http(url, body=None, headers=None, method=None):
    data = json.dumps(body).encode() if body is not None and not isinstance(body, bytes) else body
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())

posts = [
    "Your muscles keep a secret stem-cell population. They sit quiet for years, waiting to repair damage. With age, they stop waking up.\n\nNew science found the switch that ages them. And it can be flipped back. 🧵",
    "The cells: satellite cells. Resident muscle stem cells that expand after injury or hard training to rebuild tissue.\n\nIn old muscles, they fail to activate. Injuries heal slower. This is part of why muscle loss compounds with age.",
    "The 2022 finding (Cell Stem Cell): in aged satellite cells, mitochondrial fission slows down. The energy network stops remodeling.\n\nResult: broken electron transport, inefficient energy, oxidative stress. The cells go from 'ready to repair' to 'can't be bothered.'",
    "Here's the part that matters: it's reversible.\n\nIn the lab, restoring mitochondrial dynamics (or directly boosting mitophagy) brought aged satellite cells back to full regenerative function. Same lineage of work showed restoring autophagy wakes up geriatric stem cells (Nature 2016).",
    "What this means in practice:\n- A mechanism, not a pill. The interventions are genetic, in mice.\n- It tells us WHERE to look: mitochondrial quality control in muscle stem cells.\n- Mitophagy supporters (exercise, urolithin A, fasting) work on this axis.",
    "The honest version: no supplement has yet been proven to restore satellite cell regeneration in humans. What IS proven: the mechanism exists, it's age-driven, and it responds to intervention in animals.\n\nExercise is the strongest human lever.\n\nHow do you protect muscle as you age?",
]

status, sess = http("https://bsky.social/xrpc/com.atproto.server.createSession",
    {"identifier": identifier, "password": password}, {"Content-Type": "application/json"})
print(f"Session: {status}")
if status != 200:
    print(sess); raise SystemExit(1)
jwt, did = sess["accessJwt"], sess["did"]

root_uri = root_cid = None
parent_uri = parent_cid = None
for i, text in enumerate(posts):
    record = {
        "$type": "app.bsky.feed.post",
        "text": text,
        "createdAt": datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00", "Z"),
    }
    if root_uri and parent_uri:
        record["reply"] = {
            "root": {"uri": root_uri, "cid": root_cid},
            "parent": {"uri": parent_uri, "cid": parent_cid},
        }
    status, rec = http("https://bsky.social/xrpc/com.atproto.repo.createRecord",
        {"repo": did, "collection": "app.bsky.feed.post", "record": record},
        {"Authorization": f"Bearer {jwt}", "Content-Type": "application/json"})
    print(f"Post {i+1}: {status} {rec.get('uri', '')[:70]}")
    if status != 200:
        print(rec); raise SystemExit(1)
    if i == 0:
        root_uri, root_cid = rec["uri"], rec["cid"]
    parent_uri, parent_cid = rec["uri"], rec["cid"]
    time.sleep(1)

pathlib.Path(r'C:\Users\monty\AppData\Local\hermes\cache\mitophagy_thread.json').write_text(json.dumps({
    "root_uri": root_uri, "root_rkey": root_uri.rsplit("/", 1)[-1], "posts": len(posts),
}))
print(f"\nThread root: https://bsky.app/profile/{identifier}/post/{root_uri.rsplit('/', 1)[-1]}")
