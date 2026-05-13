from app.services.llm_service import ask_llm

def editor_agent(script: str):
    prompt = f'''
根据以下视频脚本：

{script}

输出剪辑建议。
'''

    return ask_llm(prompt)
