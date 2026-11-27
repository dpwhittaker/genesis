"""Edit one image with a Gemini image model (used for album item 0818; see README.md). The API key is read from a file, never printed.
Usage: python3 gemini_edit.py KEYFILE MODEL IN.jpg OUT_PREFIX ASPECT "prompt"
"""
import base64, json, sys, urllib.request

keyfile, model, src, out, aspect, prompt = sys.argv[1:7]
key = open(keyfile).read().strip()
img = base64.b64encode(open(src, 'rb').read()).decode()
body = {
    "contents": [{"parts": [{"text": prompt}, {"inline_data": {"mime_type": "image/jpeg", "data": img}}]}],
    "generationConfig": {"responseModalities": ["IMAGE", "TEXT"],
                         "imageConfig": {"aspectRatio": aspect, "imageSize": "2K"}},
}
req = urllib.request.Request(
    f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
    data=json.dumps(body).encode(), headers={"x-goog-api-key": key, "Content-Type": "application/json"})
try:
    d = json.loads(urllib.request.urlopen(req, timeout=300).read())
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode()[:500]); sys.exit(1)
n = 0
for c in d.get("candidates", []):
    for p in c.get("content", {}).get("parts", []):
        if "inlineData" in p:
            ext = p["inlineData"].get("mimeType", "image/png").split("/")[-1]
            fn = f"{out}-{n}.{ext}"; open(fn, "wb").write(base64.b64decode(p["inlineData"]["data"])); print("saved", fn); n += 1
        elif "text" in p and not p.get("thought"):
            print("text:", p["text"][:300])
    print("finish:", c.get("finishReason"))
if not n:
    print(json.dumps(d)[:800])
