import ollama

response = ollama.chat(
    model="llama3.2:1b",
    messages=[
        {
            "role": "system",
            "content": "You're a helpful assistant."
        },
        {
            "role": "user",
            "content": "Write a limerick about the Python programming language."
        }
    ]
)

print(response['message']['content'])