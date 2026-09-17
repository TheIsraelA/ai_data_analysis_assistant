import os
import requests
from dotenv import load_dotenv

load_dotenv(dotenv_path='../.env')
api_key = os.getenv("OPENROUTER_API_KEY")


def ask_ai(prompt):
    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "openai/gpt-4o-mini",
            "messages": [{"role": "user", "content": prompt}]
        }
    )
    data = response.json()
    return data['choices'][0]['message']['content']


def build_context(df):
    priced = df[df['Price'] > 0].copy()
    priced['Revenue'] = priced['Quantity loaded'] * priced['Price']

    context = f"""
DATASET CONTEXT (verified from Pandas, not estimated):
- Total transactions: {len(df)}
- Date range: {df['DATE: '].min().date()} to {df['DATE: '].max().date()}
- Product: Base Oil (only product in this dataset)
- Priced transactions: {len(priced)} ({len(priced)/len(df)*100:.1f}% of total). Revenue figures below cover ONLY these.

Total revenue (priced only): {priced['Revenue'].sum()}

Revenue by off-taker (priced only):
{priced.groupby('Off-taker')['Revenue'].sum().sort_values(ascending=False).to_string()}

Revenue by destination state (priced only):
{priced.groupby('Destination state')['Revenue'].sum().sort_values(ascending=False).to_string()}

Volume by destination state (all transactions):
{df.groupby('Destination state')['Quantity loaded'].sum().sort_values(ascending=False).to_string()}

Monthly volume trend (all transactions):
{df.set_index('DATE: ').resample('ME')['Quantity loaded'].sum().to_string()}
"""
    return context


def ask_question(df, question):
    context = build_context(df)
    prompt = f"""
{context}

Using ONLY the data above, answer this question: {question}

If the data above doesn't contain enough information to answer confidently, say so explicitly rather than guessing.
"""
    return ask_ai(prompt)