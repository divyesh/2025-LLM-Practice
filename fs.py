from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
# without system prompt
prompt = """Create engaging catchphrases for AWS services.
1. "AWS: Cloud computing, simplified."
2. "Accelerate your business with AWS."
3. "AWS: The future of cloud innovation."
"""


# Final message asks for "summer"
messages = (
    [{"role": "user", "content": prompt}]
)

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=messages,
    temperature=0.7,
    max_tokens=80,
)

print(response.choices[0].message.content)