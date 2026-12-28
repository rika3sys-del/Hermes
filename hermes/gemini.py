"""Panggilan Gemini API untuk Hermes. Kunci dari GEMINI_API_KEY (brankas/env)."""
import json, os, urllib.request

def tanya(prompt: str, model: str = "gemini-2.5-flash") -> str:
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        return "GEMINI_API_KEY belum diatur; simpan kunci di brankas aman dulu."
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(url, data=body, headers={
        "Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    return data["candidates"][0]["content"]["parts"][0]["text"]

if __name__ == "__main__":
    print(tanya("Sapa Hermes dalam satu kalimat Bahasa Indonesia."))
