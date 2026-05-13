from langgraph.graph import StateGraph
from typing import TypedDict

from app.agents.trend_agent import trend_agent
from app.agents.planner_agent import planner_agent
from app.agents.xiaohongshu_agent import xiaohongshu_agent
from app.agents.douyin_agent import douyin_agent
from app.agents.bilibili_agent import bilibili_agent
from app.agents.image_agent import image_agent
from app.agents.cover_agent import cover_agent
from app.agents.editor_agent import editor_agent


class ContentState(TypedDict):
    topic: str
    trend: str
    ideas: str
    xiaohongshu: str
    douyin: str
    bilibili: str
    image_prompt: str
    cover_design: str
    editing: str


def run_trend(state):
    state["trend"] = trend_agent(state["topic"])
    return state


def run_planner(state):
    state["ideas"] = planner_agent(state["trend"])
    return state


def run_xiaohongshu(state):
    state["xiaohongshu"] = xiaohongshu_agent(state["topic"])
    return state


def run_douyin(state):
    state["douyin"] = douyin_agent(state["topic"])
    return state


def run_bilibili(state):
    state["bilibili"] = bilibili_agent(state["topic"])
    return state


def run_image(state):
    state["image_prompt"] = image_agent(state["topic"])
    return state


def run_cover(state):
    state["cover_design"] = cover_agent(state["topic"])
    return state


def run_editor(state):
    state["editing"] = editor_agent(state["douyin"])
    return state


builder = StateGraph(ContentState)

builder.add_node("trend", run_trend)
builder.add_node("planner", run_planner)
builder.add_node("xiaohongshu", run_xiaohongshu)
builder.add_node("douyin", run_douyin)
builder.add_node("bilibili", run_bilibili)
builder.add_node("image", run_image)
builder.add_node("cover", run_cover)
builder.add_node("editor", run_editor)

builder.set_entry_point("trend")

builder.add_edge("trend", "planner")
builder.add_edge("planner", "xiaohongshu")
builder.add_edge("xiaohongshu", "douyin")
builder.add_edge("douyin", "bilibili")
builder.add_edge("bilibili", "image")
builder.add_edge("image", "cover")
builder.add_edge("cover", "editor")

workflow = builder.compile()
