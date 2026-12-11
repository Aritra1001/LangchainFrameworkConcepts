import asyncio
import os

import truststore

# Use the Windows certificate store so HTTPS works behind a corporate proxy
truststore.inject_into_ssl()

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model_name = os.getenv("MODEL")
model = init_chat_model(model_name)

# 1. invoke: wait for the full answer
# response=model.invoke("What is langchain in one sentence")
# print(response.text)

# 2. stream: print tokens as they arrive
# print("\nstream -> ", end="")
# for chunk in model.stream("What is langchain in large sentence"):
#     print(chunk.text, end="", flush=True)
# print()

# 3. batch: several prompts in parallel (max 2 at a time)
# results = model.batch(
#     ["Capital of France?", "Capital of Japan?", "Capital of India?"],
#     config={"max_concurrency": 2},
# )
# print("results", results)
# for r in results:
#     print("batch ->", r.text)


# 4. ainvoke: async version, needs an async function + asyncio.run
# async def main():
#     response = await model.ainvoke("Say hello asynchronously.")
#     print("ainvoke ->", response.text)


# asyncio.run(main())
