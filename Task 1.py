from openai import OpenAI
import os

# Load knowledge base text
kb_path = os.path.join(os.path.dirname(__file__), "kb.txt")
with open(kb_path, "r", encoding="utf-8") as f:
    kb_text = f.read().strip()

API_KEY = os.environ.get("OPENAI_API_KEY")
if not API_KEY:
    raise RuntimeError("OPENAI_API_KEY not set in environment")

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=API_KEY,
)

completion = client.chat.completions.create(
  extra_body={},
  model="openai/gpt-4o-mini",
  messages=[
    {
      "role": "system",
      "content": [
        {
          "type": "text",
          "text": "Knowledge base:\n" + kb_text
        }
      ]
    },
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "What is in this image?"
        }
      ]
    }
  ]
)

print(completion.choices[0].message.content)