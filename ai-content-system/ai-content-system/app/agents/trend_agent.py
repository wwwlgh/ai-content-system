from app.services.llm_service import ask_llm

def trend_agent(topic: str):
    prompt = f'''
分析当前关于 {topic} 的热门趋势。

输出：
1. 热门角度
2. 用户关注点
3. 爆款方向
4. 情绪关键词
'''

    return ask_llm(prompt)
