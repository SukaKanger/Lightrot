# -*- coding: utf-8 -*-
"""
VN3 旁白/对白判定共享规则（Python 侧审计与清单生成器复用）。

判定口径（与 tools/import_manuscript.js 内 classifySpeakerLine 一一对应）：
  一行正文只有在「句首角色名 + 以下两种明确格式之一」时才算角色台词，
  其余一律按旁白处理：
    1. 冒号格式：名字 后紧跟 全角/半角冒号；动作括注 `（…）`/`(…)` 允许夹在
       名字与冒号之间（括注是表演元数据，不是台词正文）。
    2. 引号格式：名字 后紧跟 「 ” " ' 任一开引号，台词在引号内。

为什么这样切分：
  主稿里大量第三人称叙述句以角色名开头（如「陈朗的第一句话是：…」
  「宋辞的账本一页分三栏：…」），句中靠后的冒号/引号不能作为说话人证据；
  旧解析器只看「句首出现名字 + 任意位置有冒号」就绑 speaker，把叙述句误判成台词。
  因此规则必须收紧为「名字与台词标记之间没有叙述成分」：冒号/开引号必须紧接在
  名字（或名字后的动作括注）之后，否则整行归旁白，不挂 speaker、不挂 voice。
"""
from __future__ import annotations

import re

# 角色名 → 工程角色 id（与 import_manuscript.js MAIN_SPEAKERS 保持一致）
MAIN_SPEAKERS: list[tuple[str, str]] = [
    ["林默", "ch-linmo"],
    ["周叙", "ch-ziyu"],
    ["陈朗", "ch-chenlang"],
    ["宋辞", "ch-songci"],
    ["方远", "ch-fangyuan"],
    ["林渊", "ch-linyuan"],
    ["贺明远", "ch-principal"],
    ["校长", "ch-principal"],
    ["班主任", "ch-zheng"],
    ["郑老师", "ch-zheng"],
]

# 按名字长度降序，避免「校长」「班主任」这类短前缀先于长名命中
_NAMES_SORTED = sorted(MAIN_SPEAKERS, key=lambda x: len(x[0]), reverse=True)

_PAREN_ACTION = re.compile(r"^[（(][^）)]{0,20}[）)]\s*[：:]")
_OPEN_QUOTE = set("「“\"'")
_COLON = set("：:")


def match_speaker(line: str) -> dict | None:
    """返回对白判定结果；旁白返回 None。

    返回结构: {"name": 名字, "charId": 工程角色id, "rest": 冒号/引号之后的台词}
    """
    s = (line or "").strip()
    if not s:
        return None
    for name, char_id in _NAMES_SORTED:
        if not s.startswith(name):
            continue
        rest = s[len(name):]
        # 格式 1：名字（可夹动作括注）后紧跟冒号
        if rest and rest[0] in _COLON:
            return {"name": name, "charId": char_id, "rest": rest[1:].strip()}
        if _PAREN_ACTION.match(rest):
            # 剥掉括注与冒号，剩余为台词
            after = _PAREN_ACTION.sub("", rest, count=1)
            return {"name": name, "charId": char_id, "rest": after.strip()}
        # 格式 2：名字后紧跟开引号
        if rest and rest[0] in _OPEN_QUOTE:
            return {"name": name, "charId": char_id, "rest": rest[1:].strip()}
        # 其余：名字后是叙述成分（的/动词/标点…），整行旁白
        return None
    return None


def is_dialogue(line: str) -> bool:
    return match_speaker(line) is not None
