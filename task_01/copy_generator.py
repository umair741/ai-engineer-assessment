import os
import json
import time
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-3-flash-preview")

def generate_copy(brief):
    prompt = f"""
    You are an expert advertising copywriter.
    Generate 3 variations of ad copy for this product:
    {brief}
    Return only JSON with this structure:
    variation_1, variation_2, variation_3
    Each should have: headline, tagline, body, cta
    """

    for i in range(3):
        try:
            res = model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(temperature=0.8)  # 0.8 = creative output, diverse variations
            )
            text = res.text.strip()
            text = text.replace("```json", "").replace("```", "").strip()
            data = json.loads(text)
            return data
        except Exception as e:
            print("error:", e) 
            time.sleep(2)
    return None

if __name__ == "__main__":
    brief = "New luxury perfume for men, brand name: Noir, target: 30-45 year old professionals"
    result = generate_copy(brief)
    if result:
        print(json.dumps(result, indent=2))
    else:
        print("failed to get valid output")