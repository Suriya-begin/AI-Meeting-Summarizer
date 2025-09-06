import ollama
import json

# Load merged transcript
with open(r"C:\Users\suriy\Meeting Summarizer\ES2008a_merged.json") as f:
    transcript = json.load(f)

# Combine transcript
full_text = "\n".join([f"{seg['speaker']}: {seg['text']}" for seg in transcript])

# Prompt for summarization
prompt = f""" from this meeting what did you infer
"""

# Run with Ollama (llama2 model)
response = ollama.chat(model="llama2:7b", messages=[{"role": "user", "content": prompt}])
print(response["message"]["content"])
