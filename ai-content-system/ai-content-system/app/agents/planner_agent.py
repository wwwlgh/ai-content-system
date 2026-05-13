from app.services.llm_service import ask_llm

def planner_agent(trend_result: str):
    prompt = f'''
根据热点分析：

{trend_result}

输出10个爆款选题。
'''

    return ask_llm(prompt)
