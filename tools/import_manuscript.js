#!/usr/bin/env node
/*
 * VN3《光蚀之处》主稿 → FluffVN 工程积木 转换脚本（幂等）
 *
 * 用法：
 *   node tools/import_manuscript.js [主稿.md] [project.fluff.json]
 *
 * 职责：
 *   1. 解析收口主稿结构表 + 44 个正文节点，生成 scenes/script 积木树，写回 project.fluff.json。
 *   2. 保留 ui_theme / asset_registry / versions / content_rating 等非故事层不动。
 *   3. 输出覆盖账 JSON（tools/story_coverage.json）：可读行数 → 块数、未接/降级清单。
 *
 * 幂等：重复运行从主稿重新生成全部故事场景，旧正文场景先剔除再写入；UI 层原样保留。
 */

const fs = require('fs');
const path = require('path');

const DEFAULTS = {
  manuscript: 'C:\\Users\\Administrator\\Doubao\\chats\\2026-11-21\\new-chat\\VN3_文稿收口_20261122\\光蚀之处_交付_2026-11-22\\00_主稿_manuscript_full.md',
  project: 'L:\\AI\\FurryVN\\VN3_光蚀之处\\project.fluff.json',
  coverage: 'L:\\AI\\FurryVN\\VN3_光蚀之处\\tools\\story_coverage.json',
};

const MS = process.argv[2] || DEFAULTS.manuscript;
const PROJ = process.argv[3] || DEFAULTS.project;
const COV = process.argv[4] || DEFAULTS.coverage;

// ---------- 角色映射（稿子为准；旧种类标签冲突记录在 coverage.characterChanges） ----------
const MAIN_SPEAKERS = [
  ['林默', 'ch-linmo'],
  ['周叙', 'ch-ziyu'],
  ['陈朗', 'ch-chenlang'],
  ['宋辞', 'ch-songci'],
  ['方远', 'ch-fangyuan'],
  ['林渊', 'ch-linyuan'],
  ['贺明远', 'ch-principal'],
  ['校长', 'ch-principal'],
  ['班主任', 'ch-zheng'],
  ['郑老师', 'ch-zheng'],
];

// 结构表邻接（解析兜底用；与主稿结构表一致）
const NEXT_OVERRIDE = {
  'CH21-A': 'CH22',
  'CH21-B': 'CH22',
  'CH25-A': 'CH26',
  'CH25-B': 'CH26',
  'CH26': '__DISPATCH__',
  'CH27-TRUE': 'CH28-TRUE',
  'CH27-BAD': 'CH28-BAD',
  'CH27-HIDDEN': 'CH28-HIDDEN',
  'CH27-ZHOU': 'CH28-ZHOU',
  'CH27-CHEN': 'CH28-CHEN',
  'CH27-SONG': 'CH28-SONG',
  'CH27-FANG': 'CH28-FANG',
};

const ALIAS_PREFIX = 'ch';
const aliasOf = (nodeId) => ALIAS_PREFIX + nodeId.replace(/^CH/i, '').toLowerCase().replace(/-/g, '_');

// ---------- 读取 ----------
const raw = fs.readFileSync(MS, 'utf8');
const lines = raw.split(/\r?\n/);

