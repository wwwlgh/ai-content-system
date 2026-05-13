from app.services.llm_service import ask_llm

def cover_agent(topic: str):
    prompt = f'''
为 {topic}

生成封面设计方案。
'''

    return ask_llm(prompt)
