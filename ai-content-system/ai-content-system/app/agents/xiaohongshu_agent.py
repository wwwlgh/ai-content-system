from app.services.llm_service import ask_llm

def xiaohongshu_agent(topic: str):
    prompt = f'''
围绕 {topic}

生成：
1. 标题
2. 正文
3. hashtags

风格：
小红书爆款风格
'''

    return ask_llm(prompt)
