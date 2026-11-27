# -*- coding: utf-8 -*-
import re

with open('materials/zhongpu-115-exam2.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Add CSS for section scroll margin and navigation bar
css_addition = """
    section {
      scroll-margin-top: 85px;
    }

    .tool-select.jump-select {
      background: #ffd166;
      color: #083542;
      font-weight: 800;
      border-color: #ffd166;
    }

    .tool-select.jump-select option {
      background: var(--navy-dark);
      color: white;
    }

    /* 大題快捷導覽列 */
    .section-nav-bar {
      background: white;
      border: 2px solid var(--line);
      border-radius: 16px;
      padding: 14px 18px;
      box-shadow: 0 4px 14px rgba(12, 74, 90, .06);
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .nav-bar-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
    }

    .nav-bar-title {
      font-size: 15px;
      font-weight: 800;
      color: var(--navy);
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .nav-bar-desc {
      font-size: 13px;
      color: var(--muted);
    }

    .nav-pills-wrap {
      display: flex;
      gap: 8px;
      overflow-x: auto;
      padding-bottom: 4px;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: thin;
    }

    .nav-pill {
      background: #f1f5f9;
      color: #334155;
      border: 1px solid #cbd5e1;
      border-radius: 999px;
      padding: 7px 15px;
      font-size: 14px;
      font-weight: 700;
      white-space: nowrap;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all .2s ease;
      cursor: pointer;
    }

    .nav-pill:hover {
      background: #e2e8f0;
      border-color: #94a3b8;
      transform: translateY(-1px);
    }

    .nav-pill.pill-audio {
      background: #f0fdfa;
      color: #0f766e;
      border-color: #99f6e4;
    }

    .nav-pill.pill-audio:hover {
      background: #ccfbf1;
      border-color: #2dd4bf;
    }

    .nav-pill.active {
      background: var(--navy);
      color: white;
      border-color: var(--navy);
      box-shadow: 0 2px 8px rgba(12, 74, 90, .25);
    }
"""

if '/* 大題快捷導覽列 */' not in html:
    html = html.replace('  </style>', css_addition + '  </style>')

# 2. Add jump dropdown to topbar toolbar
jump_select_html = """        <select class="tool-select jump-select" id="jumpSelect" title="快速跳至大題並發音" onchange="jumpToSection(this.value)">
          <option value="">📑 快速跳至大題...</option>
          <option value="sec-1">一、唸語詞（現場朗讀）</option>
          <option value="sec-2">二、聽寫（現場聽寫）</option>
          <option value="sec-3">三、填充（語音報讀 🔊）</option>
          <option value="sec-4">四、朗讀課文（現場朗讀）</option>
          <option value="sec-5">五、選擇題（語音報讀 🔊）</option>
          <option value="sec-6">六、閱讀理解（語音報讀 🔊）</option>
          <option value="sec-7">七、素養題（語音報讀 🔊）</option>
        </select>
"""

if 'id="jumpSelect"' not in html:
    html = html.replace(
        '<div class="toolbar">\n',
        '<div class="toolbar">\n' + jump_select_html
    )

# 3. Add section-nav-bar right after hero-card
nav_bar_html = """
    <!-- 大題快捷跳轉選單列 -->
    <nav class="section-nav-bar" aria-label="大題快速跳轉">
      <div class="nav-bar-header">
        <span class="nav-bar-title">📑 <strong>快速跳至大題：</strong></span>
        <span class="nav-bar-desc">點選大題立即平滑移動至該題，有語音之大題將自動開始語音朗讀</span>
      </div>
      <div class="nav-pills-wrap">
        <button type="button" class="nav-pill" data-sec="sec-1" onclick="jumpToSection('sec-1')">一、唸語詞</button>
        <button type="button" class="nav-pill" data-sec="sec-2" onclick="jumpToSection('sec-2')">二、聽寫</button>
        <button type="button" class="nav-pill pill-audio" data-sec="sec-3" onclick="jumpToSection('sec-3')">三、填充 🔊</button>
        <button type="button" class="nav-pill" data-sec="sec-4" onclick="jumpToSection('sec-4')">四、朗讀課文</button>
        <button type="button" class="nav-pill pill-audio" data-sec="sec-5" onclick="jumpToSection('sec-5')">五、選擇題 🔊</button>
        <button type="button" class="nav-pill pill-audio" data-sec="sec-6" onclick="jumpToSection('sec-6')">六、閱讀理解 🔊</button>
        <button type="button" class="nav-pill pill-audio" data-sec="sec-7" onclick="jumpToSection('sec-7')">七、素養題 🔊</button>
      </div>
    </nav>
"""

if 'class="section-nav-bar"' not in html:
    html = html.replace(
        '    <!-- ==================== 一、唸語詞（不提供語音） ==================== -->',
        nav_bar_html + '\n    <!-- ==================== 一、唸語詞（不提供語音） ==================== -->'
    )

# 4. Add IDs to sections
html = html.replace('<!-- ==================== 一、唸語詞（不提供語音） ==================== -->\n    <section>', '<!-- ==================== 一、唸語詞（不提供語音） ==================== -->\n    <section id="sec-1">')
html = html.replace('<!-- ==================== 二、聽寫（不提供語音） ==================== -->\n    <section>', '<!-- ==================== 二、聽寫（不提供語音） ==================== -->\n    <section id="sec-2">')
html = html.replace('<!-- ==================== 三、填充題（提供語音） ==================== -->\n    <section>', '<!-- ==================== 三、填充題（提供語音） ==================== -->\n    <section id="sec-3">')
html = html.replace('<!-- 語詞填充第二部分 -->\n    <section>', '<!-- 語詞填充第二部分 -->\n    <section id="sec-3b">')
html = html.replace('<!-- ==================== 四、朗讀課文（不提供語音） ==================== -->\n    <section>', '<!-- ==================== 四、朗讀課文（不提供語音） ==================== -->\n    <section id="sec-4">')
html = html.replace('<!-- ==================== 五、選擇題，注釋（提供語音） ==================== -->\n    <section>', '<!-- ==================== 五、選擇題，注釋（提供語音） ==================== -->\n    <section id="sec-5">')
html = html.replace('<!-- ==================== 六、閱讀理解，吃冰的滋味（提供語音） ==================== -->\n    <section>', '<!-- ==================== 六、閱讀理解，吃冰的滋味（提供語音） ==================== -->\n    <section id="sec-6">')
html = html.replace('<!-- ==================== 七、素養題（提供語音） ==================== -->\n    <section>', '<!-- ==================== 七、素養題（提供語音） ==================== -->\n    <section id="sec-7">')

# 5. Add jumpToSection function in JS
js_addition = """
    // 快速跳至大題並播放該大題語音
    function jumpToSection(secId) {
      if (!secId) return;
      const targetEl = document.getElementById(secId);
      if (!targetEl) return;

      const jumpSelect = document.getElementById('jumpSelect');
      if (jumpSelect) jumpSelect.value = secId;

      document.querySelectorAll('.nav-pill').forEach(btn => {
        btn.classList.toggle('active', btn.getAttribute('data-sec') === secId);
      });

      targetEl.scrollIntoView({ behavior: 'smooth', block: 'start' });

      // 跳到那個語音處：若該大題有說明語音按鈕，自動開始播放！
      const audioBtn = targetEl.querySelector('.listen-question');
      if (audioBtn) {
        const audioSrc = audioBtn.getAttribute('data-audio');
        const text = audioBtn.getAttribute('data-text') || audioBtn.textContent.trim();
        playAudio(audioSrc, text, audioBtn, targetEl);
      } else {
        stopAll();
        const titleEl = targetEl.querySelector('.section-title');
        const titleText = titleEl ? titleEl.textContent.trim() : '';
        updateStatus(`已跳至 ${titleText}`, '本大題為現場評量，不提供語音報讀。');
      }
    }
"""

if 'function jumpToSection(' not in html:
    html = html.replace('    // 設定語音引擎', js_addition + '\n    // 設定語音引擎')

with open('materials/zhongpu-115-exam2.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated materials/zhongpu-115-exam2.html with section navigation successfully!")
