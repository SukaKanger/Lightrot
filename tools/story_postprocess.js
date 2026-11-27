#!/usr/bin/env node
/*
 * 编译产物后处理：build/game/script.rpy → game/vn3_story.rpy（正文真源落地）
 *
 * 职责（幂等，重复运行结果一致）：
 *   1. 剔除与 game/ 既有定义重复的 define（config.name/version、分辨率、gui 字体、vn3_linmo）。
 *   2. 剔除编译器按资源表生成的 image 定义（路径前缀与工程既有图片规范不一致，且正文未引用）。
 *   3. 剔除编译器尾部自动生成的 `label start:` 块（启动序列归 game/script.rpy 所有）。
 *   4. 头部补正文变量 default（flags/items/know/rel），保证存档兼容。
 *   5. 把 game/script.rpy 骨架占位那句换成 jump ch1；其余启动序列一行不动。
 */

const fs = require('fs');
const path = require('path');

const ROOT = 'L:\\AI\\FurryVN\\VN3_光蚀之处';
const BUILT = path.join(ROOT, 'build', 'game', 'script.rpy');
const STORY = path.join(ROOT, 'game', 'vn3_story.rpy');
const LAUNCH = path.join(ROOT, 'game', 'script.rpy');
const COV = path.join(ROOT, 'tools', 'story_coverage.json');

const coverage = JSON.parse(fs.readFileSync(COV, 'utf8'));
const builtLines = fs.readFileSync(BUILT, 'utf8').split(/\r?\n/);

const dropConfig = /^define config\./;
const dropGui = /^define gui\./;
const dropLinmo = /^define vn3_linmo = Character/;
const dropImage = /^image /;

const kept = [];
let dropped = { config: 0, gui: 0, linmo: 0, image: 0, startBlock: 0 };
let startIdx = -1;

for (let i = 0; i < builtLines.length; i++) {
  const line = builtLines[i];
  if (/^label start:/.test(line)) { startIdx = i; break; }
  if (dropConfig.test(line)) { dropped.config++; continue; }
  if (dropGui.test(line)) { dropped.gui++; continue; }
  if (dropLinmo.test(line)) { dropped.linmo++; continue; }
  if (dropImage.test(line)) { dropped.image++; continue; }
  kept.push(line);
}
if (startIdx >= 0) dropped.startBlock = builtLines.length - startIdx;

// 去掉编译器头部三行注释，换成自己的横幅
while (kept.length && kept[0].startsWith('#')) kept.shift();

const defaults = [...coverage.variables]
  .sort()
  .map((v) => `default ${v} = 0`);

const banner = [
  '# ============================================================',
  '#  VN3《光蚀之处》正文（由 tools/import_manuscript.js 从收口主稿生成）',
  '#  真源：project.fluff.json 的 scenes/script；本文件为编译落地产物，勿手改。',
  `#  可读文本 ${coverage.totals.readableLines} 行 → 积木 ${coverage.totals.blocks} 块；主菜单 ${coverage.totals.mainOptions} 项，关系节点 ${coverage.totals.relOptions} 项。`,
  '# ============================================================',
  '',
  '# ---- 正文变量默认值（flags / items / know / rel）----',
  '# 注：rel_* 仅作内部计数与界面展示，不参与任何结局判定；结局门控只认 commit_* 与物证 flag/item/know。',
  ...defaults,
  '',
];

fs.writeFileSync(STORY, banner.concat(kept).join('\n').replace(/\n+$/, '\n'), 'utf8');

// ---- 接入口：只换骨架占位，其余启动序列不动 ----
let launch = fs.readFileSync(LAUNCH, 'utf8');
const placeholder = 'say vn3_linmo "雾线之后，光蚀之处。"';
if (!launch.includes(placeholder)) {
  if (!launch.includes('jump ch1')) {
    throw new Error('game/script.rpy 未找到骨架占位句，且未接 jump ch1，中止以防误改启动序列');
  }
} else {
  launch = launch.replace(
    /    # 骨架占位：正文剧本接入前的一句开场\r?\n    say vn3_linmo "雾线之后，光蚀之处。"/,
    '    # 正文入口：跳进 CH1（别名 label ch1 见 vn3_story.rpy）\n    jump ch1'
  );
  fs.writeFileSync(LAUNCH, launch, 'utf8');
}

// ============================================================
//  自动阅读模式 · UI 表面幂等回补（VN3-AUTOREAD）
//  ------------------------------------------------------------
//  背景：game/ui/vn3_*.rpy 是 FluffVN 编译产物。build_story.ps1 只 --out
//  build/game，常规正文重建不覆盖 game/ui；唯一覆盖路径是
//  fluff_verify.ps1 -Install（--install --force）。
//  本函数在每次构建第 3 步后跑一次：检测标记 / 专属文案，缺失才补回，
//  已存在则原样跳过（幂等）。逻辑真值在 game/zz_vn3_autoread.rpy，不受影响。
// ============================================================

