#Write our Python prgroam to get response using Ollama
import json
import urllib.request
data = {
    "model":"qwen2.5:3b",
    "messages":[
        {
            "role":"user",
            "content":"Explain about Python in two sentences"
        }
    ],
    "stream":False
}
request = urllib.request.Request(
    "http://127.0.0.1:11434/api/chat",
    data = json.dumps(data).encode(),
    headers={"Content-Type":"application/json"}
)
with urllib.request.urlopen(request,timeout=120)as response:
    result = json.loads(response.read())
print(result)