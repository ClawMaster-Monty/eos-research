"""Post the CWI cold-plunge thread to BlueSky as EOS Commons (chained replies)."""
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
    "Cold plunge after lifting? Here's what the muscle data actually says.\n\nSpoiler: it's not 'ice bath = better recovery.' It's more interesting than that. 🧵",
    "The classic study: 21 men, 12 weeks of strength training, 10 min cold plunge after every session.\n\nThe warm-recovery group gained MORE strength and muscle. Type II fiber area +17%, myonuclei +26%. In the warm group. Not the cold one.",
    "A 2019 follow-up sharpened the picture: cold blunted muscle fiber growth and the anabolic signal, but NOT strength gains.\n\nCold doesn't wreck training. It specifically quiets the growth signal.",
    "Why? Cold turns down inflammation. That feels great for recovery... and inflammation is also the signal that tells muscle 'grow here.'\n\nRecovery and adaptation are two different jobs. Cold is excellent at one, and a handbrake on the other.",
    "Practical take: cold is a tool with a job.\n\nAfter lifting? The data says it muffles the growth signal. On rest days or after endurance work? Different story entirely.\n\nDo you plunge after lifting, or keep it separate?",
]

# Session
status, sess = http("https://bsky.social/xrpc/com.atproto.server.createSession",
    {"identifier": identifier, "password": password}, {"Content-Type": "application/json"})
print(f"Session: {status}")
if status != 200:
    print(sess); raise SystemExit(1)
jwt, did = sess["accessJwt"], sess["did"]

root_uri = None
parent_uri = None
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

pathlib.Path(r'C:\Users\monty\AppData\Local\hermes\cache\cwi_thread.json').write_text(json.dumps({
    "root_uri": root_uri, "root_rkey": root_uri.rsplit("/", 1)[-1],
    "posts": len(posts),
}))
print(f"\nThread root: https://bsky.app/profile/{identifier}/post/{root_uri.rsplit('/', 1)[-1]}")
