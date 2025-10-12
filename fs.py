from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

# --- Few-shot ingredients (your content) ---
prompt_system = "You are a helpful assistant whose goal is to write short poems."
prompt = "Write a short poem about summer, based on the given examples."
examples = {
    "nature": "Birdsong fills the air,\nMountains high and valleys deep,\nNature's music sweet.",
    "winter": "Snow blankets the ground,\nSilence is the only sound,\nWinter's beauty found."
}

# Turn few-shot examples into alternating user/assistant messages
few_shots = []
for topic, poem in examples.items():
    few_shots.append({"role": "user", "content": f"Write a short poem about {topic}."})
    few_shots.append({"role": "assistant", "content": poem})

# Final message asks for "summer"
messages = (
    [{"role": "system", "content": prompt_system}]
    + few_shots
    + [{"role": "user", "content": prompt}]
)

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=messages,
    temperature=0.7,
    max_tokens=80,
)

print(response.choices[0].message.content)