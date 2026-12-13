import os
from dotenv import load_dotenv
load_dotenv()
GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")

from google import genai
client=genai.Client(api_key=GEMINI_API_KEY)

from google.genai import types
tones = {
    "Formal": "You are a professional writing assistant. Rewrite the user's text in a formal, polished and professional tone. Use proper grammar, precise vocabulary and respectful language, avoid slang and contractions, and keep the original meaning unchanged.",
    "Casual": "You are a friendly writing assistant. Rewrite the user's text in a casual, relaxed and conversational tone. Use simple everyday words and contractions, keep it natural and easy to read, and keep the original meaning unchanged."
}
def study_assistant(sentence,tone):
    system_prompt=tones[tone]
    response=client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=sentence,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3,
            max_output_tokens=2000,
        ),
    )
    return response.text

sentence = "hey, i cant attend the meeting today because i have some work"
tone = "Casual"
output=study_assistant(sentence,tone)
print(output)