from google import genai
from app.config import GEMINI_API_KEY  

client = genai.Client(api_key=GEMINI_API_KEY)  

def generate_summary(orders, inventory):
    prompt = f"""
    You are an AI operations assistant.
    Analyze the following data and generate a concise daily operations summary.

    Orders: {orders}
    Inventory: {inventory}
    """

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt
    )

    return response.text
