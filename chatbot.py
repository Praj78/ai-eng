import anthropic
from dotenv import load_dotenv
load_dotenv()

client = anthropic.Anthropic()
def chat():
    messages = []
    total_tokens = 0
    print("Claude Chatbot ready.Type 'quit' to exist.\n")
    while True:
        user_input = input("You:").strip()
        if user_input.lower() == 'quit':
            print(f"\n total tokens used this session: {total_tokens}")
            print("Bye")
            break
        if not user_input:
            continue
        messages.append({"role":"user","content":user_input})
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            system="you are a helpfull assistant",
            messages=messages
        )
        reply = response.content[0].text
        messages.append({"role":"assistant","content":reply})
        total_tokens += response.usage.input_tokens + response.usage.output_tokens
        print(f"claude: {reply}")
        print(f"[turn {len(messages)//2} | tokens this turn: {response.usage.input_tokens + response.usage.output_tokens}]\n")
if __name__ == "__main__":
    chat()