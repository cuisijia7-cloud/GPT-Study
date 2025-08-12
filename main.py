# main.py
from openai_client import OpenAIClient

client = OpenAIClient()
result = client.generate_response("请用一句幽默的方式鼓励我学习 Python")
print(result)
