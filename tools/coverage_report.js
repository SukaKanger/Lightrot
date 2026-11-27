#!/usr/bin/env node
/*
 * 覆盖账报告生成器：tools/story_coverage.json + 正文 rpy → Markdown 清单。
 * 口径：正文非空行 = 可读文本行 + 选项行 + 关系节点选项行 + 元信息行 + 结构标记行；
 *       结构表/人物设定/变量表/结局表/自检结果属元信息，不接积木。
 */
const fs = require('fs');
const path = require('path');

const ROOT = 'L:\\AI\\FurryVN\\VN3_光蚀之处';
const COV = path.join(ROOT, 'tools', 'story_coverage.json');
const STORY = path.join(ROOT, 'game', 'vn3_story.rpy');
const OUT = path.join(ROOT, 'docs', 'reports', 'vn3_coverage_20261122.md');

const cov = JSON.parse(fs.readFileSync(COV, 'utf8'));
const rpy = fs.readFileSync(STORY, 'utf8');
const rpyLines = rpy.split(/\r?\n/);

const t = cov.totals;
const accounted = t.readableLines + t.mainOptions + t.relOptions + t.metaLines + t.markerLines;
const residual = t.bodyNonBlank - accounted;

const endings = [
  ['ch28_true', 'TRUE 真结局', 'flag_believe_fang + flag_fang_backup + flag_song_injured'],
  ['ch28_bad', 'BAD 信任代价', 'flag_believe_zhou + flag_suspect_chen'],
  ['ch28_hidden', 'HIDDEN 更深一层', 'persistent.vn3_true_seen + TRUE 全套 + 11 条 know_ 全齐（二周目限定）'],
  ['ch28_zhou', 'ZHOU 共犯线', 'commit_zhou + (flag_lin_guarantee 或 flag_zhou_takes_pc) + flag_zhou_front'],
  ['ch28_chen', 'CHEN 傻子联盟线', 'commit_chen + flag_chen_backed + flag_chen_secret + flag_victims_first + 非 flag_suspect_chen'],
  ['ch28_song', 'SONG 小说家线', 'commit_song + (item_novel_kept 或 know_novel)'],
  ['ch28_fang', 'FANG 黑客帝国线', 'commit_fang + flag_fang_backup + flag_fang_hands + 非 flag_fang_icu'],
];

let md = [];
md.push('# 《光蚀之处》正文接入覆盖账（2026-11-22）');
md.push('');
md.push(`- 主稿：\`${path.basename(cov.manuscript)}\``);
md.push(`- 正文产物：\`game/vn3_story.rpy\`（${rpyLines.length} 行）`);
md.push(`- 真源：\`project.fluff.json\` scenes/script；生成器：\`tools/import_manuscript.js\``);
md.push('');
md.push('## 一、总量对账');
md.push('');
md.push('| 口径 | 行数/块数 | 说明 |');
md.push('| --- | ---: | --- |');
md.push(`| 正文非空行（CH1 至第三部分前） | ${t.bodyNonBlank} | 主稿正文区间全部非空行 |`);
md.push(`| 可读文本行 → 积木 | ${t.readableLines} | 旁白 / 角色台词 / 记事本 / 括注 / 条件差分 / 选项后续 |`);
md.push(`| 主菜单选项 | ${t.mainOptions} | 结构表 A/B/C/D 选项 |`);
md.push(`| 关系节点选项 | ${t.relOptions} | 四选一 rel+1 |`);
md.push(`| 元信息行（地点/时间/在场人） | ${t.metaLines} | 不接台词 |`);
md.push(`| 结构标记行（选项：/关系节点） | ${t.markerLines} | 控制流标记 |`);
md.push(`|  accounted 小计 | ${accounted} | 上列五项之和 |`);
md.push(`| 未归类残差 | ${residual} | 应为 0；非 0 即有静默丢行 |`);
md.push(`| 尾部元信息行（变量表/结局表/自检） | ${t.tailMetaLines} | 识别为规则元信息，不接积木 |`);
md.push(`| 生成积木总数 | ${t.blocks} | 含菜单/标记/跳转/授予块，多于文本行属正常 |`);
md.push(`| 条件差分括注 | ${t.conditional} | 落成 if 条件块，flag 成立时显示 |`);
md.push(`| 配角旁白化 | ${t.minorSpeaker} | 非 8 主角台词，旁白保留「名字：台词」前缀 |`);
md.push(`| 登记变量 | ${cov.variables.length} | flags / items / know / rel，全部 default 0 |`);
md.push('');

