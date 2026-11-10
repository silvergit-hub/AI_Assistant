import os
from dotenv import load_dotenv
from groq import Groq

# Load api key from .env file
load_dotenv()

# Connect Python to Groq
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Send message to Groq and get response

def response(prompt, base64_image):
    base_prompt = "just give answer or variant.dont need explanation."

    response = client.chat.completions.create(
        model="qwen/qwen3.8-27b",

        messages=[
            {
                "role":"user",
                "content": [
                    {
                        "type": "text",
                        "text": prompt + "\n" + base_prompt
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/png;base64,{base64_image}"
                        }
                    }
                ]
            }
        ],
        max_completion_tokens=100
    )
    print("")
    print("AI_Assistant:",response.choices[0].message.content)
    return response.choices[0].message.content