"""Step 0 sanity check: load .env, build a chat model, get one reply."""

import os
import sys

# Use the Windows certificate store instead of certifi's bundle, so HTTPS works
# behind proxies/antivirus that re-sign traffic with their own root cert.
# Must run before any HTTP client (httpx) is created.
import truststore

truststore.inject_into_ssl()

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model_name = os.getenv("MODEL")
print("model name", model_name)
provider = model_name.split(":", 1)[0]
print("provider", provider)
key_var = {
    "groq": "GROQ_API_KEY",
    "openai": "OPENAI_API_KEY",
    "anthropic": "ANTHROPIC_API_KEY",
}.get(provider)

if key_var and not os.getenv(key_var):
    sys.exit(f"{key_var} is empty. Add it to .env and run again.")

model = init_chat_model(model_name)
response = model.invoke("Say hi in exactly 5 words.")

print(f"Model:  {model_name}")
print(f"Reply:  {response.text}")
print(f"Tokens: {response.usage_metadata}")
