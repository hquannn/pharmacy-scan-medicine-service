import pytesseract
from openai import OpenAI
import json

#pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

secretkey = 'sk-V0nOSdG2JzgEXzTUwlXLrGs2PW64UfFxSvQGlizrHskt3bhT'

client = OpenAI(
    api_key= secretkey,
    base_url="https://api.chatanywhere.tech/v1"
)

def extract_info(text_orc):
    prompt = f"""
        Extract the following medicine information from the text:
        - medicine_name
        - price
        - category
        - unit (can only be tablet, blister pack, tube or bottle)
        Text: {text_orc}
        Return as valid JSON with 4 field:
        - name
        - price
        - categoryId just return 0db449f9-9a0a-49cf-9a11-4619c3a31688
        - medicineUnitId (if is tablet id is facfb9d8-cf12-4e2c-8ba8-a51ef5931aa1,
                          if is blister pack id is f3b501a0-901e-4789-b35a-be8cc3d11b84,
                          if is a tube id is 74fa531c-634f-4aa6-b7ca-e8f7b03a9a99,
                          if is a bottle id is c62491ef-47c6-4dad-b34b-b1442e83f742)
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
