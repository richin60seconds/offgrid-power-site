import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

template = open("template.html").read()

with open("keywords.txt") as f:
    keywords = [k.strip() for k in f.readlines()]

for kw in keywords:
    prompt = f"Create a simple product guide about: {kw}. Keep it short. Include product picks, a tiny comparison section, and affiliate placeholders."

    resp = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    content = resp.choices[0].message["content"]

    filled = template.replace("{{TITLE}}", kw)\
                     .replace("{{INTRO}}", content)\
                     .replace("{{PRODUCTS}}", content)\
                     .replace("{{TABLE}}", "Table coming soon")\
                     .replace("{{WHY}}", "Reasoning coming soon")\
                     .replace("{{AFFILIATE}}", "[Your affiliate links here]")

    filename = kw.replace(" ", "-") + ".html"
    open(filename, "w").write(filled)

print("Done.")
