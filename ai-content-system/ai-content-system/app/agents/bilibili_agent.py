from app.services.llm_service import ask_llm

def bilibili_agent(topic: str):
    prompt = f'''
围绕 {topic}

生成B站长视频结构。
'''

    return ask_llm(prompt)
