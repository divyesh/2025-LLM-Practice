from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

system_prompt = "You are an expert copywriter specializing in cloud computing and AWS services. Your responses should demonstrate a deep understanding of AWS’s products, focus on innovation, scalability, and reliability, and create compelling, creative catchphrases that resonate with a tech-savvy audience. Always aim to highlight AWS’s strengths and competitive advantages."
prompt = "As a copywriter, create engaging and innovative catchphrases for AWS services."

messages = (
    [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt}     
    ]    
)

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=messages,
    temperature=0.7,
    max_tokens=80,
)

print(response.choices[0].message.content)