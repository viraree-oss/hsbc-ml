import os
import sys
import openai

openai.api_key = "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"

cmd = ' '.join(sys.argv[1:])
#cmd="love song"
response = openai.Completion.create(
  model="text-davinci-003",
  prompt=cmd,
  temperature=0.3,
  max_tokens=150,
  top_p=1.0,
  frequency_penalty=0.0,
  presence_penalty=0.0
)

print(response.choices[0].text)
