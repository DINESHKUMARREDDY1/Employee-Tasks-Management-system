import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
api_key = os.getenv("GOOGLE_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
else:
    model = None

def suggest_task_priority(task_title, description, deadline):
    if model:
        try:
            prompt = f"Given the task title: '{task_title}', description: '{description}', and deadline: '{deadline}', suggest a priority level (LOW, MEDIUM, HIGH, URGENT). Respond with only the priority level."
            response = model.generate_content(prompt)
            priority = response.text.strip().upper()
            if priority in ['LOW', 'MEDIUM', 'HIGH', 'URGENT']:
                return priority
        except Exception as e:
            print(f"AI Error (priority): {e}")
    
    # Fallback to mock logic
    if any(word in task_title.lower() for word in ['urgent', 'fix', 'error', 'critical']):
        return 'URGENT'
    if any(word in task_title.lower() for word in ['slow', 'improve', 'update']):
        return 'MEDIUM'
    return 'LOW'

def analyze_sentiment(text):
    if model:
        try:
            prompt = f"Analyze the sentiment of this task comment: '{text}'. Respond with only one word: POSITIVE, NEGATIVE, or NEUTRAL."
            response = model.generate_content(prompt)
            sentiment = response.text.strip().upper()
            if sentiment in ['POSITIVE', 'NEGATIVE', 'NEUTRAL']:
                return sentiment
        except Exception as e:
            print(f"AI Error (sentiment): {e}")

    # Fallback mock logic
    positive_words = ['good', 'great', 'awesome', 'completed', 'success', 'happy']
    negative_words = ['bad', 'slow', 'fail', 'error', 'wrong', 'issue']
    
    text_lower = text.lower()
    pos_count = sum(word in text_lower for word in positive_words)
    neg_count = sum(word in text_lower for word in negative_words)
    
    if pos_count > neg_count:
        return 'POSITIVE'
    elif neg_count > pos_count:
        return 'NEGATIVE'
    else:
        return 'NEUTRAL'

def chat_response(user_input, context=""):
    if model:
        try:
            prompt = f"You are a helpful task management assistant. Context: {context}. User asks: {user_input}"
            response = model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            return f"Error: {e}"
    return "AI Chatbot is currently offline (API key missing). How can I help you manually?"
