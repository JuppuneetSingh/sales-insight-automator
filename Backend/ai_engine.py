import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_summary(df):

    data = df.to_string()

    prompt = f"""
    Analyze this sales data and provide a short executive summary.

    {data}

    Include:
    - Total revenue
    - Best performing region
    - Sales trends
    """

    model = genai.GenerativeModel("gemini-pro")

    response = model.generate_content(prompt)

    return response.text