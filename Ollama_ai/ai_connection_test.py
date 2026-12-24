from ollama import chat

print("Connecting to Ollama AI...")

response = chat(
    model="qwen2.5:0.5b",
    messages=[
        {
            "role": "user",
            "content": "Explain HTTP 401 error in API testing."
        }
    ]
)

print("\nAI RESPONSE:")
print(response.message.content)