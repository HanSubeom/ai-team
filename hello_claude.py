import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY automatically

question = input("Ask Claude: ")
response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=300,
    messages=[{"role": "user", "content": question}],
)
for block in response.content:
    if block.type == "text":
        print(block.text)