md.push('## 二、44 节点核对');
md.push('');
md.push('| 节点 | 别名 label | 文本行 | 积木 | 主选项 | 关系选项 | 授予变量 | 配角行 |');
md.push('| --- | --- | ---: | ---: | ---: | ---: | --- | ---: |');
for (const n of cov.nodes) {
  md.push(`| ${n.id} | \`${n.alias}\` | ${n.bodyLines} | ${n.blocks} | ${n.mainOptions} | ${n.relOptions} | ${n.grants.join(', ') || '—'} | ${n.minorSpeakers.length} |`);
}
md.push('');

md.push('## 三、7 结局可达性');
md.push('');
md.push('判定场景：`ch_dispatch`（CH26 之后），判定顺序 HIDDEN → TRUE → BAD → ZHOU → CHEN → SONG → FANG → 中性兜底；HIDDEN 为 TRUE 超集，首支先判防死锁；`rel_*` 不参与任何结局判定。');
md.push('');
md.push('| 结局 label | 结局 | 进入条件（依变量表/结局表） |');
md.push('| --- | --- | --- |');
for (const [lbl, name, cond] of endings) {
  const present = rpy.includes(`label ${lbl}:`) ? '✔' : '✘';
  md.push(`| \`${lbl}\` | ${name} ${present} | ${cond} |`);
}
md.push('');
md.push('场景顺序：`sc-ch1` … `sc-ch28` + `sc-dispatch` 在前，`sc-splash` 置末尾且内容未改；`active_scene_id = sc-ch1`。');
md.push('');
md.push('注：个人线以承诺 `commit_*` ＋物证组合为门槛，`rel_*` 仅作计数与界面展示；无承诺且七支门控均不满足时落中性兜底尾声 `ch27_neutral`（见 5.2）。');
md.push('');

md.push('## 四、角色标签冲突改动（以收口稿为准）');
md.push('');
if (cov.characterChanges.length === 0) {
  md.push('无。');
} else {
  md.push('| 角色 id | 改动前 | 改动后 |');
  md.push('| --- | --- | --- |');
  for (const c of cov.characterChanges) {
    md.push(`| ${c.id} | ${JSON.stringify(c.before)} | ${JSON.stringify(c.after)} |`);
  }
}
md.push('');
md.push('注：周叙＝白狐、陈朗＝犬、宋辞＝灰兔、方远＝乌鸦、校长＝贺明远（狮）；林默走既有 `vn3_linmo`（玩家名/配色不动 `vn3_state.rpy`）。');
md.push('');

md.push('## 五、未接 / 降级清单');
md.push('');
md.push('### 5.1 规则性排除（非台词，不接积木）');
md.push('');
md.push(`- 结构表（第一部分）、人物与关系设定（第二部分）：${t.metaLines} 行地点/时间元信息 + 表结构本身。`);
md.push(`- 变量表 / 结局表 / 扩写自检（第三、四部分）：${t.tailMetaLines} 行，作为判定规则真源，不进正文。`);
md.push('');
md.push('### 5.2 降级处理');
md.push('');
if (cov.degraded.length === 0) {
  md.push('无。');
} else {
  md.push('| 节点 | 类型 | 说明 |');
  md.push('| --- | --- | --- |');
  for (const d of cov.degraded) md.push(`| ${d.node} | ${d.kind} | ${d.note || d.line || ''} |`);
}
md.push('');
md.push(`### 5.3 配角旁白化明细（共 ${t.minorSpeaker} 行，全文本保留，未硬塞进 8 主角）`);
md.push('');
for (const n of cov.nodes) {
  if (!n.minorSpeakers.length) continue;
  md.push(`**${n.id}**（${n.minorSpeakers.length}）：`);
  for (const line of n.minorSpeakers) md.push(`- ${line.replace(/\|/g, '\\|')}`);
  md.push('');
}

fs.writeFileSync(OUT, md.join('\n').replace(/\n+$/, '\n'), 'utf8');
console.log(JSON.stringify({ ok: true, report: OUT, residual, endings: endings.length }, null, 2));
