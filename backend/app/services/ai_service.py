import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_contract(contract_text):
    prompt = f"""
    Analyze the following legal contract.

    Provide:
    1. Contract Type
    2. Summary
    3. Key Risks
    4. Important Clauses
    5. Recommendations

    Contract:
    {contract_text[:15000]}
    """

    response = model.generate_content(prompt)

    return response.text


def ask_question(question, context):
    prompt = f"""
    You are an AI Legal Contract Analyzer.

    Use ONLY the contract context below to answer.

    CONTRACT CONTEXT:
    {context}

    QUESTION:
    {question}

    If the answer is not present in the context, say:
    "The requested information is not found in the uploaded contract."
    """

    response = model.generate_content(prompt)

    return response.text


def generate_report(contract_text):
    prompt = f"""
    Generate a professional legal contract report.

    Include:

    - Executive Summary
    - Contract Type
    - Key Obligations
    - Risks Identified
    - Missing Clauses
    - Recommendations
    - Overall Risk Rating (Low/Medium/High)

    Contract:
    {contract_text[:15000]}
    """

    response = model.generate_content(prompt)

    return response.text