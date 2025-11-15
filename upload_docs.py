import google.generativeai as genai
import os
import json
from pathlib import Path

genai.configure(api_key=os.environ.get('GEMINI_API_KEY'))

docs_path = Path("resources")
docs = [
    "01-Methodology-Overview.md",
    "02-Concept-Design-Guide.md",
    "03-Additive-Programming.md",
    "04-Synchronization-Layer.md",
    "Project-Type-Patterns.md",
    "AI-Performance-Evaluation.md",
    "QUICKSTART.md"
]

uploaded = []
for doc in docs:
    print(f"Uploading {doc}...")
    file = genai.upload_file(str(docs_path / doc))
    uploaded.append({'name': doc, 'id': file.name})
    print(f"✓ {file.name}")

with open("gemini_files.json", "w") as f:
    json.dump(uploaded, f)

print(f"\n✓ Uploaded {len(uploaded)} docs (Cost: ~$0.02)")
