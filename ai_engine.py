import os
from dotenv import load_dotenv
from groq import Groq

# Load api key from .env file
load_dotenv()

# Connect Python to Groq
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Send message to Groq and get response
def response(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role":"user",
                "content": prompt
            }
        ]
    )
    print("")
    print("ChatGPT:",response.choices[0].message.content)
