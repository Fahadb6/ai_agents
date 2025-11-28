import os
import sys
from dotenv import load_dotenv
from openai import OpenAI

# 1. Load environment variables
load_dotenv()

# Check if API key exists
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("Error: GROQ_API_KEY not found. Please check your .env file.")
    sys.exit(1)

# 2. Initialize the Client (Pointing to Groq)
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# 3. Define the Agent's "Brain" (System Prompt + Few-Shot Examples)
# This uses the "Few-Shot Learning" technique from the GPT-3 paper.
system_instruction = """
You are an expert Customer Success AI Agent.
Your task is to analyze customer feedback and extract:
1. Sentiment (Positive, Negative, or Neutral).
2. Key Reason (Short explanation).

Here are some examples of how you should think (Few-Shot Learning):

Example 1:
Input: "The package arrived late and the box was crushed."
Output: Sentiment: Negative | Reason: Shipping delay and physical damage.

Example 2:
Input: "The screen is amazing, but the battery life is a bit short."
Output: Sentiment: Neutral | Reason: Good hardware quality but poor battery performance.

Example 3:
Input: "Customer support was super helpful and solved my issue in minutes!"
Output: Sentiment: Positive | Reason: Efficient and helpful support service.
"""

# 4. Get User Input
print("\n--- AI Sentiment Analysis Agent ---")
user_input = input("Enter customer feedback: ")

print("\n... Agent is thinking ...")

try:
    # 5. Send to the LLM
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # Using the free, fast model on Groq
        messages=[
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": f"Input: \"{user_input}\"\nOutput:"}
        ],
        temperature=0.0, # 0.0 for deterministic, logical outputs
        max_tokens=100
    )

    # 6. Display the Result
    agent_reply = response.choices[0].message.content
    print(f"\n🤖 Agent Analysis:\n{agent_reply}")

except Exception as e:
    print(f"\n❌ Error: {e}")