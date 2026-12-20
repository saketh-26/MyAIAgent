import json
import urllib.request

def ask_ai(messages,max_tokens=300):
    data = {
        "model" : "qwen2.5:3b",
        "messages":messages,
        "stream":False,
        "options":{
            "temperature":0.1,
            "num_predict":max_tokens
        }
    }
    request = urllib.request.Request(
        "http://127.0.0.1:11434/api/chat",
        data = json.dumps(data).encode('utf-8'),
        headers={"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(
            request,timeout=180,
        )as response:
            result = json.loads(response.read())
        return result["message"]["content"]
    except urllib.error.HTTPError as error:
        details = error.read().decode('utf-8')
        raise ValueError(
            f'Ollama Error {error.code}:{details}'
        )from None
messages = [
    {
        "role":"system",
        "content":"You are a helpful,concise,friendly Programming mentor."
    }
]
while True:
    question = input("You:")
    if question.lower() == "exit":
        break
    messages.append({
        "role":"user",
        "content":question
    })
    answer = ask_ai(messages)
    print("AI:",answer)
    messages.append({
        "role":"assistant",
        "content":answer
    })