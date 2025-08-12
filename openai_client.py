# openai_client.py

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

class OpenAIClient:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("❌ 没有找到 OPENAI_API_KEY，请检查 .env 文件")
        self.client = OpenAI(api_key=api_key)

    def generate_response(self, prompt: str, model: str = "gpt-4o-mini"):
        try:
            response = self.client.responses.create(
                model=model,
                input=prompt
            )
            return response.output[0].content[0].text
        except Exception as e:
            return f"❌ API 调用失败：{e}"
