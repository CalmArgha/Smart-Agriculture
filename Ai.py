import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()
HF = os.getenv("HF_TOKEN")
MODEL = "google/gemma-2-2b-it"
client = InferenceClient(model=MODEL, token=HF)

L = ['rice','wheat','maize','potato']

for crop in L:
    messages = [
        {
            "role":"system",
            "content":"Speak of ONLY facts and ways to take care of crop. Do not appreciate the user. 50-75 words. POINTWISE"
        },
        {
            "role":"user",
            "content": crop
        }
    ]

    try:
        resp = client.chat_completion(
            messages=messages,
            max_tokens=300,
            temperature=0.7,
            top_p=0.9
        )

        text = resp.choices[0].message["content"]

        with open(f"{crop}.txt", "w", encoding="utf-8") as f:
            f.write(text)

    except Exception as e:
        print(f"ERROR {e}")
