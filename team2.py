import anthropic

client = anthropic.Anthropic()

def ask_agent(role, task):
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=800,
        system=role,
        messages=[{"role": "user", "content": task}],
    )
    for block in response.content:
        if block.type == "text":
            return block.text
    return ""

RESEARCHER = "You are a researcher. List 5 key facts about the topic as short bullet points. Answer in Korean."
WRITER = "You are a writer. Using only the given facts, write one clear paragraph for a college student. Answer in Korean."

topic = input("Topic: ")

facts = ask_agent(RESEARCHER, topic)
print("=== Researcher ===")
print(facts)

# TODO: send facts to the writer and store the result in essay
essay = ask_agent(WRITER, facts)
print("=== Writer ===")
print(essay)