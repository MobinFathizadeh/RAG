import json
import urllib.request


url = "http://localhost:11434/api/chat"


data = {
    "model": "qwen3.5:4b",
    "messages": [
        {
            "role": "user",
            "content": "سلام، خودت را معرفی کن."
        }
    ],
    "stream": False
}


request_data = json.dumps(data).encode("utf-8")

request = urllib.request.Request(
    url,
    data=request_data,
    headers={"Content-Type": "application/json"},
    method="POST"
)


with urllib.request.urlopen(request) as response:

    result = json.loads(response.read().decode("utf-8"))


print(result["message"]["content"])