// ---------- 定位章节标题 ----------
const headRe = /^(#{2,3})\s+(CH[\w-]+)(?:\s+(.*))?$/;
const heads = []; // {line, level, id, title}
lines.forEach((l, i) => {
  const m = l.match(headRe);
  if (m) heads.push({ line: i, level: m[1].length, id: m[2], title: (m[3] || '').trim() });
});

// 结构表区间：## 第一部分 → 第一个 ### CH1
const tableStart = lines.findIndex((l) => l.includes('第一部分'));
const firstBody = heads.find((h) => h.id === 'CH1');
const tableLines = lines.slice(tableStart + 1, firstBody.line);

// 否定条件（非 X / not X）是门控排除项，不得当成本节点授予位回写。
const stripNegatedTokens = (seg) => (seg || '')
  .replace(/not\s+(?:flag|item|know|commit)_[a-z0-9_]+/g, '')
  .replace(/非\s*(?:flag|item|know|commit)_[a-z0-9_]+/g, '');

// ---------- 解析结构表 ----------
// 行：CHid｜摘要｜选项描述｜flag/rel 字段｜下一节点
function parseTable() {
  const map = {};
  for (const t of tableLines) {
    if (!/^CH/.test(t.trim())) continue;
    const parts = t.split('｜').map((s) => s.trim());
    if (parts.length < 2) continue;
    const id = parts[0].trim();
    const flagField = parts[3] || '';
    const nextRaw = (parts[4] || '').replace(/（.*?）/g, '').trim();
    const nextMatch = nextRaw.match(/CH[\w-]+/);
    const next = nextMatch ? nextMatch[0] : null;

    // 选项 flag 对齐：有 A:/A→ 前缀按字母；否则按位置
    const optFlags = { A: [], B: [], C: [], D: [] };
    const branchGrants = [];
    const optTargets = { A: null, B: null, C: null, D: null };
    const nextParts = nextRaw.split(/[\/／]/).map((s) => s.trim()).filter(Boolean);
    ['A', 'B', 'C', 'D'].forEach((k, i) => { optTargets[k] = nextParts[i] || null; });

    const auto = [];
    const autoM = flagField.match(/auto[^：:]*[:：]\s*([^；;]*)/);
    if (autoM) {
      auto.push(...(stripNegatedTokens(autoM[1]).match(/(?:flag|item|know)_[a-z0-9_]+/g) || []));
    }

    const seg = stripNegatedTokens(flagField
      .replace(/auto[^：:]*[:：][^；;]*/g, '')
      .replace(/rel[^；;]*/g, ''));
    const segments = seg.split(/[；;]/).map((s) => s.trim()).filter(Boolean);
    const labeled = segments.some((s) => /^[ABCD][:：→]/.test(s));
    if (labeled) {
      for (const s of segments) {
        const lm = s.match(/^([ABCD])[:：→]\s*(.*)$/);
        if (lm) {
          optFlags[lm[1]] = (lm[2].match(/(?:flag|item|know)_[a-z0-9_]+/g) || []);
        } else {
          branchGrants.push(...(s.match(/(?:flag|item|know)_[a-z0-9_]+/g) || []));
        }
      }
    } else {
      const sub = seg.split(/[／/]/).map((s) => s.trim()).filter(Boolean);
      ['A', 'B', 'C', 'D'].forEach((k, i) => {
        if (sub[i]) optFlags[k] = (sub[i].match(/(?:flag|item|know)_[a-z0-9_]+/g) || []);
      });
      // 无选项的直通/分支节点：整行 token 记为场景授予
      if (sub.length <= 1) branchGrants.push(...(seg.match(/(?:flag|item|know)_[a-z0-9_]+/g) || []));
    }
    map[id] = { next, auto, branchGrants, optFlags, optTargets };
  }
  return map;
}

const table = parseTable();

// ---------- 解析正文节点 ----------
const tailStart = lines.findIndex((l) => /^##\s*第三部分/.test(l));
const nodes = [];
for (let i = 0; i < heads.length; i++) {
  const h = heads[i];
  if (h.id === 'CH28') continue; // 后日谈分组标题，非节点
  const nextHead = i + 1 < heads.length ? heads[i + 1].line : lines.length;
  const end = tailStart > 0 ? Math.min(nextHead, tailStart) : nextHead;
  const body = lines.slice(h.line + 1, end);
  nodes.push({ id: h.id, title: h.title, body });
}
const tailLineCount = tailStart > 0 ? lines.length - tailStart : 0;

// ---------- 积木构造 ----------
let seq = 0;
const bid = (nodeId, prefix) => `b-${nodeId.toLowerCase().replace(/-/g, '_')}-${prefix}-${++seq}`;

function narrateBlock(nodeId, text) {
  return { id: bid(nodeId, 'narr'), type: 'narrate', params: { text: cleanText(text) }, children: [], locked: false };
}
function dialogBlock(nodeId, charId, text) {
  return { id: bid(nodeId, 'dlg'), type: 'dialog', params: { character: charId, text: cleanText(text) }, children: [], locked: false };
}
function rawBlock(nodeId, prefix, text) {
  return { id: bid(nodeId, prefix), type: 'raw_script', params: { text }, children: [], locked: false };
}
function grantBlock(nodeId, varName) {
  return rawBlock(nodeId, 'grant', `$ ${varName} = 1`);
}
function jumpLabelBlock(nodeId, alias) {
  return { id: bid(nodeId, 'jump'), type: 'jump_label', params: { labelName: alias }, children: [], locked: false };
}

const coverage = {
  manuscript: MS,
  generated_at: new Date().toISOString(),
  nodes: [],
  totals: { readableLines: 0, blocks: 0, mainOptions: 0, relOptions: 0, metaLines: 0, markerLines: 0, conditional: 0, minorSpeaker: 0, tailMetaLines: tailLineCount, bodyNonBlank: 0 },
  variables: [],
  characterChanges: [],
  degraded: [],
};

const variables = new Set();
const addVar = (v) => { if (v) variables.add(v); };

// 条件括注解析：支持 not 前缀、=true/=false 后缀、「未触发」、「或」复合条件；
// 容错右括号在冒号前的写法（（若 flag_x=false）：text）。
// 返回 { expr, vars, text }；任一分支映射不出已知 token 时返回 null（整条降级，不落成旁白）。
function parseCondAnnotation(line) {
  let m = line.match(/^（若\s*(.+?)）\s*：(.*)$/);
  if (!m) m = line.match(/^（若\s*(.+?)：(.*)）$/);
  if (!m) return null;
  const condRaw = m[1].trim();
  const text = m[2].trim();
  const orParts = condRaw.split(/或/).map((s) => s.trim()).filter(Boolean);
  const exprs = [];
  const vars = [];
  const parseAtom = (atom) => {
    const a = atom.trim();
    let tm = a.match(/^not\s+((?:flag|item|know|commit)_[a-z0-9_]+)$/);
    if (tm) return { expr: `not ${tm[1]}`, v: tm[1] };
    const em = a.match(/^((?:flag|item|know|commit)_[a-z0-9_]+)\s*=\s*(true|false)$/);
    if (em) return { expr: em[2] === 'true' ? em[1] : `not ${em[1]}`, v: em[1] };
    const um = a.match(/^((?:flag|item|know|commit)_[a-z0-9_]+)\s*未触发$/);
    if (um) return { expr: `not ${um[1]}`, v: um[1] };
    tm = a.match(/^((?:flag|item|know|commit)_[a-z0-9_]+)$/);
    if (tm) return { expr: tm[1], v: tm[1] };
    return null;
  };
  for (const part of orParts) {
    const andAtoms = part.split(/且|\band\b/i).map((s) => s.trim()).filter(Boolean);
    const subExprs = [];
    for (const atom of andAtoms) {
      const pa = parseAtom(atom);
      if (!pa) return null;
      vars.push(pa.v);
      subExprs.push(pa.expr);
    }
    exprs.push(subExprs.join(' and '));
  }
  return { expr: exprs.join(' or '), vars, text };
}
const ELSE_RE = /^（否则：(.*)）$/;
const OPT_RE = /^([ABCD])\.\s*(.*)$/;
const REL_RE = /^([ABCD])\.\s*(.*?)（rel_(zhou|chen|song|fang)\+1）(?:→\s*(.*))?$/;
// 承诺/收口菜单：括注内为一枚或多枚授予 token（commit_* / flag_* / item_* / know_*），写入即置位，不写 rel
const GRANT_RE = /^([ABCD])\.\s*(.*?)（((?:flag|item|know|commit)_[a-z0-9_]+(?:\s+(?:flag|item|know|commit)_[a-z0-9_]+)*)）(?:→\s*(.*))?$/;

// 正文文本清洗：Ren'Py 对话串里 % 是格式符，字面量需写成 %%（编译器不转义 %）
const cleanText = (t) => (t || '').replace(/%/g, '%%');

// 选项后续文本拆成条件积木：纯文本走旁白；（若 cond：…）（否则：…）成对生成 if/else
function followupBlocks(nodeId, followup) {
  if (!followup) return [];
  const parts = followup.match(/（若[^）]*：[^）]*）|（若[^）]*）：[^）]*|（否则：[^）]*）/g);
  if (!parts || parts.length === 0) return [narrateBlock(nodeId, followup)];
  const blocks = [];
  for (const p of parts) {
    const c = parseCondAnnotation(p);
    const e = p.match(ELSE_RE);
    if (c) {
      c.vars.forEach(addVar);
      blocks.push(rawBlock(nodeId, 'cond', `if ${c.expr}:\n        "${cleanText(c.text)}"`));
    } else if (e) {
      const prev = blocks[blocks.length - 1];
      if (prev && prev.type === 'raw_script' && /^if /.test(prev.params.text)) {
        prev.params.text += `\nelse:\n        "${cleanText(e[1])}"`;
      } else {
        coverage.degraded.push({ node: nodeId, kind: '条件括注未识别', note: `否则括注无前序 if，未落地：${e[1]}` });
      }
    } else {
      coverage.degraded.push({ node: nodeId, kind: '条件括注未识别', note: `无法解析的条件括注：${p}` });
    }
  }
  return blocks;
}

function classifySpeaker(line) {
  for (const [name, charId] of MAIN_SPEAKERS) {
    if (line.startsWith(name)) {
      const rest = line.slice(name.length);
      const m = rest.match(/^([^：]{0,10})：(.*)$/);
      if (m) return { charId, name, action: m[1], text: m[2] };
    }
  }
  const m = line.match(/^([^：(（—#]{1,10})：(.*)$/);
  if (m) return { charId: null, name: m[1], action: '', text: m[2] };
  return null;
}

function buildNode(node) {
  const meta = table[node.id] || { next: null, auto: [], branchGrants: [], optFlags: { A: [], B: [], C: [], D: [] }, optTargets: { A: null, B: null, C: null, D: null } };
  const next = NEXT_OVERRIDE[node.id] || meta.next;
  const script = [];
  const cov = {
    id: node.id,
    alias: aliasOf(node.id),
    title: node.title,
    bodyLines: 0,
    blocks: 0,
    mainOptions: 0,
    relOptions: 0,
    grants: [],
    metaLines: [],
    conditional: [],
    minorSpeakers: [],
    followups: 0,
  };

  // 稳定入口别名
  script.push({ id: bid(node.id, 'alias'), type: 'label_mark', params: { name: cov.alias }, children: [], locked: false });

  // 仅 TRUE 结局末尾落二周目通关标记（HIDDEN 门控校验 persistent.vn3_true_seen）；
  // 其余结局不落任何 persistent 通关位。
  if (node.id === 'CH28-TRUE') {
    script.push(rawBlock(node.id, 'persist', '$ persistent.vn3_true_seen = True'));
  }

  // auto 变量授予
  for (const v of meta.auto) {
    script.push(grantBlock(node.id, v));
    cov.grants.push(v);
    addVar(v);
  }
  // 直通/分支节点整行授予（如 CH21-B 的 flag_fang_icu）
  for (const v of meta.branchGrants) {
    script.push(grantBlock(node.id, v));
    cov.grants.push(v);
    addVar(v);
  }

  let state = 'body'; // body | mainMenu | relMenu
  const mainOptions = [];
  let relOptions = [];

  for (const rawLine of node.body) {
    const line = rawLine.trim();
    if (!line) continue;

    // 元信息行
    if (/^地点：/.test(line) || /^（CH\d/.test(line)) {
      cov.metaLines.push(line);
      coverage.totals.metaLines++;
      continue;
    }
    if (line === '选项：') { state = 'mainMenu'; coverage.totals.markerLines++; continue; }
    if (/^关系节点/.test(line)) { state = 'relMenu'; coverage.totals.markerLines++; continue; }

    // 选项行（正文态下先出现 A./B. 也自动进入主菜单；CH7 无「选项：」标记）
    if (state === 'body' || state === 'mainMenu') {
      const om = line.match(OPT_RE);
      if (om) {
        if (state === 'body') state = 'mainMenu';
        const [, letter, rawText] = om;
        // 先拆 → 后续 flavor 文本；embedded 授予只从选项正文提取，
        // 不扫 → 后续条件括注里的 flag（N-1：避免后续 if/else 条件被当成选项内置位）。
        const arrow = rawText.split(/→/);
        const text = arrow[0].trim();
        const followup = (arrow[1] || '').trim();
        const embedded = (text.match(/(?:flag|item|know|commit)_[a-z0-9_]+/g) || []);
        // 显示文案剔除括注内的授予 token；flag 写入由结构表 optFlags / embedded 落选项体，不上文本。
        const cleaned = text.replace(/（(?:flag|item|know|commit)_[a-z0-9_]+）/g, '').trim();
        mainOptions.push({ letter, text: cleanText(cleaned), followup: cleanText(followup), flags: meta.optFlags[letter] || [], embedded });
        cov.mainOptions++;
        coverage.totals.mainOptions++;
        continue;
      }
    }
    if (state === 'relMenu') {
      const rm = line.match(REL_RE);
      if (rm) {
        const [, letter, desc, rel, followup] = rm;
        relOptions.push({ letter, desc: cleanText(desc), rel, followup: cleanText(followup || '') });
        cov.relOptions++;
        coverage.totals.relOptions++;
        if (followup) cov.followups++;
        continue;
      }
      // 承诺 / 收口确认选项：括注内为授予 token（commit_* 或物证 flag/item/know），不写 rel
      const gm = line.match(GRANT_RE);
      if (gm) {
        const [, letter, desc, grantsRaw, followup] = gm;
        const grants = grantsRaw.split(/\s+/).filter(Boolean);
        relOptions.push({ letter, desc: cleanText(desc), grants, followup: cleanText(followup || '') });
        cov.relOptions++;
        coverage.totals.relOptions++;
        if (followup) cov.followups++;
        continue;
      }
      // rel 段里没匹配上的行，回落正文
    }

    // 条件差分括注
    const cm = parseCondAnnotation(line);
    if (cm) {
      cm.vars.forEach(addVar);
      const bodyLine = `        "${cleanText(cm.text)}"`;
      script.push(rawBlock(node.id, 'cond', `if ${cm.expr}:\n${bodyLine}`));
      cov.conditional.push({ cond: cm.expr, text: cm.text });
      coverage.totals.conditional++;
      cov.bodyLines++;
      coverage.totals.readableLines++;
      cov.blocks++;
      continue;
    }

    // 否则括注：并入上一条 if 块，生成成对 if/else
    const em = line.match(ELSE_RE);
    if (em) {
      const prev = script[script.length - 1];
      if (prev && prev.type === 'raw_script' && /^if /.test(prev.params.text)) {
        prev.params.text += `\nelse:\n        "${cleanText(em[1])}"`;
      } else {
        coverage.degraded.push({ node: node.id, kind: '条件括注未识别', note: `否则括注无前序 if，未落地：${em[1]}` });
      }
      cov.bodyLines++;
      coverage.totals.readableLines++;
      cov.blocks++;
      continue;
    }

    // 对话
    const sp = classifySpeaker(line);
    if (sp && sp.charId) {
      const text = sp.action ? `${sp.action}：${sp.text}` : sp.text;
      script.push(dialogBlock(node.id, sp.charId, text));
      cov.bodyLines++;
      coverage.totals.readableLines++;
      cov.blocks++;
      continue;
    }
    if (sp && !sp.charId) {
      // 配角：旁白化，保留「名字：台词」前缀
      script.push(narrateBlock(node.id, `${sp.name}：${sp.text}`));
      cov.minorSpeakers.push(line);
      coverage.totals.minorSpeaker++;
      cov.bodyLines++;
      coverage.totals.readableLines++;
      cov.blocks++;
      continue;
    }

    // 条件括注兜底：未被上面分支消化的「（若…）/（否则…）」记降级，不进可见文本
    if (/^（若|^（否则/.test(line)) {
      coverage.degraded.push({ node: node.id, kind: '条件括注未识别', note: `未落地条件括注：${line}` });
      continue;
    }

    // 旁白 / 记事本 / 普通括注
    script.push(narrateBlock(node.id, line));
    cov.bodyLines++;
    coverage.totals.readableLines++;
    cov.blocks++;
  }

  // 主菜单积木
  if (mainOptions.length) {
    const menuChildren = mainOptions.map((o) => {
      const children = [];
      for (const f of o.flags) {
        children.push(grantBlock(node.id, f));
        cov.grants.push(f);
        addVar(f);
      }
      for (const f of o.embedded) {
        if (!o.flags.includes(f)) {
          children.push(grantBlock(node.id, f));
          cov.grants.push(f);
          addVar(f);
        }
      }
      children.push(...followupBlocks(node.id, o.followup));
      // 有关系节点：主选项只授予，落进关系菜单再跳转；无关系节点：选项内直接跳转
      if (!relOptions.length) {
        const target = meta.optTargets[o.letter] || next;
        if (target === '__DISPATCH__') {
          children.push(jumpLabelBlock(node.id, 'ch_dispatch'));
        } else if (target) {
          children.push(jumpLabelBlock(node.id, aliasOf(target)));
        }
      }
      return { text: o.text, children };
    });
    script.push({ id: bid(node.id, 'menu'), type: 'menu', params: { options: menuChildren }, children: [], locked: false });
    cov.blocks++;
  }

  // 关系节点菜单
  if (relOptions.length) {
    const relMenuChildren = relOptions.map((o) => {
      const children = [];
      // 承诺/收口选项：置位 commit_* 或物证 token；早期糖点选项：保留 rel 纯计数（rel 不参与结局判定）
      if (o.grants && o.grants.length) {
        for (const f of o.grants) {
          children.push(grantBlock(node.id, f));
          cov.grants.push(f);
          addVar(f);
        }
      } else {
        children.push(rawBlock(node.id, 'rel', `$ rel_${o.rel} += 1`));
        addVar(`rel_${o.rel}`);
      }
      children.push(...followupBlocks(node.id, o.followup));
      if (next === '__DISPATCH__') children.push(jumpLabelBlock(node.id, 'ch_dispatch'));
      else if (next) children.push(jumpLabelBlock(node.id, aliasOf(next)));
      return { text: o.desc, children };
    });
    script.push({ id: bid(node.id, 'relmenu'), type: 'menu', params: { options: relMenuChildren }, children: [], locked: false });
    cov.blocks++;
  }

  // 无菜单的直通节点：场景末跳转
  if (!mainOptions.length && next) {
    if (next === '__DISPATCH__') script.push(jumpLabelBlock(node.id, 'ch_dispatch'));
    else script.push(jumpLabelBlock(node.id, aliasOf(next)));
  }

  coverage.totals.blocks += cov.blocks;
  coverage.nodes.push(cov);
  return { id: `sc-${node.id.toLowerCase().replace(/-/g, '_')}`, name: `${node.id} ${node.title}`, script };
}

const storyScenes = nodes.map(buildNode);
coverage.totals.bodyNonBlank = nodes.reduce((acc, n) => acc + n.body.filter((l) => l.trim()).length, 0);

// ---------- CH27 结局判定场景 ----------
// 门控口径：docs/修复/结局门控裁决_20261125.md（冲突以裁决表为准）。
// 判定顺序：HIDDEN → TRUE → BAD → ZHOU → CHEN → SONG → FANG → 中性兜底。
// 注：HIDDEN 条件为 TRUE 超集（＋persistent.vn3_true_seen＋11 条 know），必须首支先判，
// 否则 HIDDEN 被 TRUE 截胡而死锁不可达（防 02 审查 P0-2 死锁回潮，见设计稿 0.2-6 / D.2）。
// rel_* 仅作内部计数与界面展示，本判定链彻底不读 rel；门控只认承诺 commit_* 与物证 flag/item/know。
const dispatchScript = [
  { id: 'b-dispatch-alias', type: 'label_mark', params: { name: 'ch_dispatch' }, children: [], locked: false },
  {
    id: 'b-dispatch-chain',
    type: 'raw_script',
    params: {
      text: [
        'if persistent.vn3_true_seen and flag_believe_fang and flag_fang_backup and flag_song_injured and know_scarf and know_pen and know_nose and know_abstract and know_watch and know_note and know_menu and know_novel and know_usb and know_wrist and know_edu_bureau:',
        '    jump ch27_hidden',
        'elif flag_believe_fang and flag_fang_backup and flag_song_injured:',
        '    jump ch27_true',
        'elif flag_believe_zhou and flag_suspect_chen:',
        '    jump ch27_bad',
        'elif commit_zhou and (flag_lin_guarantee or flag_zhou_takes_pc) and flag_zhou_front:',
        '    jump ch27_zhou',
        'elif commit_chen and flag_chen_backed and flag_chen_secret and flag_victims_first and not flag_suspect_chen:',
        '    jump ch27_chen',
        'elif commit_song and (item_novel_kept or know_novel):',
        '    jump ch27_song',
        'elif commit_fang and flag_fang_backup and flag_fang_hands and not flag_fang_icu:',
        '    jump ch27_fang',
        'else:',
        '    jump ch27_neutral',
      ].join('\n'),
    },
    children: [],
    locked: false,
  },
  // 中性兜底尾声：七支门控均不满足、且无任何 commit 置位时落入；不进 CH28 个人后日谈。
  {
    id: 'b-dispatch-neutral',
    type: 'raw_script',
    params: {
      text: [
        'label ch27_neutral:',
        '    "案子散场之后，林默留在原地，把记事本最后一页账记完。"',
        '    return',
      ].join('\n'),
    },
    children: [],
    locked: false,
  },
];
[
  // TRUE / BAD / HIDDEN 根分支与线索
  'flag_believe_fang', 'flag_fang_backup', 'flag_believe_zhou', 'flag_suspect_chen', 'flag_song_injured',
  'know_scarf', 'know_pen', 'know_nose', 'know_abstract', 'know_watch', 'know_note', 'know_menu',
  'know_novel', 'know_usb', 'know_wrist', 'know_edu_bureau',
  // 四条个人线承诺与物证
  'commit_zhou', 'commit_chen', 'commit_song', 'commit_fang',
  'flag_lin_guarantee', 'flag_zhou_takes_pc', 'flag_zhou_front',
  'flag_chen_backed', 'flag_chen_secret', 'flag_victims_first',
  'item_novel_kept', 'flag_fang_hands', 'flag_fang_icu',
  // rel 四枚仅保留纯计数与界面展示，不参与任何结局判定（default 兜底用）
  'rel_zhou', 'rel_chen', 'rel_song', 'rel_fang',
].forEach(addVar);

// ---------- 读工程 JSON，保留非故事层 ----------
const project = JSON.parse(fs.readFileSync(PROJ, 'utf8'));

// 角色：以稿子为准修正种类/姓名（旧标签冲突记入 characterChanges；before 取工程原始快照）
const charPatch = {
  'ch-linmo': { name: '林默', file_tag: 'vn3_linmo', tags: ['灰狼', '主角', '玩家视角', '预编译'],
    before: { name: '林默', file_tag: 'linmo', tags: ['灰狼', '主角', '转学生', '代码已定义'] } },
  'ch-ziyu': { name: '周叙', tags: ['雪豹', '学生会会长', '预编译'],
    before: { name: '周叙', file_tag: 'ziyu', tags: ['白狐', '学生会会长', '设定稿待接入'] } },
  'ch-chenlang': { name: '陈朗', tags: ['虎', '体育生', '预编译'],
    before: { name: '陈朗', file_tag: 'chenlang', tags: ['犬', '体育生', '设定稿待接入'] } },
  'ch-songci': { name: '宋辞', tags: ['黑猫', '文学社', '预编译'],
    before: { name: '宋辞', file_tag: 'songci', tags: ['灰兔', '文学社', '设定稿待接入'] } },
  'ch-fangyuan': { name: '方远', tags: ['浣熊', '技术宅', '预编译'],
    before: { name: '方远', file_tag: 'fangyuan', tags: ['乌鸦', '技术宅', '设定稿待接入'] } },
  'ch-linyuan': { name: '林渊', tags: ['灰狼', '兄长', '保安', '预编译'], before: null },
  'ch-principal': { name: '贺明远', tags: ['鹰', '校长', '反派', '设定稿待接入'],
    before: { name: '衡校长', file_tag: 'principal', tags: ['狮', '校长', '反派', '设定稿待接入'] } },
  'ch-zheng': { name: '郑老师', tags: ['绵羊', '班主任', '灰度角色', '设定稿待接入'], before: null },
};
for (const c of project.characters) {
  const p = charPatch[c.id];
  if (!p) continue;
  if (p.name) c.name = p.name;
  if (p.tags) c.tags = p.tags;
  if (p.file_tag) c.file_tag = p.file_tag;
  if (p.before) {
    coverage.characterChanges.push({ id: c.id, before: p.before, after: { name: c.name, tags: c.tags, file_tag: c.file_tag } });
  }
}

// 场景：正文场景排最前（sc-ch1 第一），sc-splash 挪到末尾且内容一字不动；退役 sc-start
const splash = (project.scenes || []).find((s) => s.id === 'sc-splash') || {
  id: 'sc-splash',
  name: '启动序列（label: splashscreen）',
  script: [{ id: 'b-splash-raw', type: 'raw_script', params: { text: 'jump splashscreen' }, children: [], locked: false }],
};
project.scenes = [...storyScenes, { id: 'sc-dispatch', name: 'CH27 结局判定', script: dispatchScript }, splash];
project.active_scene_id = 'sc-ch1';

// 数值系统：本工程正文变量走普通 Ren'Py default（见 postprocess），不注册 fluff_stats
project.stats_systems = [];

// ---------- 降级/未接清单 ----------
// 降级/未接清单：仅记差分降级；配角旁白化明细见 coverage.nodes[].minorSpeakers（报告 5.3）
// 双选 flag（A线/B线二选一）只落主 flag，备用 flag 记入降级
coverage.degraded.push({ node: 'CH22', kind: '差分降级', note: 'D 线 A/B 双标记 flag_fang_knows_brother 与 flag_vigil_fang 同时授予，未按线情境区分' });
coverage.degraded.push({ node: 'CH23', kind: '差分降级', note: 'D 线 B 线替换情境（去方远宿舍找备份）未单独标记，按主标记 flag_fang_backup + know_usb 落地' });
coverage.degraded.push({ node: 'CH24', kind: '差分降级', note: 'D 线 B 线搬机箱情境未单独标记，按 flag_fang_hands 主标记落地' });
coverage.degraded.push({ node: 'CH26', kind: '差分降级', note: 'D 线 B 线韩队技术科恢复情境未单独标记，按 know_edu_bureau 主标记落地' });
coverage.degraded.push({ node: 'CH27/CH28 四条个人线', kind: '文本缺口', note: '个人线以 commit_* 承诺＋物证组合为门槛；无承诺且七支门控均不满足时落中性兜底尾声 ch27_neutral，不进 CH28 个人后日谈' });

coverage.variables = [...variables].sort();

fs.writeFileSync(PROJ, JSON.stringify(project, null, 2), 'utf8');
fs.writeFileSync(COV, JSON.stringify(coverage, null, 2), 'utf8');

// 控制台摘要
console.log(JSON.stringify({
  ok: true,
  scenes: project.scenes.length,
  storyNodes: storyScenes.length,
  readableLines: coverage.totals.readableLines,
  blocks: coverage.totals.blocks,
  mainOptions: coverage.totals.mainOptions,
  relOptions: coverage.totals.relOptions,
  metaLines: coverage.totals.metaLines,
  conditional: coverage.totals.conditional,
  minorSpeakers: coverage.totals.minorSpeaker,
  variables: coverage.variables.length,
  coverage: COV,
}, null, 2));
