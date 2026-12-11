"""Lesson 1.2: Messages.

A chat model doesn't take a single string. It takes a LIST OF MESSAGES, and each
message has a role:

    SystemMessage  -> instructions for how the model should behave
    HumanMessage   -> what the user says
    AIMessage      -> what the model said (the model returns one of these)
    ToolMessage    -> the result of a tool call (lesson 1.5)

The model has NO memory. To hold a conversation, you resend the whole history
on every call. Agents (Step 2) do this for you, but it helps to do it by hand once.

Docs: https://docs.langchain.com/oss/python/langchain/messages
Run:  .venv\\Scripts\\python.exe 01_foundations\\02_messages.py
"""

import os

import truststore

truststore.inject_into_ssl()  # use the Windows certificate store (corporate proxy)

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()
model = init_chat_model(os.getenv("MODEL"))

# --- 1. A system message changes the model's behaviour --------------------------
# messages = [
#     SystemMessage("You are a pirate. Answer in one short sentence."),
#     HumanMessage("What is Python?"),
# ]
# response = model.invoke(messages)
# print("1. Pirate ->", response.text)

# # --- 2. What does the model return? ---------------------------------------------
# print("\n2. The response object")
# print("   type:            ", type(response).__name__)  # AIMessage
# print("   .text:           ", response.text)  # the answer as plain text
# print("   .usage_metadata: ", response.usage_metadata)  # token counts
# print("   model name:      ", response.response_metadata.get("model_name"))

# --- 3. Shorthand: plain dicts work too -------------------------------------------
# {"role": "system" | "user" | "assistant", "content": "..."}
# response = model.invoke(
#     [
#         {"role": "system", "content": "Reply with one word only."},
#         {"role": "user", "content": "What colour is the sky on a clear day?"},
#     ]
# )
# print("\n3. Dict format ->", response.text)

# --- 4. Multi-turn conversation: YOU keep the history -----------------------------
# history = [SystemMessage("You are a friendly tutor. Keep answers under 2 sentences.")]

# for user_text in ["My name is Aritra and I'm learning LangChain.", "What's my name?"]:
#     history.append(HumanMessage(user_text))
#     reply = model.invoke(history)
#     history.append(reply)  # append the AIMessage so the model "remembers" it
#     print(f"\n4. You: {user_text}\n   AI:  {reply.text}")

# --- 5. Proof that the model itself has no memory ---------------------------------
# reply = model.invoke([HumanMessage("What's my name?")])
# print("\n5. Without histsory ->", reply.text)

# --- 6. Few-shot prompting: fake AIMessages teach the format ---------------------
few_shot = [
    SystemMessage("Classify the sentiment."),
    HumanMessage("I love this!"),
    AIMessage("POSITIVE"),
    HumanMessage("This is terrible."),
    AIMessage("NEGATIVE"),
    HumanMessage("The movie was fine, nothing special."),
]
print("\n6. Few-shot ->", model.invoke(few_shot).text)

# =================================================================================
# EXERCISES
# 1. Build a small chat loop with input(). Type "quit" to stop. Print how many
#    messages are in `history` after each turn.
# 2. Add up usage_metadata["total_tokens"] over the turns. What happens to the
#    token count as the conversation grows? (This is why agents need
#    summarisation middleware, which you'll meet in Step 4.)
# 3. Change the system message in part 4 to a strict persona, for example
#    "only answer in Hindi". Does the model follow it in every turn?
# =================================================================================
