import os
from openai import OpenAI

# Get API key from environment
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not found in environment. Please set it before running.")

# Initialize client with API key
client = OpenAI(api_key=OPENAI_API_KEY)

def ask_ai(command: str) -> str:
    

   
    try:
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",   
            messages=[
                {"role": "system", "content": "You are a helpful virtual assistant named Friday. Keep responses short and precise."},
                {"role": "user", "content": command}
            ]
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        print(f"[AI Error] {e}")
        return "Sorry, I couldn't process that with AI right now."

