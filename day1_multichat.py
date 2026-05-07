import anthropic
from dotenv import load_dotenv


load_dotenv()
client = anthropic.Anthropic()

messages =[]
user_inputs =[
    "my name is prajwal","what is my name","what is 15 multiplied by 4","add 100 to that answer"
]

for user_input in user_inputs:
    messages.append({"role":"user","content":user_input})
    # print(f"\n[full conversation so far:{messages}]\n")
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system="You are a helpfull assistant who answer concisely",
        messages=messages
    )
    reply = response.content[0].text
    messages.append({"role":"assistant","content":reply})

    print(f"you:{user_input}")
    print(f"claude: {reply}")
    print(f"[input tokens: {response.usage.input_tokens} | output tokens: {response.usage.output_tokens}]")
    print("----")
             



