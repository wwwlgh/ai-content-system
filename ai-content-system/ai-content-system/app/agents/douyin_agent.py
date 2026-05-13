from app.services.llm_service import ask_llm

def douyin_agent(topic: str):
    prompt = f'''
为 {topic} 生成抖音短视频脚本。

输出：
1. 开头3秒钩子
2. 分镜
3. 文案
4. BGM建议
'''

    return ask_llm(prompt)
