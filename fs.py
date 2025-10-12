from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

# English text to translate
text = "Hello, how are you Divyesh?"

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": f'''Translate the following English text to French: "{text}"'''},
    ],
)

print(response.choices[0].message.content)