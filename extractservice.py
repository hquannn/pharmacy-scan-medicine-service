import pytesseract
from openai import OpenAI
import json

#pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

secretkey = 'sk-V0nOSdG2JzgEXzTUwlXLrGs2PW64UfFxSvQGlizrHskt3bhT'

client = OpenAI(
    api_key= secretkey,
    base_url="https://api.chatanywhere.tech/v1"
)

def extract_info2(text_orc):
    prompt = f"""
        Extract the following medicine information from the text: {text_orc}
        Return as valid JSON with 6 field:
        - name
        - price
        - category (try to figure out its category base on its use like: pain relief, heart, blood,...)
        - unit (only return tablet, blister pack, tube or bottle)
        - ingredients (simple string seperated by comma)
        - and a short description for its usage
        """
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system",
             "content": "You are a service that outputs ONLY raw JSON. No explanations, no markdown."},
            {"role": "user", "content": prompt}
        ]
    )
    raw_content = response.choices[0].message.content.strip()

    print("🔎 GPT raw content:", raw_content)

    try:
        return json.loads(raw_content)
    except json.JSONDecodeError:
        return {"raw": raw_content}

    #return json.load(extract_text)
