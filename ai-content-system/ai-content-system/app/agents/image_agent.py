from app.services.llm_service import ask_llm

def image_agent(topic: str):
    prompt = f'''
为 {topic}

生成 Midjourney / SDXL 图片 Prompt。
'''

    return ask_llm(prompt)