const UI_TARGETS = [
  {
    file: path.join(ROOT, 'game', 'ui', 'vn3_preferences.rpy'),
    marker: 'VN3-AUTOREAD-MARKER',
    apply(src) {
      const anchor = 'bar value Preference("auto-forward time") style "vn3_set_bar" xsize 628\n\n                            null height 6';
      const block = [
        'bar value Preference("auto-forward time") style "vn3_set_bar" xsize 628',
        '',
        '                            # VN3-AUTOREAD-MARKER：自动阅读开关（手写增量，postprocess 幂等回补）',
        '                            textbutton ("自动阅读：开（语音结束后翻页）" if persistent.vn3_auto_read else "自动阅读：关（语音结束后翻页）"):',
        '                                style "vn3_set_btn"',
        '                                text_style "vn3_set_btn_text"',
        '                                selected persistent.vn3_auto_read',
        '                                action Function(vn3_ar_set, not persistent.vn3_auto_read)',
        '',
        '                            text "开启后自动推进对白：有语音的句子等语音播完再翻页；遇到选项 / 菜单 / 确认框会自动停下，等你选择后继续。":',
        '                                style "vn3_paper_small"',
        '                                color "#C9B68F"',
        '',
        '                            null height 6',
      ].join('\n');
      return src.replace(anchor, block);
    },
  },
  {
    file: path.join(ROOT, 'game', 'ui', 'vn3_hud.rpy'),
    marker: 'VN3-AUTOREAD-MARKER',
    apply(src) {
      // 两个模板变体（本地手改版 / 编译器基线版）的「自动」按钮写法不同，
      // 这里按「存档」按钮行做通用锚点：指示按钮插在存档按钮之前。
      const indicator = [
        '        # VN3-AUTOREAD-MARKER：自动阅读状态指示（开 / 关两态，点击同样切换）',
        '        textbutton ("阅读：开" if persistent.vn3_auto_read else "阅读：关"):',
        '            style "vn3_quick_button"',
        '            text_style "vn3_quick_button_text"',
        '            selected persistent.vn3_auto_read',
        '            action Function(vn3_ar_toggle)',
        '',
        '        textbutton "存档":',
      ].join('\n');
      return src.replace('        textbutton "存档":', indicator);
    },
  },
  {
    file: path.join(ROOT, 'game', 'ui', 'vn3_help.rpy'),
    marker: '切换自动阅读：语音结束后才翻页',
    apply(src) {
      const anchor = '                    use vn3_help_row("N", "打开观察笔记（剧情内可用）")';
      const block = anchor + '\n                    use vn3_help_row("A", "切换自动阅读：语音结束后才翻页，遇选项自动暂停")';
      return src.replace(anchor, block);
    },
  },
  {
    file: path.join(ROOT, 'game', 'ui', 'vn3_notice.rpy'),
    marker: '自动阅读：设置里可开启',
    apply(src) {
      const anchor = '- 推进：左键或空格；右键隐藏界面；滚轮上滚回溯；Esc 开系统菜单；N 开观察笔记；按住 Ctrl 快进已读文本。本版本为 Windows 桌面版，移动端操作说明暂不适用。';
      const block = anchor + '\n- 自动阅读：设置里可开启「自动阅读」，剧情内按 A 键也能切换；有语音的句子等语音播完才翻页，遇到选项、菜单或确认框会自动停下，不会替你选择，选完后继续自动推进。';
      return src.replace(anchor, block);
    },
  },
];

let uiPatch = { checked: UI_TARGETS.length, patched: 0, skipped: 0, missing: [] };

for (const t of UI_TARGETS) {
  if (!fs.existsSync(t.file)) { uiPatch.missing.push(t.file); continue; }
  let src = fs.readFileSync(t.file, 'utf8');
  if (src.includes(t.marker)) { uiPatch.skipped++; continue; }
  const next = t.apply(src);
  if (next === src) { uiPatch.missing.push(t.file + '（锚点未命中）'); continue; }
  fs.writeFileSync(t.file, next, 'utf8');
  uiPatch.patched++;
}

console.log(JSON.stringify({
  ok: true,
  story: STORY,
  storyLines: banner.length + kept.length,
  dropped,
  defaults: defaults.length,
  launchPatched: launch.includes('jump ch1'),
  uiPatch,
}, null, 2));
