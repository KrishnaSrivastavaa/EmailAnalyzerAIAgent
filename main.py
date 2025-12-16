import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv


load_dotenv()


os.environ['OPENAI_API_KEY'] = os.getenv('OPENAI_API_KEY')
os.environ['LANGCHAIN_API_KEY'] = os.getenv('LANGCHAIN_API_KEY')

with open("user_email.txt", encoding="utf-8") as f:
    user_email = f.read()

example_email1 = """Hi,

I wanted to check if you’re available sometime this week to discuss the proposal we shared earlier.
Please let me know a time that works for you.

Thanks,
Amit"""

example_response1 = '{"intent": "meeting","urgency": "high","recommended_action": "schedule","reasoning_summary": "Email requests a meeting within a specific time window."}'

example_email2 = """ Hello,

This is a gentle reminder regarding invoice #INV-3021 sent last month.
Could you let us know when we can expect the payment?

Regards,
Finance Team"""

example_response2 = '{ "intent": "invoice", "urgency": "medium", "recommended_action": "reply", "reasoning_summary": "Invoice payment reminder requiring confirmation or response."}'

example_email3 = """Congratulations!!!

You have been selected to receive a $500 Amazon gift card.
Click the link below to claim your reward now.

Limited time offer."""

example_response3 = '{"intent": "spam","urgency": "low","recommended_action": "ignore","reasoning_summary": "Promotional message with no legitimate business intent."}'



system_prompt = f""" 
You are an email agent that analyses the email content and provides the insights based on below informations :

These are the intents you need to look for in the email : meeting,

invoice,

feedback,

follow_up,

spam.

,

These are the urgency levels : low, medium, high.

and 

These are the allowed actions : reply,
schedule,
ignore

Based on the email content, identify the intent, urgency level, and suggest an appropriate action from the allowed actions.

NOTE: You have to give the email_analysis_response in the json/dict format. Other than json no other text is required. and you are not allowed to invent the labels. Just use the labels that i have provided earlier.
"""

messages = [
    {"role": "system", "content": system_prompt},

    {"role": "user", "content":example_email1 },
    {"role": "assistant", "content": example_response1},

    {"role": "user", "content":example_email2 },
    {"role": "assistant", "content": example_response2},

    {"role": "user", "content":example_email3 },
    {"role": "assistant", "content": example_response3},

    {"role": "user", "content": user_email }
]



model = init_chat_model("gpt-4o-mini")

response = model.invoke(messages).content

print(response)
