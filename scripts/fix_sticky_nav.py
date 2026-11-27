# -*- coding: utf-8 -*-
import re

with open('materials/zhongpu-115-exam2.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace CSS for section-nav-bar with topbar-nav-bar
old_css_part = """    section {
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
    }"""

new_css_part = """    section {
      scroll-margin-top: 125px;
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

    /* 固定在頂部的大題快捷跳轉導覽列 */
    .topbar-nav-bar {
      background: rgba(5, 34, 43, 0.98);
      border-top: 1px solid rgba(255, 255, 255, 0.14);
      padding: 7px 18px 9px;
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.18);
    }

    .topbar-nav-inner {
      width: min(1100px, 100%);
      margin: 0 auto;
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: nowrap;
    }

    .nav-bar-title {
      font-size: 14px;
      font-weight: 800;
      color: var(--yellow);
      white-space: nowrap;
      display: flex;
      align-items: center;
      gap: 6px;
      flex-shrink: 0;
    }

    .nav-pills-wrap {
      display: flex;
      gap: 8px;
      overflow-x: auto;
      padding: 2px 2px 4px;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: thin;
      flex: 1;
    }

    .nav-pills-wrap::-webkit-scrollbar {
      height: 4px;
    }
    .nav-pills-wrap::-webkit-scrollbar-thumb {
      background: rgba(255, 255, 255, 0.25);
      border-radius: 999px;
    }

    .nav-pill {
      background: rgba(255, 255, 255, 0.12);
      color: #e2f1f3;
      border: 1px solid rgba(255, 255, 255, 0.22);
      border-radius: 999px;
      padding: 5px 14px;
      font-size: 13.5px;
      font-weight: 700;
      white-space: nowrap;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all .2s ease;
      cursor: pointer;
    }

    .nav-pill:hover {
      background: rgba(255, 255, 255, 0.25);
      border-color: rgba(255, 255, 255, 0.45);
      color: #ffffff;
      transform: translateY(-1px);
    }

    .nav-pill.pill-audio {
      background: rgba(94, 234, 212, 0.16);
      color: #5eead4;
      border-color: rgba(94, 234, 212, 0.35);
    }

    .nav-pill.pill-audio:hover {
      background: rgba(94, 234, 212, 0.28);
      border-color: #5eead4;
      color: #ffffff;
    }

    .nav-pill.active {
      background: var(--yellow);
      color: var(--navy-dark);
      border-color: var(--yellow);
      box-shadow: 0 2px 8px rgba(255, 209, 102, 0.35);
      font-weight: 800;
    }"""

if old_css_part in html:
    html = html.replace(old_css_part, new_css_part)
else:
    print("Warning: old_css_part not found exactly, appending new CSS")
    html = html.replace('  </style>', new_css_part + '\n  </style>')

# Remove old section-nav-bar from main if present
old_nav_in_main = """    <!-- 大題快捷跳轉選單列 -->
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
    </nav>"""

if old_nav_in_main in html:
    html = html.replace(old_nav_in_main, '')

# Add topbar-nav-bar inside <header class="topbar"> right before </header>
topbar_nav_html = """    <!-- 固定在頂部的大題快速跳轉導覽列 (下滑不消失) -->
    <nav class="topbar-nav-bar" aria-label="大題快速跳轉">
      <div class="topbar-nav-inner">
        <span class="nav-bar-title">📑 快速跳至大題：</span>
        <div class="nav-pills-wrap">
          <button type="button" class="nav-pill" data-sec="sec-1" onclick="jumpToSection('sec-1')">一、唸語詞</button>
          <button type="button" class="nav-pill" data-sec="sec-2" onclick="jumpToSection('sec-2')">二、聽寫</button>
          <button type="button" class="nav-pill pill-audio" data-sec="sec-3" onclick="jumpToSection('sec-3')">三、填充 🔊</button>
          <button type="button" class="nav-pill" data-sec="sec-4" onclick="jumpToSection('sec-4')">四、朗讀課文</button>
          <button type="button" class="nav-pill pill-audio" data-sec="sec-5" onclick="jumpToSection('sec-5')">五、選擇題 🔊</button>
          <button type="button" class="nav-pill pill-audio" data-sec="sec-6" onclick="jumpToSection('sec-6')">六、閱讀理解 🔊</button>
          <button type="button" class="nav-pill pill-audio" data-sec="sec-7" onclick="jumpToSection('sec-7')">七、素養題 🔊</button>
        </div>
      </div>
    </nav>
  </header>"""

if 'class="topbar-nav-bar"' not in html:
    html = html.replace('  </header>', topbar_nav_html)

with open('materials/zhongpu-115-exam2.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated materials/zhongpu-115-exam2.html with permanent sticky navigation successfully!")
