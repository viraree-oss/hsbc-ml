import argparse
from ollama import chat
from ollama import ChatResponse

parser = argparse.ArgumentParser(description="User input string")
parser.add_argument("ask_input", type=str, help="The string to be used as input")
args = parser.parse_args()
model = "deepseek-r1:1.5b"
response: ChatResponse = chat(
        model=model, messages=[
            {
                'role': 'user',
                'content': args.ask_input,
                }
            ],
        stream=True)
# print(response.message.content)
for chunk in response:
    print(chunk['message']['content'], end='', flush=True)
print("\n")
