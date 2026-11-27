# -*- coding: utf-8 -*-
import json
import re

html_content = r'''<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#0c4a5a">
  <meta name="description" content="嘉義縣立中埔國中 115學年度第一學期 特教班國文科第二次段考語音報讀練習：7上第三課〈吃冰的滋味〉。支援微軟真人音訊與平板語音雙引擎、題目與選項獨立點讀發音、互動點選作答。">
  <title>中埔國中 115特教國文第二次段考・語音報讀</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=LXGW+WenKai+TC&display=swap" rel="stylesheet">
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%230c4a5a'/%3E%3Cpath d='M16 29h9l12-10v26L25 35h-9z' fill='%23ffd166'/%3E%3Cpath d='M44 25c3 3 3 11 0 14M49 20c6 6 6 18 0 24' fill='none' stroke='%23fff' stroke-width='4' stroke-linecap='round'/%3E%3C/svg%3E">
  <style>
    :root {
      color-scheme: light;
      --ink: #12343b;
      --muted: #557178;
      --navy: #0c4a5a;
      --navy-dark: #083542;
      --teal: #dff5f2;
      --yellow: #ffd166;
      --yellow-dark: #9a6500;
      --card: #ffffff;
      --line: #cfe4e5;
      --shadow: 0 12px 30px rgba(12, 74, 90, .10);
      --green-bg: #f0fdf4;
      --green-border: #bbf7d0;
      --green-text: #166534;
      --correct: #10b981;
      --correct-bg: #ecfdf5;
      --primary-accent: #0f766e;
      --slate-bg: #f8fafc;
      --slate-border: #cbd5e1;
      --slate-text: #475569;
    }

    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }

    body {
      margin: 0;
      min-width: 320px;
      background: #eef8f8;
      color: var(--ink);
      font-family: "LXGW WenKai TC", "Noto Sans TC", "Microsoft JhengHei", system-ui, sans-serif;
      font-size: 18px;
      line-height: 1.65;
    }

    button, select, input { font: inherit; }
    button { cursor: pointer; -webkit-tap-highlight-color: transparent; }
    button:focus-visible, select:focus-visible {
      outline: 4px solid #f4ad38;
      outline-offset: 3px;
    }

    .topbar {
      position: sticky;
      top: 0;
      z-index: 50;
      background: rgba(8, 53, 66, .97);
      backdrop-filter: blur(8px);
      -webkit-backdrop-filter: blur(8px);
      color: white;
      box-shadow: 0 3px 16px rgba(0, 0, 0, .16);
    }

    .topbar-inner {
      width: min(1100px, 100%);
      margin: 0 auto;
      padding: 10px 18px;
      display: flex;
      gap: 12px;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
      text-decoration: none;
      color: inherit;
    }

    .brand-mark {
      width: 40px;
      height: 40px;
      display: grid;
      place-items: center;
      flex: 0 0 auto;
      border-radius: 12px;
      background: var(--yellow);
      color: var(--navy-dark);
      font-size: 22px;
    }

    .brand h1 {
      margin: 0;
      font-size: clamp(1rem, 2.5vw, 1.25rem);
      font-weight: 800;
      letter-spacing: .02em;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .toolbar {
      display: flex;
      gap: 8px;
      align-items: center;
      flex-wrap: wrap;
    }

    .tool-select, .tool-button {
      height: 38px;
      padding: 0 12px;
      border-radius: 999px;
      border: 1px solid rgba(255, 255, 255, .25);
      background: rgba(255, 255, 255, .12);
      color: white;
      font-size: 14px;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all .2s ease;
    }

    .tool-select {
      background: rgba(0, 0, 0, .25);
      padding-right: 28px;
      cursor: pointer;
    }

    .tool-select option {
      background: var(--navy-dark);
      color: white;
    }

    .tool-button:hover, .tool-select:hover {
      background: rgba(255, 255, 255, .22);
      border-color: rgba(255, 255, 255, .4);
    }

    .tool-button.active {
      background: var(--yellow);
      color: var(--navy-dark);
      border-color: var(--yellow);
    }

    main {
      width: min(940px, 100% - 32px);
      margin: 24px auto 140px;
      display: flex;
      flex-direction: column;
      gap: 32px;
    }

    .hero-card {
      background: linear-gradient(135deg, #0c4a5a 0%, #165b6e 100%);
      color: white;
      border-radius: 20px;
      padding: 26px 28px;
      box-shadow: var(--shadow);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .hero-tag {
      align-self: flex-start;
      background: rgba(255, 209, 102, .22);
      color: var(--yellow);
      border: 1px solid rgba(255, 209, 102, .4);
      padding: 4px 12px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 800;
      letter-spacing: .05em;
    }

    .hero-title {
      margin: 0;
      font-size: clamp(1.35rem, 3.2vw, 1.85rem);
      font-weight: 800;
      line-height: 1.35;
    }

    .hero-desc {
      margin: 0;
      color: #d1e8ea;
      font-size: 16px;
      line-height: 1.7;
    }

    .hero-meta {
      display: flex;
      gap: 16px;
      flex-wrap: wrap;
      margin-top: 6px;
      padding-top: 12px;
      border-top: 1px solid rgba(255, 255, 255, .15);
      font-size: 14px;
      color: #e2f1f3;
    }

    .status-panel {
      position: fixed;
      bottom: 16px;
      left: 50%;
      transform: translateX(-50%);
      width: min(940px, calc(100% - 32px));
      background: rgba(255, 255, 255, .96);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border: 2px solid var(--line);
      border-radius: 18px;
      padding: 12px 18px;
      box-shadow: 0 16px 36px rgba(12, 74, 90, .20);
      z-index: 40;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .status-label {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 14px;
      color: var(--muted);
      flex-wrap: wrap;
    }

    .status-label strong {
      color: var(--navy);
      font-weight: 800;
    }

    .status-panel audio {
      width: 100%;
      height: 36px;
      border-radius: 8px;
    }

    .progress-wrap {
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 13px;
      color: var(--muted);
    }

    .progress-wrap progress {
      flex: 1;
      height: 6px;
      border-radius: 999px;
      border: none;
      background: #e2e8f0;
      overflow: hidden;
    }

    .progress-wrap progress::-webkit-progress-bar { background: #e2e8f0; }
    .progress-wrap progress::-webkit-progress-value { background: var(--primary-accent); }
    .progress-wrap progress::-moz-progress-bar { background: var(--primary-accent); }

    /* 大題區塊標題 */
    .section-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding-bottom: 8px;
      border-bottom: 2px solid var(--line);
      flex-wrap: wrap;
    }

    .section-title {
      margin: 0;
      font-size: 1.35rem;
      font-weight: 800;
      color: var(--navy);
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .section-subtitle {
      margin: 4px 0 0;
      font-size: 15px;
      color: var(--muted);
    }

    .notice-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 5px 12px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 700;
    }

    .badge-mute {
      background: #f1f5f9;
      color: #64748b;
      border: 1px solid #cbd5e1;
    }

    .badge-audio {
      background: #ecfdf5;
      color: #065f46;
      border: 1px solid #a7f3d0;
    }

    /* 非語音大題卡片樣式 */
    .manual-card {
      background: var(--card);
      border-radius: 16px;
      padding: 22px 24px;
      border: 1px solid var(--line);
      box-shadow: 0 4px 12px rgba(12, 74, 90, .05);
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .manual-banner {
      background: #f8fafc;
      border-left: 4px solid #64748b;
      padding: 10px 14px;
      border-radius: 0 8px 8px 0;
      font-size: 15px;
      color: #475569;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    /* 語詞朗讀表格排版 */
    .word-reading-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
      gap: 12px;
    }

    .word-reading-cell {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 12px;
      padding: 10px 12px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .word-cell-title {
      font-size: 18px;
      font-weight: 800;
      color: var(--navy);
      text-align: center;
      padding-bottom: 4px;
      border-bottom: 1px dashed #cbd5e1;
    }

    .word-cell-rubric {
      display: flex;
      justify-content: space-around;
      font-size: 13px;
      color: #64748b;
    }

    .word-cell-rubric label {
      display: inline-flex;
      align-items: center;
      gap: 2px;
      cursor: pointer;
    }

    /* 聽寫空格排版 */
    .dictation-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
    }

    @media (max-width: 600px) {
      .dictation-grid { grid-template-columns: repeat(2, 1fr); }
    }

    .dictation-box {
      background: #ffffff;
      border: 2px dashed #94a3b8;
      border-radius: 12px;
      height: 80px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      position: relative;
    }

    .dictation-box .box-num {
      position: absolute;
      top: 4px;
      left: 8px;
      font-size: 12px;
      font-weight: 800;
      color: #94a3b8;
    }

    .dictation-box input {
      width: 80%;
      height: 48px;
      border: none;
      text-align: center;
      font-size: 22px;
      font-weight: 800;
      color: var(--navy);
      background: transparent;
    }

    .dictation-box input:focus {
      outline: none;
      background: #f0fdfa;
      border-radius: 6px;
    }

    /* 朗讀課文段落樣式 */
    .reading-passage-box {
      background: #f0fdfa;
      border: 1px solid #99f6e4;
      border-radius: 14px;
      padding: 18px 22px;
      font-size: 20px;
      line-height: 2.0;
      color: #0f766e;
      font-weight: 700;
    }

    .scoring-rubric-card {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 12px;
      padding: 12px 18px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 8px;
      font-size: 15px;
      color: #334155;
    }

    /* 詞語框 (Word Bank) */
    .word-bank-card {
      background: linear-gradient(180deg, #f0fdfa 0%, #e6fffa 100%);
      border: 2px solid #5eead4;
      border-radius: 16px;
      padding: 16px 20px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .word-bank-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
    }

    .word-bank-title {
      font-weight: 800;
      color: #0f766e;
      font-size: 16px;
    }

    .word-bank-grid {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }

    .word-bank-item {
      background: white;
      border: 1px solid #99f6e4;
      border-radius: 12px;
      padding: 8px 14px;
      font-size: 17px;
      font-weight: 700;
      color: #0f766e;
      box-shadow: 0 2px 6px rgba(15, 118, 110, .08);
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all .2s ease;
    }

    .word-bank-item:hover {
      background: #ccfbf1;
      transform: translateY(-2px);
      box-shadow: 0 4px 10px rgba(15, 118, 110, .15);
    }

    .word-bank-item .word-bank-letter {
      width: 24px;
      height: 24px;
      border-radius: 50%;
      background: #0f766e;
      color: white;
      display: inline-grid;
      place-items: center;
      font-size: 13px;
      font-weight: 800;
    }

    /* 題目卡片 (Question Card) */
    .question-card {
      background: var(--card);
      border-radius: 18px;
      padding: 22px 24px;
      border: 2px solid var(--line);
      box-shadow: var(--shadow);
      display: flex;
      flex-direction: column;
      gap: 14px;
      transition: border-color .3s ease, box-shadow .3s ease, transform .2s ease;
    }

    .question-card.is-playing {
      border-color: #f59e0b;
      box-shadow: 0 0 0 4px rgba(245, 158, 11, .25), var(--shadow);
      transform: scale(1.01);
    }

    .question-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      flex-wrap: wrap;
    }

    .question-number {
      font-size: 14px;
      font-weight: 800;
      color: var(--navy);
      background: var(--teal);
      padding: 4px 12px;
      border-radius: 999px;
    }

    .question-text {
      margin: 0;
      font-size: 1.15rem;
      font-weight: 700;
      line-height: 1.6;
      color: var(--ink);
    }

    .blank-pill {
      display: inline-block;
      min-width: 90px;
      padding: 2px 10px;
      border-bottom: 3px solid var(--yellow-dark);
      background: #fffbeb;
      color: var(--yellow-dark);
      font-weight: 800;
      text-align: center;
      border-radius: 4px 4px 0 0;
      transition: all .2s ease;
    }

    .blank-pill.filled {
      color: #0f766e;
      background: #ccfbf1;
      border-bottom-color: #0f766e;
    }

    .hint-card {
      background: #f0fdf4;
      border: 1px solid #bbf7d0;
      border-radius: 10px;
      padding: 6px 12px;
      font-size: 14px;
      color: #166534;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      width: fit-content;
    }

    .hint-tag {
      background: #166534;
      color: white;
      padding: 1px 6px;
      border-radius: 4px;
      font-size: 11px;
      font-weight: 800;
    }

    .listen-question {
      background: var(--navy);
      color: white;
      border: none;
      padding: 8px 16px;
      border-radius: 12px;
      font-size: 14px;
      font-weight: 800;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all .2s ease;
    }

    .listen-question:hover {
      background: var(--navy-dark);
      transform: translateY(-1px);
    }

    .listen-question.is-playing {
      background: #f59e0b;
      color: #78350f;
    }

    /* 選項清單 */
    .options-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 10px;
      margin-top: 4px;
    }

    .option-btn {
      min-height: 54px;
      background: #fdfbf7;
      border: 2px solid #e7dfd5;
      border-radius: 14px;
      padding: 10px 14px;
      text-align: left;
      font-size: 16px;
      font-weight: 700;
      color: #2d3748;
      display: flex;
      align-items: center;
      gap: 10px;
      transition: all .2s ease;
    }

    .option-btn:hover {
      background: #fff8e6;
      border-color: #f3c25b;
      transform: translateY(-2px);
    }

    .option-btn.selected {
      background: #e6fffa;
      border-color: #0f766e;
      color: #0f766e;
      box-shadow: 0 0 0 2px #0f766e;
    }

    .option-btn.is-playing {
      background: #fef3c7;
      border-color: #f59e0b;
      color: #92400e;
    }

    .option-letter {
      width: 32px;
      height: 32px;
      flex: 0 0 auto;
      border-radius: 50%;
      background: #ede6dc;
      color: #555;
      display: grid;
      place-items: center;
      font-size: 15px;
      font-weight: 800;
      transition: all .2s ease;
    }

    .option-btn.selected .option-letter {
      background: #0f766e;
      color: white;
    }

    .option-btn.is-playing .option-letter {
      background: #f59e0b;
      color: white;
    }

    /* 素養題生活海報 */
    .poster-card {
      background: #fffbeb;
      border: 2px dashed #f59e0b;
      border-radius: 16px;
      padding: 18px 22px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      box-shadow: var(--shadow);
    }

    .poster-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
    }

    .poster-title {
      margin: 0;
      font-size: 1.25rem;
      font-weight: 800;
      color: #92400e;
    }

    .poster-body {
      background: white;
      border-radius: 12px;
      padding: 14px 18px;
      border: 1px solid #fde68a;
      line-height: 1.8;
      font-size: 16px;
      color: #78350f;
    }

    .ans-tag {
      font-size: 13px;
      font-weight: 800;
      color: #047857;
      background: #d1fae5;
      border: 1px solid #6ee7b7;
      padding: 2px 8px;
      border-radius: 6px;
      display: none;
    }

    .show-answers .ans-tag {
      display: inline-block;
    }

    footer {
      text-align: center;
      padding: 20px 0;
      color: var(--muted);
      font-size: 14px;
    }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <a class="brand" href="https://ting03040929-cmyk.github.io/voice-reading-hub/index.html">
        <div class="brand-mark">🍧</div>
        <div>
          <h1>中埔國中 115特教國文第二次段考</h1>
        </div>
      </a>
      <div class="toolbar">
        <button class="tool-button active" type="button" id="engineBtnMp3" onclick="setEngine('mp3')">☁️ 微軟真人語音</button>
        <button class="tool-button" type="button" id="engineBtnNative" onclick="setEngine('native')">📱 平板原生語音</button>
        <select class="tool-select" id="speedSelect" title="語速調整" onchange="setPlaybackRate(this.value)">
          <option value="0.8">0.8x 慢速</option>
          <option value="0.9" selected>0.9x 推薦</option>
          <option value="1.0">1.0x 標準</option>
          <option value="1.2">1.2x 稍快</option>
        </select>
        <button class="tool-button" type="button" onclick="testAudio()">🔔 測聲音</button>
        <button class="tool-button" type="button" id="playQuestions">▶ 播放全部</button>
        <button class="tool-button" type="button" id="stopAudio">⏹ 停止</button>
        <button class="tool-button" type="button" id="toggleAnswers" onclick="toggleAnswers()">👁 揭曉答案</button>
      </div>
    </div>
  </header>

  <main>
    <!-- 考卷資訊卡片 -->
    <section class="hero-card">
      <span class="hero-tag">國中特教國文・第二次段考 (A卷)</span>
      <h2 class="hero-title">嘉義縣立中埔國中 115學年度第一學期 特教班國文科第二次段考</h2>
      <p class="hero-desc">單元範疇：7上第三課〈吃冰的滋味〉・全卷總分 100 分。本系統提供無障礙雙引擎點讀報讀（第一、二、四大題為現場朗讀與聽寫不提供語音，第三、五、六、七大題共 35 題皆提供微軟真人語音獨立點讀與自主作答）。</p>
      <div class="hero-meta">
        <span>📝 班級：特教班</span>
        <span>👨‍🎓 姓名：學生自主練習</span>
        <span>💯 總分：100分（語音大題 56分 ＋ 現場大題 44分）</span>
      </div>
    </section>

    <!-- 底部常駐播放面板 -->
    <div class="status-panel" id="statusPanel">
      <div class="status-label">
        <strong id="statusTitle">語音已就緒</strong>
        <span id="statusText">點選任何按鈕即可開始聽讀練習。</span>
      </div>
      <audio id="audioPlayer" controls preload="auto"></audio>
      <div class="progress-wrap">
        <progress id="progressBar" value="0" max="35"></progress>
        <span id="progressText">0 / 35 題</span>
      </div>
    </div>

    <!-- ==================== 一、唸語詞（不提供語音） ==================== -->
    <section>
      <div class="section-header">
        <div>
          <h2 class="section-title">一、唸語詞〔每格1分，共20分〕</h2>
          <p class="section-subtitle">學生現場朗讀評量・由學生逐詞唸給老師聽</p>
        </div>
        <span class="notice-badge badge-mute">⚠️ 本大題為現場朗讀評量，不提供語音報讀</span>
      </div>

      <div class="manual-card">
        <div class="manual-banner">
          <span>📋 <strong>評量說明：</strong>請學生正確唸出下列 20 個課文語詞，由教師現場勾選評分記錄。</span>
        </div>
        <div class="word-reading-grid">
          <div class="word-reading-cell">
            <span class="word-cell-title">1. 夏日</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w1"> 正確</label>
              <label><input type="radio" name="w1"> 提示</label>
              <label><input type="radio" name="w1"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">2. 享受</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w2"> 正確</label>
              <label><input type="radio" name="w2"> 提示</label>
              <label><input type="radio" name="w2"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">3. 童年</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w3"> 正確</label>
              <label><input type="radio" name="w3"> 提示</label>
              <label><input type="radio" name="w3"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">4. 富裕</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w4"> 正確</label>
              <label><input type="radio" name="w4"> 提示</label>
              <label><input type="radio" name="w4"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">5. 選擇</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w5"> 正確</label>
              <label><input type="radio" name="w5"> 提示</label>
              <label><input type="radio" name="w5"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">6. 信用</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w6"> 正確</label>
              <label><input type="radio" name="w6"> 提示</label>
              <label><input type="radio" name="w6"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">7. 便宜</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w7"> 正確</label>
              <label><input type="radio" name="w7"> 提示</label>
              <label><input type="radio" name="w7"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">8. 砂糖</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w8"> 正確</label>
              <label><input type="radio" name="w8"> 提示</label>
              <label><input type="radio" name="w8"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">9. 普遍</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w9"> 正確</label>
              <label><input type="radio" name="w9"> 提示</label>
              <label><input type="radio" name="w9"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">10. 飛快</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w10"> 正確</label>
              <label><input type="radio" name="w10"> 提示</label>
              <label><input type="radio" name="w10"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">11. 腳踏車</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w11"> 正確</label>
              <label><input type="radio" name="w11"> 提示</label>
              <label><input type="radio" name="w11"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">12. 記憶</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w12"> 正確</label>
              <label><input type="radio" name="w12"> 提示</label>
              <label><input type="radio" name="w12"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">13. 黯然失色</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w13"> 正確</label>
              <label><input type="radio" name="w13"> 提示</label>
              <label><input type="radio" name="w13"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">14. 五花八門</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w14"> 正確</label>
              <label><input type="radio" name="w14"> 提示</label>
              <label><input type="radio" name="w14"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">15. 遜色</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w15"> 正確</label>
              <label><input type="radio" name="w15"> 提示</label>
              <label><input type="radio" name="w15"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">16. 貨真價實</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w16"> 正確</label>
              <label><input type="radio" name="w16"> 提示</label>
              <label><input type="radio" name="w16"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">17. 垂涎三尺</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w17"> 正確</label>
              <label><input type="radio" name="w17"> 提示</label>
              <label><input type="radio" name="w17"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">18. 名聞遐邇</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w18"> 正確</label>
              <label><input type="radio" name="w18"> 提示</label>
              <label><input type="radio" name="w18"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">19. 俄頃</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w19"> 正確</label>
              <label><input type="radio" name="w19"> 提示</label>
              <label><input type="radio" name="w19"> 錯</label>
            </div>
          </div>
          <div class="word-reading-cell">
            <span class="word-cell-title">20. 消失殆盡</span>
            <div class="word-cell-rubric">
              <label><input type="radio" name="w20"> 正確</label>
              <label><input type="radio" name="w20"> 提示</label>
              <label><input type="radio" name="w20"> 錯</label>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ==================== 二、聽寫（不提供語音） ==================== -->
    <section>
      <div class="section-header">
        <div>
          <h2 class="section-title">二、聽寫〔每格2分，共16分〕</h2>
          <p class="section-subtitle">教師現場口述聽寫・在空格中寫出正確國字</p>
        </div>
        <span class="notice-badge badge-mute">⚠️ 本大題為現場口述測驗，不提供語音報讀</span>
      </div>

      <div class="manual-card">
        <div class="manual-banner">
          <span>👂 <strong>測驗說明：</strong>請聽老師唸語詞，在下方 8 個空格中寫出正確的國字。</span>
        </div>

        <div class="hint-card" style="width: 100%;">
          <span class="hint-tag">提示詞語框</span>
          <span>夏日、童年、享受、便宜、砂糖、記憶、選擇、飛快</span>
        </div>

        <div class="dictation-grid">
          <div class="dictation-box">
            <span class="box-num">1</span>
            <input type="text" maxlength="4" placeholder="填寫國字">
          </div>
          <div class="dictation-box">
            <span class="box-num">2</span>
            <input type="text" maxlength="4" placeholder="填寫國字">
          </div>
          <div class="dictation-box">
            <span class="box-num">3</span>
            <input type="text" maxlength="4" placeholder="填寫國字">
          </div>
          <div class="dictation-box">
            <span class="box-num">4</span>
            <input type="text" maxlength="4" placeholder="填寫國字">
          </div>
          <div class="dictation-box">
            <span class="box-num">5</span>
            <input type="text" maxlength="4" placeholder="填寫國字">
          </div>
          <div class="dictation-box">
            <span class="box-num">6</span>
            <input type="text" maxlength="4" placeholder="填寫國字">
          </div>
          <div class="dictation-box">
            <span class="box-num">7</span>
            <input type="text" maxlength="4" placeholder="填寫國字">
          </div>
          <div class="dictation-box">
            <span class="box-num">8</span>
            <input type="text" maxlength="4" placeholder="填寫國字">
          </div>
        </div>
      </div>
    </section>

    <!-- ==================== 三、填充題（提供語音） ==================== -->
    <section>
      <div class="section-header">
        <div>
          <h2 class="section-title">三、填充〔每格1分，共12分〕</h2>
          <p class="section-subtitle">第一部分：課文詞語選填（第 1 ~ 4 題）</p>
        </div>
        <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/sec-fill-a-intro.mp3" data-text="三大題第一部分，課文詞語選填。請從詞語框中選出適當的詞語，填入空格。">🔊 聽大題說明</button>
      </div>

      <!-- 詞語框 A -->
      <div class="word-bank-card">
        <div class="word-bank-head">
          <span class="word-bank-title">📦 詞語框（點選聽讀）：</span>
        </div>
        <div class="word-bank-grid">
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-xiangshou.mp3" data-text="詞語：享受">
            <span class="word-bank-letter">A</span> 享受
          </button>
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-tongnian.mp3" data-text="詞語：童年">
            <span class="word-bank-letter">B</span> 童年
          </button>
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-pianyi.mp3" data-text="詞語：便宜">
            <span class="word-bank-letter">C</span> 便宜
          </button>
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-shatang.mp3" data-text="詞語：砂糖">
            <span class="word-bank-letter">D</span> 砂糖
          </button>
        </div>
      </div>

      <!-- 第 1 題 -->
      <article class="question-card" id="q1" data-question="1" data-answer="享受">
        <div class="question-head">
          <span class="question-number">第 1 題</span>
          <span class="ans-tag" id="tag-1">參考答案：享受</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q01-question.mp3" data-text="第1題。夏日吃冰，是人生的一大空格。">🔊 聽題目</button>
        </div>
        <p class="question-text">1. 夏日吃冰，是人生的一大 <span class="blank-pill" id="ans-box-1">＿＿＿＿＿＿</span>。</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="1" data-opt="享受" data-audio="audio/zhongpu-115-exam2/fill-a-opt-a.mp3" data-text="選項A，享受"><span class="option-letter">A</span>享受</button>
          <button type="button" class="option-btn" data-qid="1" data-opt="童年" data-audio="audio/zhongpu-115-exam2/fill-a-opt-b.mp3" data-text="選項B，童年"><span class="option-letter">B</span>童年</button>
          <button type="button" class="option-btn" data-qid="1" data-opt="便宜" data-audio="audio/zhongpu-115-exam2/fill-a-opt-c.mp3" data-text="選項C，便宜"><span class="option-letter">C</span>便宜</button>
          <button type="button" class="option-btn" data-qid="1" data-opt="砂糖" data-audio="audio/zhongpu-115-exam2/fill-a-opt-d.mp3" data-text="選項D，砂糖"><span class="option-letter">D</span>砂糖</button>
        </div>
      </article>

      <!-- 第 2 題 -->
      <article class="question-card" id="q2" data-question="2" data-answer="童年">
        <div class="question-head">
          <span class="question-number">第 2 題</span>
          <span class="ans-tag" id="tag-2">參考答案：童年</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q02-question.mp3" data-text="第2題。如果空格沒有冰，生活就會黯然失色。">🔊 聽題目</button>
        </div>
        <p class="question-text">2. 如果 <span class="blank-pill" id="ans-box-2">＿＿＿＿＿＿</span> 沒有冰，生活就會黯然失色。</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="2" data-opt="享受" data-audio="audio/zhongpu-115-exam2/fill-a-opt-a.mp3" data-text="選項A，享受"><span class="option-letter">A</span>享受</button>
          <button type="button" class="option-btn" data-qid="2" data-opt="童年" data-audio="audio/zhongpu-115-exam2/fill-a-opt-b.mp3" data-text="選項B，童年"><span class="option-letter">B</span>童年</button>
          <button type="button" class="option-btn" data-qid="2" data-opt="便宜" data-audio="audio/zhongpu-115-exam2/fill-a-opt-c.mp3" data-text="選項C，便宜"><span class="option-letter">C</span>便宜</button>
          <button type="button" class="option-btn" data-qid="2" data-opt="砂糖" data-audio="audio/zhongpu-115-exam2/fill-a-opt-d.mp3" data-text="選項D，砂糖"><span class="option-letter">D</span>砂糖</button>
        </div>
      </article>

      <!-- 第 3 題 -->
      <article class="question-card" id="q3" data-question="3" data-answer="便宜">
        <div class="question-head">
          <span class="question-number">第 3 題</span>
          <span class="ans-tag" id="tag-3">參考答案：便宜</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q03-question.mp3" data-text="第3題。一枝冰棒只要一毛錢，實在有夠空格。">🔊 聽題目</button>
        </div>
        <p class="question-text">3. 一枝冰棒只要一毛錢，實在有夠 <span class="blank-pill" id="ans-box-3">＿＿＿＿＿＿</span>。</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="3" data-opt="享受" data-audio="audio/zhongpu-115-exam2/fill-a-opt-a.mp3" data-text="選項A，享受"><span class="option-letter">A</span>享受</button>
          <button type="button" class="option-btn" data-qid="3" data-opt="童年" data-audio="audio/zhongpu-115-exam2/fill-a-opt-b.mp3" data-text="選項B，童年"><span class="option-letter">B</span>童年</button>
          <button type="button" class="option-btn" data-qid="3" data-opt="便宜" data-audio="audio/zhongpu-115-exam2/fill-a-opt-c.mp3" data-text="選項C，便宜"><span class="option-letter">C</span>便宜</button>
          <button type="button" class="option-btn" data-qid="3" data-opt="砂糖" data-audio="audio/zhongpu-115-exam2/fill-a-opt-d.mp3" data-text="選項D，砂糖"><span class="option-letter">D</span>砂糖</button>
        </div>
      </article>

      <!-- 第 4 題 -->
      <article class="question-card" id="q4" data-question="4" data-answer="砂糖">
        <div class="question-head">
          <span class="question-number">第 4 題</span>
          <span class="ans-tag" id="tag-4">參考答案：砂糖</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q04-question.mp3" data-text="第4題。糖廠的冰棒使用空格，不含糖精，乾淨又衛生。">🔊 聽題目</button>
        </div>
        <p class="question-text">4. 糖廠的冰棒使用 <span class="blank-pill" id="ans-box-4">＿＿＿＿＿＿</span>，不含糖精，乾淨又衛生。</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="4" data-opt="享受" data-audio="audio/zhongpu-115-exam2/fill-a-opt-a.mp3" data-text="選項A，享受"><span class="option-letter">A</span>享受</button>
          <button type="button" class="option-btn" data-qid="4" data-opt="童年" data-audio="audio/zhongpu-115-exam2/fill-a-opt-b.mp3" data-text="選項B，童年"><span class="option-letter">B</span>童年</button>
          <button type="button" class="option-btn" data-qid="4" data-opt="便宜" data-audio="audio/zhongpu-115-exam2/fill-a-opt-c.mp3" data-text="選項C，便宜"><span class="option-letter">C</span>便宜</button>
          <button type="button" class="option-btn" data-qid="4" data-opt="砂糖" data-audio="audio/zhongpu-115-exam2/fill-a-opt-d.mp3" data-text="選項D，砂糖"><span class="option-letter">D</span>砂糖</button>
        </div>
      </article>
    </section>

    <!-- 語詞填充第二部分 -->
    <section>
      <div class="section-header">
        <div>
          <h2 class="section-title">語詞填充（第 5 ~ 12 題）</h2>
          <p class="section-subtitle">第二部分：請從下面的語詞中選出適當的答案填入空格</p>
        </div>
        <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/sec-fill-b-intro.mp3" data-text="三大題第二部分，語詞填充。請從下面的語詞中選出適當的答案填入空格。">🔊 聽大題說明</button>
      </div>

      <!-- 詞語框 B -->
      <div class="word-bank-card">
        <div class="word-bank-head">
          <span class="word-bank-title">📦 語詞框（點選聽讀）：</span>
        </div>
        <div class="word-bank-grid">
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-anranshise.mp3" data-text="語詞：黯然失色">
            <span class="word-bank-letter">A</span> 黯然失色
          </button>
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-wuhuabamen.mp3" data-text="語詞：五花八門">
            <span class="word-bank-letter">B</span> 五花八門
          </button>
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-xunse.mp3" data-text="語詞：遜色">
            <span class="word-bank-letter">C</span> 遜色
          </button>
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-huozhenjiaoshi.mp3" data-text="語詞：貨真價實">
            <span class="word-bank-letter">D</span> 貨真價實
          </button>
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-chuixiansanchi.mp3" data-text="語詞：垂涎三尺">
            <span class="word-bank-letter">E</span> 垂涎三尺
          </button>
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-mingwenxiaer.mp3" data-text="語詞：名聞遐邇">
            <span class="word-bank-letter">F</span> 名聞遐邇
          </button>
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-eqing.mp3" data-text="語詞：俄頃">
            <span class="word-bank-letter">G</span> 俄頃
          </button>
          <button type="button" class="word-bank-item" data-audio="audio/zhongpu-115-exam2/word-xiaoshidaijin.mp3" data-text="語詞：消失殆盡">
            <span class="word-bank-letter">H</span> 消失殆盡
          </button>
        </div>
      </div>

      <!-- 第 5 題 -->
      <article class="question-card" id="q5" data-question="5" data-answer="五花八門">
        <div class="question-head">
          <span class="question-number">第 5 題</span>
          <span class="ans-tag" id="tag-5">參考答案：五花八門</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q05-question.mp3" data-text="第5題。夜市裡的小吃空格，有雞排、珍珠奶茶，還有烤玉米。提示：種類很多、各式各樣。">🔊 聽題目</button>
        </div>
        <p class="question-text">5. 夜市裡的小吃 <span class="blank-pill" id="ans-box-5">＿＿＿＿＿＿</span>，有雞排、珍珠奶茶，還有烤玉米。</p>
        <div class="hint-card"><span class="hint-tag">提示</span> 種類很多、各式各樣</div>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="5" data-opt="黯然失色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-a.mp3" data-text="選項A，黯然失色"><span class="option-letter">A</span>黯然失色</button>
          <button type="button" class="option-btn" data-qid="5" data-opt="五花八門" data-audio="audio/zhongpu-115-exam2/fill-b-opt-b.mp3" data-text="選項B，五花八門"><span class="option-letter">B</span>五花八門</button>
          <button type="button" class="option-btn" data-qid="5" data-opt="遜色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-c.mp3" data-text="選項C，遜色"><span class="option-letter">C</span>遜色</button>
          <button type="button" class="option-btn" data-qid="5" data-opt="貨真價實" data-audio="audio/zhongpu-115-exam2/fill-b-opt-d.mp3" data-text="選項D，貨真價實"><span class="option-letter">D</span>貨真價實</button>
          <button type="button" class="option-btn" data-qid="5" data-opt="垂涎三尺" data-audio="audio/zhongpu-115-exam2/fill-b-opt-e.mp3" data-text="選項E，垂涎三尺"><span class="option-letter">E</span>垂涎三尺</button>
          <button type="button" class="option-btn" data-qid="5" data-opt="名聞遐邇" data-audio="audio/zhongpu-115-exam2/fill-b-opt-f.mp3" data-text="選項F，名聞遐邇"><span class="option-letter">F</span>名聞遐邇</button>
          <button type="button" class="option-btn" data-qid="5" data-opt="俄頃" data-audio="audio/zhongpu-115-exam2/fill-b-opt-g.mp3" data-text="選項G，俄頃"><span class="option-letter">G</span>俄頃</button>
          <button type="button" class="option-btn" data-qid="5" data-opt="消失殆盡" data-audio="audio/zhongpu-115-exam2/fill-b-opt-h.mp3" data-text="選項H，消失殆盡"><span class="option-letter">H</span>消失殆盡</button>
        </div>
      </article>

      <!-- 第 6 題 -->
      <article class="question-card" id="q6" data-question="6" data-answer="垂涎三尺">
        <div class="question-head">
          <span class="question-number">第 6 題</span>
          <span class="ans-tag" id="tag-6">參考答案：垂涎三尺</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q06-question.mp3" data-text="第6題。看到桌上香噴噴的炸雞，弟弟口水都快流下來，真是空格。提示：非常想吃，口水快流下來。">🔊 聽題目</button>
        </div>
        <p class="question-text">6. 看到桌上香噴噴的炸雞，弟弟口水都快流下來，真是 <span class="blank-pill" id="ans-box-6">＿＿＿＿＿＿</span>。</p>
        <div class="hint-card"><span class="hint-tag">提示</span> 非常想吃，口水快流下來</div>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="6" data-opt="黯然失色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-a.mp3" data-text="選項A，黯然失色"><span class="option-letter">A</span>黯然失色</button>
          <button type="button" class="option-btn" data-qid="6" data-opt="五花八門" data-audio="audio/zhongpu-115-exam2/fill-b-opt-b.mp3" data-text="選項B，五花八門"><span class="option-letter">B</span>五花八門</button>
          <button type="button" class="option-btn" data-qid="6" data-opt="遜色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-c.mp3" data-text="選項C，遜色"><span class="option-letter">C</span>遜色</button>
          <button type="button" class="option-btn" data-qid="6" data-opt="貨真價實" data-audio="audio/zhongpu-115-exam2/fill-b-opt-d.mp3" data-text="選項D，貨真價實"><span class="option-letter">D</span>貨真價實</button>
          <button type="button" class="option-btn" data-qid="6" data-opt="垂涎三尺" data-audio="audio/zhongpu-115-exam2/fill-b-opt-e.mp3" data-text="選項E，垂涎三尺"><span class="option-letter">E</span>垂涎三尺</button>
          <button type="button" class="option-btn" data-qid="6" data-opt="名聞遐邇" data-audio="audio/zhongpu-115-exam2/fill-b-opt-f.mp3" data-text="選項F，名聞遐邇"><span class="option-letter">F</span>名聞遐邇</button>
          <button type="button" class="option-btn" data-qid="6" data-opt="俄頃" data-audio="audio/zhongpu-115-exam2/fill-b-opt-g.mp3" data-text="選項G，俄頃"><span class="option-letter">G</span>俄頃</button>
          <button type="button" class="option-btn" data-qid="6" data-opt="消失殆盡" data-audio="audio/zhongpu-115-exam2/fill-b-opt-h.mp3" data-text="選項H，消失殆盡"><span class="option-letter">H</span>消失殆盡</button>
        </div>
      </article>

      <!-- 第 7 題 -->
      <article class="question-card" id="q7" data-question="7" data-answer="貨真價實">
        <div class="question-head">
          <span class="question-number">第 7 題</span>
          <span class="ans-tag" id="tag-7">參考答案：貨真價實</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q07-question.mp3" data-text="第7題。這家店的紅豆冰用料實在、價格公道，真是空格。提示：東西是真的，價錢也實在。">🔊 聽題目</button>
        </div>
        <p class="question-text">7. 這家店的紅豆冰用料實在、價格公道，真是 <span class="blank-pill" id="ans-box-7">＿＿＿＿＿＿</span>。</p>
        <div class="hint-card"><span class="hint-tag">提示</span> 東西是真的，價錢也實在</div>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="7" data-opt="黯然失色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-a.mp3" data-text="選項A，黯然失色"><span class="option-letter">A</span>黯然失色</button>
          <button type="button" class="option-btn" data-qid="7" data-opt="五花八門" data-audio="audio/zhongpu-115-exam2/fill-b-opt-b.mp3" data-text="選項B，五花八門"><span class="option-letter">B</span>五花八門</button>
          <button type="button" class="option-btn" data-qid="7" data-opt="遜色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-c.mp3" data-text="選項C，遜色"><span class="option-letter">C</span>遜色</button>
          <button type="button" class="option-btn" data-qid="7" data-opt="貨真價實" data-audio="audio/zhongpu-115-exam2/fill-b-opt-d.mp3" data-text="選項D，貨真價實"><span class="option-letter">D</span>貨真價實</button>
          <button type="button" class="option-btn" data-qid="7" data-opt="垂涎三尺" data-audio="audio/zhongpu-115-exam2/fill-b-opt-e.mp3" data-text="選項E，垂涎三尺"><span class="option-letter">E</span>垂涎三尺</button>
          <button type="button" class="option-btn" data-qid="7" data-opt="名聞遐邇" data-audio="audio/zhongpu-115-exam2/fill-b-opt-f.mp3" data-text="選項F，名聞遐邇"><span class="option-letter">F</span>名聞遐邇</button>
          <button type="button" class="option-btn" data-qid="7" data-opt="俄頃" data-audio="audio/zhongpu-115-exam2/fill-b-opt-g.mp3" data-text="選項G，俄頃"><span class="option-letter">G</span>俄頃</button>
          <button type="button" class="option-btn" data-qid="7" data-opt="消失殆盡" data-audio="audio/zhongpu-115-exam2/fill-b-opt-h.mp3" data-text="選項H，消失殆盡"><span class="option-letter">H</span>消失殆盡</button>
        </div>
      </article>

      <!-- 第 8 題 -->
      <article class="question-card" id="q8" data-question="8" data-answer="名聞遐邇">
        <div class="question-head">
          <span class="question-number">第 8 題</span>
          <span class="ans-tag" id="tag-8">參考答案：名聞遐邇</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q08-question.mp3" data-text="第8題。這家老冰店空格，很多人從很遠的地方來買。提示：很有名，遠近的人都知道。">🔊 聽題目</button>
        </div>
        <p class="question-text">8. 這家老冰店 <span class="blank-pill" id="ans-box-8">＿＿＿＿＿＿</span>，很多人從很遠的地方來買。</p>
        <div class="hint-card"><span class="hint-tag">提示</span> 很有名，遠近的人都知道</div>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="8" data-opt="黯然失色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-a.mp3" data-text="選項A，黯然失色"><span class="option-letter">A</span>黯然失色</button>
          <button type="button" class="option-btn" data-qid="8" data-opt="五花八門" data-audio="audio/zhongpu-115-exam2/fill-b-opt-b.mp3" data-text="選項B，五花八門"><span class="option-letter">B</span>五花八門</button>
          <button type="button" class="option-btn" data-qid="8" data-opt="遜色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-c.mp3" data-text="選項C，遜色"><span class="option-letter">C</span>遜色</button>
          <button type="button" class="option-btn" data-qid="8" data-opt="貨真價實" data-audio="audio/zhongpu-115-exam2/fill-b-opt-d.mp3" data-text="選項D，貨真價實"><span class="option-letter">D</span>貨真價實</button>
          <button type="button" class="option-btn" data-qid="8" data-opt="垂涎三尺" data-audio="audio/zhongpu-115-exam2/fill-b-opt-e.mp3" data-text="選項E，垂涎三尺"><span class="option-letter">E</span>垂涎三尺</button>
          <button type="button" class="option-btn" data-qid="8" data-opt="名聞遐邇" data-audio="audio/zhongpu-115-exam2/fill-b-opt-f.mp3" data-text="選項F，名聞遐邇"><span class="option-letter">F</span>名聞遐邇</button>
          <button type="button" class="option-btn" data-qid="8" data-opt="俄頃" data-audio="audio/zhongpu-115-exam2/fill-b-opt-g.mp3" data-text="選項G，俄頃"><span class="option-letter">G</span>俄頃</button>
          <button type="button" class="option-btn" data-qid="8" data-opt="消失殆盡" data-audio="audio/zhongpu-115-exam2/fill-b-opt-h.mp3" data-text="選項H，消失殆盡"><span class="option-letter">H</span>消失殆盡</button>
        </div>
      </article>

      <!-- 第 9 題 -->
      <article class="question-card" id="q9" data-question="9" data-answer="俄頃">
        <div class="question-head">
          <span class="question-number">第 9 題</span>
          <span class="ans-tag" id="tag-9">參考答案：俄頃</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q09-question.mp3" data-text="第9題。老闆搖著刨冰機，空格就堆出一座小冰山。提示：一下子、很短的時間。">🔊 聽題目</button>
        </div>
        <p class="question-text">9. 老闆搖著刨冰機， <span class="blank-pill" id="ans-box-9">＿＿＿＿＿＿</span> 就堆出一座小冰山。</p>
        <div class="hint-card"><span class="hint-tag">提示</span> 一下子、很短的時間</div>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="9" data-opt="黯然失色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-a.mp3" data-text="選項A，黯然失色"><span class="option-letter">A</span>黯然失色</button>
          <button type="button" class="option-btn" data-qid="9" data-opt="五花八門" data-audio="audio/zhongpu-115-exam2/fill-b-opt-b.mp3" data-text="選項B，五花八門"><span class="option-letter">B</span>五花八門</button>
          <button type="button" class="option-btn" data-qid="9" data-opt="遜色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-c.mp3" data-text="選項C，遜色"><span class="option-letter">C</span>遜色</button>
          <button type="button" class="option-btn" data-qid="9" data-opt="貨真價實" data-audio="audio/zhongpu-115-exam2/fill-b-opt-d.mp3" data-text="選項D，貨真價實"><span class="option-letter">D</span>貨真價實</button>
          <button type="button" class="option-btn" data-qid="9" data-opt="垂涎三尺" data-audio="audio/zhongpu-115-exam2/fill-b-opt-e.mp3" data-text="選項E，垂涎三尺"><span class="option-letter">E</span>垂涎三尺</button>
          <button type="button" class="option-btn" data-qid="9" data-opt="名聞遐邇" data-audio="audio/zhongpu-115-exam2/fill-b-opt-f.mp3" data-text="選項F，名聞遐邇"><span class="option-letter">F</span>名聞遐邇</button>
          <button type="button" class="option-btn" data-qid="9" data-opt="俄頃" data-audio="audio/zhongpu-115-exam2/fill-b-opt-g.mp3" data-text="選項G，俄頃"><span class="option-letter">G</span>俄頃</button>
          <button type="button" class="option-btn" data-qid="9" data-opt="消失殆盡" data-audio="audio/zhongpu-115-exam2/fill-b-opt-h.mp3" data-text="選項H，消失殆盡"><span class="option-letter">H</span>消失殆盡</button>
        </div>
      </article>

      <!-- 第 10 題 -->
      <article class="question-card" id="q10" data-question="10" data-answer="遜色">
        <div class="question-head">
          <span class="question-number">第 10 題</span>
          <span class="ans-tag" id="tag-10">參考答案：遜色</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q10-question.mp3" data-text="第10題。新手機雖然好看，但是電池比舊手機還空格。提示：比不上、比較差。">🔊 聽題目</button>
        </div>
        <p class="question-text">10. 新手機雖然好看，但是電池比舊手機還 <span class="blank-pill" id="ans-box-10">＿＿＿＿＿＿</span>。</p>
        <div class="hint-card"><span class="hint-tag">提示</span> 比不上、比較差</div>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="10" data-opt="黯然失色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-a.mp3" data-text="選項A，黯然失色"><span class="option-letter">A</span>黯然失色</button>
          <button type="button" class="option-btn" data-qid="10" data-opt="五花八門" data-audio="audio/zhongpu-115-exam2/fill-b-opt-b.mp3" data-text="選項B，五花八門"><span class="option-letter">B</span>五花八門</button>
          <button type="button" class="option-btn" data-qid="10" data-opt="遜色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-c.mp3" data-text="選項C，遜色"><span class="option-letter">C</span>遜色</button>
          <button type="button" class="option-btn" data-qid="10" data-opt="貨真價實" data-audio="audio/zhongpu-115-exam2/fill-b-opt-d.mp3" data-text="選項D，貨真價實"><span class="option-letter">D</span>貨真價實</button>
          <button type="button" class="option-btn" data-qid="10" data-opt="垂涎三尺" data-audio="audio/zhongpu-115-exam2/fill-b-opt-e.mp3" data-text="選項E，垂涎三尺"><span class="option-letter">E</span>垂涎三尺</button>
          <button type="button" class="option-btn" data-qid="10" data-opt="名聞遐邇" data-audio="audio/zhongpu-115-exam2/fill-b-opt-f.mp3" data-text="選項F，名聞遐邇"><span class="option-letter">F</span>名聞遐邇</button>
          <button type="button" class="option-btn" data-qid="10" data-opt="俄頃" data-audio="audio/zhongpu-115-exam2/fill-b-opt-g.mp3" data-text="選項G，俄頃"><span class="option-letter">G</span>俄頃</button>
          <button type="button" class="option-btn" data-qid="10" data-opt="消失殆盡" data-audio="audio/zhongpu-115-exam2/fill-b-opt-h.mp3" data-text="選項H，消失殆盡"><span class="option-letter">H</span>消失殆盡</button>
        </div>
      </article>

      <!-- 第 11 題 -->
      <article class="question-card" id="q11" data-question="11" data-answer="消失殆盡">
        <div class="question-head">
          <span class="question-number">第 11 題</span>
          <span class="ans-tag" id="tag-11">參考答案：消失殆盡</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q11-question.mp3" data-text="第11題。一場大雨過後，沙灘上的沙堡已經空格。提示：差不多都不見了。">🔊 聽題目</button>
        </div>
        <p class="question-text">11. 一場大雨過後，沙灘上的沙堡已經 <span class="blank-pill" id="ans-box-11">＿＿＿＿＿＿</span>。</p>
        <div class="hint-card"><span class="hint-tag">提示</span> 差不多都不見了</div>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="11" data-opt="黯然失色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-a.mp3" data-text="選項A，黯然失色"><span class="option-letter">A</span>黯然失色</button>
          <button type="button" class="option-btn" data-qid="11" data-opt="五花八門" data-audio="audio/zhongpu-115-exam2/fill-b-opt-b.mp3" data-text="選項B，五花八門"><span class="option-letter">B</span>五花八門</button>
          <button type="button" class="option-btn" data-qid="11" data-opt="遜色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-c.mp3" data-text="選項C，遜色"><span class="option-letter">C</span>遜色</button>
          <button type="button" class="option-btn" data-qid="11" data-opt="貨真價實" data-audio="audio/zhongpu-115-exam2/fill-b-opt-d.mp3" data-text="選項D，貨真價實"><span class="option-letter">D</span>貨真價實</button>
          <button type="button" class="option-btn" data-qid="11" data-opt="垂涎三尺" data-audio="audio/zhongpu-115-exam2/fill-b-opt-e.mp3" data-text="選項E，垂涎三尺"><span class="option-letter">E</span>垂涎三尺</button>
          <button type="button" class="option-btn" data-qid="11" data-opt="名聞遐邇" data-audio="audio/zhongpu-115-exam2/fill-b-opt-f.mp3" data-text="選項F，名聞遐邇"><span class="option-letter">F</span>名聞遐邇</button>
          <button type="button" class="option-btn" data-qid="11" data-opt="俄頃" data-audio="audio/zhongpu-115-exam2/fill-b-opt-g.mp3" data-text="選項G，俄頃"><span class="option-letter">G</span>俄頃</button>
          <button type="button" class="option-btn" data-qid="11" data-opt="消失殆盡" data-audio="audio/zhongpu-115-exam2/fill-b-opt-h.mp3" data-text="選項H，消失殆盡"><span class="option-letter">H</span>消失殆盡</button>
        </div>
      </article>

      <!-- 第 12 題 -->
      <article class="question-card" id="q12" data-question="12" data-answer="黯然失色">
        <div class="question-head">
          <span class="question-number">第 12 題</span>
          <span class="ans-tag" id="tag-12">參考答案：黯然失色</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q12-question.mp3" data-text="第12題。生日派對如果沒有蛋糕，好像就空格了。提示：失去光彩，變得不好玩。">🔊 聽題目</button>
        </div>
        <p class="question-text">12. 生日派對如果沒有蛋糕，好像就 <span class="blank-pill" id="ans-box-12">＿＿＿＿＿＿</span> 了。</p>
        <div class="hint-card"><span class="hint-tag">提示</span> 失去光彩，變得不好玩</div>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="12" data-opt="黯然失色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-a.mp3" data-text="選項A，黯然失色"><span class="option-letter">A</span>黯然失色</button>
          <button type="button" class="option-btn" data-qid="12" data-opt="五花八門" data-audio="audio/zhongpu-115-exam2/fill-b-opt-b.mp3" data-text="選項B，五花八門"><span class="option-letter">B</span>五花八門</button>
          <button type="button" class="option-btn" data-qid="12" data-opt="遜色" data-audio="audio/zhongpu-115-exam2/fill-b-opt-c.mp3" data-text="選項C，遜色"><span class="option-letter">C</span>遜色</button>
          <button type="button" class="option-btn" data-qid="12" data-opt="貨真價實" data-audio="audio/zhongpu-115-exam2/fill-b-opt-d.mp3" data-text="選項D，貨真價實"><span class="option-letter">D</span>貨真價實</button>
          <button type="button" class="option-btn" data-qid="12" data-opt="垂涎三尺" data-audio="audio/zhongpu-115-exam2/fill-b-opt-e.mp3" data-text="選項E，垂涎三尺"><span class="option-letter">E</span>垂涎三尺</button>
          <button type="button" class="option-btn" data-qid="12" data-opt="名聞遐邇" data-audio="audio/zhongpu-115-exam2/fill-b-opt-f.mp3" data-text="選項F，名聞遐邇"><span class="option-letter">F</span>名聞遐邇</button>
          <button type="button" class="option-btn" data-qid="12" data-opt="俄頃" data-audio="audio/zhongpu-115-exam2/fill-b-opt-g.mp3" data-text="選項G，俄頃"><span class="option-letter">G</span>俄頃</button>
          <button type="button" class="option-btn" data-qid="12" data-opt="消失殆盡" data-audio="audio/zhongpu-115-exam2/fill-b-opt-h.mp3" data-text="選項H，消失殆盡"><span class="option-letter">H</span>消失殆盡</button>
        </div>
      </article>
    </section>

    <!-- ==================== 四、朗讀課文（不提供語音） ==================== -->
    <section>
      <div class="section-header">
        <div>
          <h2 class="section-title">四、朗讀課文〔共8分〕</h2>
          <p class="section-subtitle">學生現場朗讀評量・老師記錄朗讀表現</p>
        </div>
        <span class="notice-badge badge-mute">⚠️ 本大題為現場朗讀評量，不提供語音報讀</span>
      </div>

      <div class="manual-card">
        <div class="manual-banner">
          <span>📖 <strong>朗讀說明：</strong>請學生朗讀下面的課文段落，教師依評分規準記錄表現。</span>
        </div>

        <div class="reading-passage-box">
          夏日吃冰，是人生的一大享受。<br>
          小學到初中，是最適合吃冰的年紀。<br>
          如果童年沒有冰，生活就會黯然失色。
        </div>

        <div class="scoring-rubric-card">
          <span>🎯 <strong>教師評分標準：</strong>字音清楚 4分 ｜ 流暢完成 2分 ｜ 停頓適當 2分</span>
          <span><strong>得分：</strong> ______ ／ 8 分</span>
        </div>
      </div>
    </section>

    <!-- ==================== 五、選擇題，注釋（提供語音） ==================== -->
    <section>
      <div class="section-header">
        <div>
          <h2 class="section-title">五、選擇題，注釋〔每題2分，共16分〕</h2>
          <p class="section-subtitle">請選出最適當的詞義解釋（第 13 ~ 20 題）</p>
        </div>
        <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/sec-choice-intro.mp3" data-text="五、選擇題，注釋。每題2分，共16分。請選出正確的答案。">🔊 聽大題說明</button>
      </div>

      <!-- 第 13 題 -->
      <article class="question-card" id="q13" data-question="13" data-answer="A">
        <div class="question-head">
          <span class="question-number">第 13 題</span>
          <span class="ans-tag" id="tag-13">參考答案：A</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q13-question.mp3" data-text="第13題。五花八門是什麼意思？">🔊 聽題目</button>
        </div>
        <p class="question-text">13. ( <span class="blank-pill" id="ans-box-13">　</span> ) 「五花八門」是什麼意思？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="13" data-opt="A" data-audio="audio/zhongpu-115-exam2/q13-opt-a.mp3" data-text="A，種類很多、各式各樣"><span class="option-letter">A</span>種類很多、各式各樣</button>
          <button type="button" class="option-btn" data-qid="13" data-opt="B" data-audio="audio/zhongpu-115-exam2/q13-opt-b.mp3" data-text="B，只有一種"><span class="option-letter">B</span>只有一種</button>
          <button type="button" class="option-btn" data-qid="13" data-opt="C" data-audio="audio/zhongpu-115-exam2/q13-opt-c.mp3" data-text="C，門壞掉了"><span class="option-letter">C</span>門壞掉了</button>
          <button type="button" class="option-btn" data-qid="13" data-opt="D" data-audio="audio/zhongpu-115-exam2/q13-opt-d.mp3" data-text="D，很安靜"><span class="option-letter">D</span>很安靜</button>
        </div>
      </article>

      <!-- 第 14 題 -->
      <article class="question-card" id="q14" data-question="14" data-answer="B">
        <div class="question-head">
          <span class="question-number">第 14 題</span>
          <span class="ans-tag" id="tag-14">參考答案：B</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q14-question.mp3" data-text="第14題。垂涎三尺是什麼樣子？">🔊 聽題目</button>
        </div>
        <p class="question-text">14. ( <span class="blank-pill" id="ans-box-14">　</span> ) 「垂涎三尺」是什麼樣子？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="14" data-opt="A" data-audio="audio/zhongpu-115-exam2/q14-opt-a.mp3" data-text="A，很想睡覺"><span class="option-letter">A</span>很想睡覺</button>
          <button type="button" class="option-btn" data-qid="14" data-opt="B" data-audio="audio/zhongpu-115-exam2/q14-opt-b.mp3" data-text="B，非常想吃，口水快流下來"><span class="option-letter">B</span>非常想吃，口水快流下來</button>
          <button type="button" class="option-btn" data-qid="14" data-opt="C" data-audio="audio/zhongpu-115-exam2/q14-opt-c.mp3" data-text="C，很生氣"><span class="option-letter">C</span>很生氣</button>
          <button type="button" class="option-btn" data-qid="14" data-opt="D" data-audio="audio/zhongpu-115-exam2/q14-opt-d.mp3" data-text="D，頭髮很長"><span class="option-letter">D</span>頭髮很長</button>
        </div>
      </article>

      <!-- 第 15 題 -->
      <article class="question-card" id="q15" data-question="15" data-answer="C">
        <div class="question-head">
          <span class="question-number">第 15 題</span>
          <span class="ans-tag" id="tag-15">參考答案：C</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q15-question.mp3" data-text="第15題。俄頃是指什麼？">🔊 聽題目</button>
        </div>
        <p class="question-text">15. ( <span class="blank-pill" id="ans-box-15">　</span> ) 「俄頃」是指什麼？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="15" data-opt="A" data-audio="audio/zhongpu-115-exam2/q15-opt-a.mp3" data-text="A，很長的時間"><span class="option-letter">A</span>很長的時間</button>
          <button type="button" class="option-btn" data-qid="15" data-opt="B" data-audio="audio/zhongpu-115-exam2/q15-opt-b.mp3" data-text="B，一整年"><span class="option-letter">B</span>一整年</button>
          <button type="button" class="option-btn" data-qid="15" data-opt="C" data-audio="audio/zhongpu-115-exam2/q15-opt-c.mp3" data-text="C，一下子、很短的時間"><span class="option-letter">C</span>一下子、很短的時間</button>
          <button type="button" class="option-btn" data-qid="15" data-opt="D" data-audio="audio/zhongpu-115-exam2/q15-opt-d.mp3" data-text="D，明天"><span class="option-letter">D</span>明天</button>
        </div>
      </article>

      <!-- 第 16 題 -->
      <article class="question-card" id="q16" data-question="16" data-answer="A">
        <div class="question-head">
          <span class="question-number">第 16 題</span>
          <span class="ans-tag" id="tag-16">參考答案：A</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q16-question.mp3" data-text="第16題。名聞遐邇是什麼意思？">🔊 聽題目</button>
        </div>
        <p class="question-text">16. ( <span class="blank-pill" id="ans-box-16">　</span> ) 「名聞遐邇」是什麼意思？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="16" data-opt="A" data-audio="audio/zhongpu-115-exam2/q16-opt-a.mp3" data-text="A，很有名，遠近的人都知道"><span class="option-letter">A</span>很有名，遠近的人都知道</button>
          <button type="button" class="option-btn" data-qid="16" data-opt="B" data-audio="audio/zhongpu-115-exam2/q16-opt-b.mp3" data-text="B，沒有人知道"><span class="option-letter">B</span>沒有人知道</button>
          <button type="button" class="option-btn" data-qid="16" data-opt="C" data-audio="audio/zhongpu-115-exam2/q16-opt-c.mp3" data-text="C，名字很長"><span class="option-letter">C</span>名字很長</button>
          <button type="button" class="option-btn" data-qid="16" data-opt="D" data-audio="audio/zhongpu-115-exam2/q16-opt-d.mp3" data-text="D，很吵鬧"><span class="option-letter">D</span>很吵鬧</button>
        </div>
      </article>

      <!-- 第 17 題 -->
      <article class="question-card" id="q17" data-question="17" data-answer="B">
        <div class="question-head">
          <span class="question-number">第 17 題</span>
          <span class="ans-tag" id="tag-17">參考答案：B</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q17-question.mp3" data-text="第17題。遜色是什麼意思？">🔊 聽題目</button>
        </div>
        <p class="question-text">17. ( <span class="blank-pill" id="ans-box-17">　</span> ) 「遜色」是什麼意思？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="17" data-opt="A" data-audio="audio/zhongpu-115-exam2/q17-opt-a.mp3" data-text="A，顏色很漂亮"><span class="option-letter">A</span>顏色很漂亮</button>
          <button type="button" class="option-btn" data-qid="17" data-opt="B" data-audio="audio/zhongpu-115-exam2/q17-opt-b.mp3" data-text="B，比不上、比較差"><span class="option-letter">B</span>比不上、比較差</button>
          <button type="button" class="option-btn" data-qid="17" data-opt="C" data-audio="audio/zhongpu-115-exam2/q17-opt-c.mp3" data-text="C，非常好吃"><span class="option-letter">C</span>非常好吃</button>
          <button type="button" class="option-btn" data-qid="17" data-opt="D" data-audio="audio/zhongpu-115-exam2/q17-opt-d.mp3" data-text="D，很便宜"><span class="option-letter">D</span>很便宜</button>
        </div>
      </article>

      <!-- 第 18 題 -->
      <article class="question-card" id="q18" data-question="18" data-answer="C">
        <div class="question-head">
          <span class="question-number">第 18 題</span>
          <span class="ans-tag" id="tag-18">參考答案：C</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q18-question.mp3" data-text="第18題。貨真價實是什麼意思？">🔊 聽題目</button>
        </div>
        <p class="question-text">18. ( <span class="blank-pill" id="ans-box-18">　</span> ) 「貨真價實」是什麼意思？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="18" data-opt="A" data-audio="audio/zhongpu-115-exam2/q18-opt-a.mp3" data-text="A，東西是假的"><span class="option-letter">A</span>東西是假的</button>
          <button type="button" class="option-btn" data-qid="18" data-opt="B" data-audio="audio/zhongpu-115-exam2/q18-opt-b.mp3" data-text="B，價錢很貴"><span class="option-letter">B</span>價錢很貴</button>
          <button type="button" class="option-btn" data-qid="18" data-opt="C" data-audio="audio/zhongpu-115-exam2/q18-opt-c.mp3" data-text="C，東西是真的，價錢也實在"><span class="option-letter">C</span>東西是真的，價錢也實在</button>
          <button type="button" class="option-btn" data-qid="18" data-opt="D" data-audio="audio/zhongpu-115-exam2/q18-opt-d.mp3" data-text="D，東西賣完了"><span class="option-letter">D</span>東西賣完了</button>
        </div>
      </article>

      <!-- 第 19 題 -->
      <article class="question-card" id="q19" data-question="19" data-answer="B">
        <div class="question-head">
          <span class="question-number">第 19 題</span>
          <span class="ans-tag" id="tag-19">參考答案：B</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q19-question.mp3" data-text="第19題。消失殆盡是什麼意思？">🔊 聽題目</button>
        </div>
        <p class="question-text">19. ( <span class="blank-pill" id="ans-box-19">　</span> ) 「消失殆盡」是什麼意思？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="19" data-opt="A" data-audio="audio/zhongpu-115-exam2/q19-opt-a.mp3" data-text="A，越來越多"><span class="option-letter">A</span>越來越多</button>
          <button type="button" class="option-btn" data-qid="19" data-opt="B" data-audio="audio/zhongpu-115-exam2/q19-opt-b.mp3" data-text="B，差不多都不見了"><span class="option-letter">B</span>差不多都不見了</button>
          <button type="button" class="option-btn" data-qid="19" data-opt="C" data-audio="audio/zhongpu-115-exam2/q19-opt-c.mp3" data-text="C，剛剛出現"><span class="option-letter">C</span>剛剛出現</button>
          <button type="button" class="option-btn" data-qid="19" data-opt="D" data-audio="audio/zhongpu-115-exam2/q19-opt-d.mp3" data-text="D，很好吃"><span class="option-letter">D</span>很好吃</button>
        </div>
      </article>

      <!-- 第 20 題 -->
      <article class="question-card" id="q20" data-question="20" data-answer="A">
        <div class="question-head">
          <span class="question-number">第 20 題</span>
          <span class="ans-tag" id="tag-20">參考答案：A</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q20-question.mp3" data-text="第20題。黯然失色是什麼意思？">🔊 聽題目</button>
        </div>
        <p class="question-text">20. ( <span class="blank-pill" id="ans-box-20">　</span> ) 「黯然失色」是什麼意思？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="20" data-opt="A" data-audio="audio/zhongpu-115-exam2/q20-opt-a.mp3" data-text="A，失去光彩，變得不好玩"><span class="option-letter">A</span>失去光彩，變得不好玩</button>
          <button type="button" class="option-btn" data-qid="20" data-opt="B" data-audio="audio/zhongpu-115-exam2/q20-opt-b.mp3" data-text="B，顏色很鮮豔"><span class="option-letter">B</span>顏色很鮮豔</button>
          <button type="button" class="option-btn" data-qid="20" data-opt="C" data-audio="audio/zhongpu-115-exam2/q20-opt-c.mp3" data-text="C，天氣很熱"><span class="option-letter">C</span>天氣很熱</button>
          <button type="button" class="option-btn" data-qid="20" data-opt="D" data-audio="audio/zhongpu-115-exam2/q20-opt-d.mp3" data-text="D，很快樂"><span class="option-letter">D</span>很快樂</button>
        </div>
      </article>
    </section>

    <!-- ==================== 六、閱讀理解，吃冰的滋味（提供語音） ==================== -->
    <section>
      <div class="section-header">
        <div>
          <h2 class="section-title">六、閱讀理解，根據〈吃冰的滋味〉回答問題〔每題2分，共20分〕</h2>
          <p class="section-subtitle">請根據課文內容選出最正確的答案（第 21 ~ 30 題）</p>
        </div>
        <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/sec-reading-intro.mp3" data-text="六、閱讀理解。請根據吃冰的滋味課文回答問題。每題2分，共20分。">🔊 聽大題說明</button>
      </div>

      <!-- 第 21 題 -->
      <article class="question-card" id="q21" data-question="21" data-answer="A">
        <div class="question-head">
          <span class="question-number">第 21 題</span>
          <span class="ans-tag" id="tag-21">參考答案：A</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q21-question.mp3" data-text="第21題。課文說，夏日做什麼事是人生的一大享受？">🔊 聽題目</button>
        </div>
        <p class="question-text">21. ( <span class="blank-pill" id="ans-box-21">　</span> ) 課文說，夏日做什麼事是人生的一大享受？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="21" data-opt="A" data-audio="audio/zhongpu-115-exam2/q21-opt-a.mp3" data-text="A，吃冰"><span class="option-letter">A</span>吃冰</button>
          <button type="button" class="option-btn" data-qid="21" data-opt="B" data-audio="audio/zhongpu-115-exam2/q21-opt-b.mp3" data-text="B，游泳"><span class="option-letter">B</span>游泳</button>
          <button type="button" class="option-btn" data-qid="21" data-opt="C" data-audio="audio/zhongpu-115-exam2/q21-opt-c.mp3" data-text="C，睡覺"><span class="option-letter">C</span>睡覺</button>
          <button type="button" class="option-btn" data-qid="21" data-opt="D" data-audio="audio/zhongpu-115-exam2/q21-opt-d.mp3" data-text="D，看電視"><span class="option-letter">D</span>看電視</button>
        </div>
      </article>

      <!-- 第 22 題 -->
      <article class="question-card" id="q22" data-question="22" data-answer="B">
        <div class="question-head">
          <span class="question-number">第 22 題</span>
          <span class="ans-tag" id="tag-22">參考答案：B</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q22-question.mp3" data-text="第22題。作者認為哪個年紀最適合吃冰？">🔊 聽題目</button>
        </div>
        <p class="question-text">22. ( <span class="blank-pill" id="ans-box-22">　</span> ) 作者認為哪個年紀最適合吃冰？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="22" data-opt="A" data-audio="audio/zhongpu-115-exam2/q22-opt-a.mp3" data-text="A，幼稚園"><span class="option-letter">A</span>幼稚園</button>
          <button type="button" class="option-btn" data-qid="22" data-opt="B" data-audio="audio/zhongpu-115-exam2/q22-opt-b.mp3" data-text="B，小學到初中"><span class="option-letter">B</span>小學到初中</button>
          <button type="button" class="option-btn" data-qid="22" data-opt="C" data-audio="audio/zhongpu-115-exam2/q22-opt-c.mp3" data-text="C，大學"><span class="option-letter">C</span>大學</button>
          <button type="button" class="option-btn" data-qid="22" data-opt="D" data-audio="audio/zhongpu-115-exam2/q22-opt-d.mp3" data-text="D，老年"><span class="option-letter">D</span>老年</button>
        </div>
      </article>

      <!-- 第 23 題 -->
      <article class="question-card" id="q23" data-question="23" data-answer="C">
        <div class="question-head">
          <span class="question-number">第 23 題</span>
          <span class="ans-tag" id="tag-23">參考答案：C</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q23-question.mp3" data-text="第23題。作者小時候住在哪裡？">🔊 聽題目</button>
        </div>
        <p class="question-text">23. ( <span class="blank-pill" id="ans-box-23">　</span> ) 作者小時候住在哪裡？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="23" data-opt="A" data-audio="audio/zhongpu-115-exam2/q23-opt-a.mp3" data-text="A，海邊"><span class="option-letter">A</span>海邊</button>
          <button type="button" class="option-btn" data-qid="23" data-opt="B" data-audio="audio/zhongpu-115-exam2/q23-opt-b.mp3" data-text="B，山上"><span class="option-letter">B</span>山上</button>
          <button type="button" class="option-btn" data-qid="23" data-opt="C" data-audio="audio/zhongpu-115-exam2/q23-opt-c.mp3" data-text="C，糖廠宿舍"><span class="option-letter">C</span>糖廠宿舍</button>
          <button type="button" class="option-btn" data-qid="23" data-opt="D" data-audio="audio/zhongpu-115-exam2/q23-opt-d.mp3" data-text="D，夜市旁邊"><span class="option-letter">D</span>夜市旁邊</button>
        </div>
      </article>

      <!-- 第 24 題 -->
      <article class="question-card" id="q24" data-question="24" data-answer="B">
        <div class="question-head">
          <span class="question-number">第 24 題</span>
          <span class="ans-tag" id="tag-24">參考答案：B</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q24-question.mp3" data-text="第24題。糖廠最受歡迎的冰棒是哪兩種？">🔊 聽題目</button>
        </div>
        <p class="question-text">24. ( <span class="blank-pill" id="ans-box-24">　</span> ) 糖廠最受歡迎的冰棒是哪兩種？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="24" data-opt="A" data-audio="audio/zhongpu-115-exam2/q24-opt-a.mp3" data-text="A，芒果冰"><span class="option-letter">A</span>芒果冰</button>
          <button type="button" class="option-btn" data-qid="24" data-opt="B" data-audio="audio/zhongpu-115-exam2/q24-opt-b.mp3" data-text="B，花生冰和紅豆冰"><span class="option-letter">B</span>花生冰和紅豆冰</button>
          <button type="button" class="option-btn" data-qid="24" data-opt="C" data-audio="audio/zhongpu-115-exam2/q24-opt-c.mp3" data-text="C，巧克力冰"><span class="option-letter">C</span>巧克力冰</button>
          <button type="button" class="option-btn" data-qid="24" data-opt="D" data-audio="audio/zhongpu-115-exam2/q24-opt-d.mp3" data-text="D，芋冰"><span class="option-letter">D</span>芋冰</button>
        </div>
      </article>

      <!-- 第 25 題 -->
      <article class="question-card" id="q25" data-question="25" data-answer="A">
        <div class="question-head">
          <span class="question-number">第 25 題</span>
          <span class="ans-tag" id="tag-25">參考答案：A</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q25-question.mp3" data-text="第25題。那時候一枝冰棒要多少錢？">🔊 聽題目</button>
        </div>
        <p class="question-text">25. ( <span class="blank-pill" id="ans-box-25">　</span> ) 那時候一枝冰棒要多少錢？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="25" data-opt="A" data-audio="audio/zhongpu-115-exam2/q25-opt-a.mp3" data-text="A，一毛錢"><span class="option-letter">A</span>一毛錢</button>
          <button type="button" class="option-btn" data-qid="25" data-opt="B" data-audio="audio/zhongpu-115-exam2/q25-opt-b.mp3" data-text="B，十元"><span class="option-letter">B</span>十元</button>
          <button type="button" class="option-btn" data-qid="25" data-opt="C" data-audio="audio/zhongpu-115-exam2/q25-opt-c.mp3" data-text="C，一百元"><span class="option-letter">C</span>一百元</button>
          <button type="button" class="option-btn" data-qid="25" data-opt="D" data-audio="audio/zhongpu-115-exam2/q25-opt-d.mp3" data-text="D，不用錢"><span class="option-letter">D</span>不用錢</button>
        </div>
      </article>

      <!-- 第 26 題 -->
      <article class="question-card" id="q26" data-question="26" data-answer="B">
        <div class="question-head">
          <span class="question-number">第 26 題</span>
          <span class="ans-tag" id="tag-26">參考答案：B</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q26-question.mp3" data-text="第26題。小孩子吃完冰棒，會把什麼蒐集起來做遊戲？">🔊 聽題目</button>
        </div>
        <p class="question-text">26. ( <span class="blank-pill" id="ans-box-26">　</span> ) 小孩子吃完冰棒，會把什麼蒐集起來做遊戲？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="26" data-opt="A" data-audio="audio/zhongpu-115-exam2/q26-opt-a.mp3" data-text="A，包裝紙"><span class="option-letter">A</span>包裝紙</button>
          <button type="button" class="option-btn" data-qid="26" data-opt="B" data-audio="audio/zhongpu-115-exam2/q26-opt-b.mp3" data-text="B，竹製的桿子"><span class="option-letter">B</span>竹製的桿子</button>
          <button type="button" class="option-btn" data-qid="26" data-opt="C" data-audio="audio/zhongpu-115-exam2/q26-opt-c.mp3" data-text="C，冰塊"><span class="option-letter">C</span>冰塊</button>
          <button type="button" class="option-btn" data-qid="26" data-opt="D" data-audio="audio/zhongpu-115-exam2/q26-opt-d.mp3" data-text="D，糖精"><span class="option-letter">D</span>糖精</button>
        </div>
      </article>

      <!-- 第 27 題 -->
      <article class="question-card" id="q27" data-question="27" data-answer="B">
        <div class="question-head">
          <span class="question-number">第 27 題</span>
          <span class="ans-tag" id="tag-27">參考答案：B</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q27-question.mp3" data-text="第27題。刨冰常在哪裡賣？">🔊 聽題目</button>
        </div>
        <p class="question-text">27. ( <span class="blank-pill" id="ans-box-27">　</span> ) 刨冰常在哪裡賣？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="27" data-opt="A" data-audio="audio/zhongpu-115-exam2/q27-opt-a.mp3" data-text="A，百貨公司"><span class="option-letter">A</span>百貨公司</button>
          <button type="button" class="option-btn" data-qid="27" data-opt="B" data-audio="audio/zhongpu-115-exam2/q27-opt-b.mp3" data-text="B，樹蔭下的小攤子"><span class="option-letter">B</span>樹蔭下的小攤子</button>
          <button type="button" class="option-btn" data-qid="27" data-opt="C" data-audio="audio/zhongpu-115-exam2/q27-opt-c.mp3" data-text="C，學校教室"><span class="option-letter">C</span>學校教室</button>
          <button type="button" class="option-btn" data-qid="27" data-opt="D" data-audio="audio/zhongpu-115-exam2/q27-opt-d.mp3" data-text="D，醫院"><span class="option-letter">D</span>醫院</button>
        </div>
      </article>

      <!-- 第 28 題 -->
      <article class="question-card" id="q28" data-question="28" data-answer="C">
        <div class="question-head">
          <span class="question-number">第 28 題</span>
          <span class="ans-tag" id="tag-28">參考答案：C</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q28-question.mp3" data-text="第28題。刨冰機飛快地搖轉時，冰屑像什麼一樣飛落？">🔊 聽題目</button>
        </div>
        <p class="question-text">28. ( <span class="blank-pill" id="ans-box-28">　</span> ) 刨冰機飛快地搖轉時，冰屑像什麼一樣飛落？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="28" data-opt="A" data-audio="audio/zhongpu-115-exam2/q28-opt-a.mp3" data-text="A，雨滴"><span class="option-letter">A</span>雨滴</button>
          <button type="button" class="option-btn" data-qid="28" data-opt="B" data-audio="audio/zhongpu-115-exam2/q28-opt-b.mp3" data-text="B，樹葉"><span class="option-letter">B</span>樹葉</button>
          <button type="button" class="option-btn" data-qid="28" data-opt="C" data-audio="audio/zhongpu-115-exam2/q28-opt-c.mp3" data-text="C，雪花"><span class="option-letter">C</span>雪花</button>
          <button type="button" class="option-btn" data-qid="28" data-opt="D" data-audio="audio/zhongpu-115-exam2/q28-opt-d.mp3" data-text="D，星星"><span class="option-letter">D</span>星星</button>
        </div>
      </article>

      <!-- 第 29 題 -->
      <article class="question-card" id="q29" data-question="29" data-answer="B">
        <div class="question-head">
          <span class="question-number">第 29 題</span>
          <span class="ans-tag" id="tag-29">參考答案：B</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q29-question.mp3" data-text="第29題。賣芋冰的小販騎什麼沿街叫賣？">🔊 聽題目</button>
        </div>
        <p class="question-text">29. ( <span class="blank-pill" id="ans-box-29">　</span> ) 賣芋冰的小販騎什麼沿街叫賣？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="29" data-opt="A" data-audio="audio/zhongpu-115-exam2/q29-opt-a.mp3" data-text="A，機車"><span class="option-letter">A</span>機車</button>
          <button type="button" class="option-btn" data-qid="29" data-opt="B" data-audio="audio/zhongpu-115-exam2/q29-opt-b.mp3" data-text="B，腳踏車"><span class="option-letter">B</span>腳踏車</button>
          <button type="button" class="option-btn" data-qid="29" data-opt="C" data-audio="audio/zhongpu-115-exam2/q29-opt-c.mp3" data-text="C，汽車"><span class="option-letter">C</span>汽車</button>
          <button type="button" class="option-btn" data-qid="29" data-opt="D" data-audio="audio/zhongpu-115-exam2/q29-opt-d.mp3" data-text="D，公車"><span class="option-letter">D</span>公車</button>
        </div>
      </article>

      <!-- 第 30 題 -->
      <article class="question-card" id="q30" data-question="30" data-answer="D">
        <div class="question-head">
          <span class="question-number">第 30 題</span>
          <span class="ans-tag" id="tag-30">參考答案：D</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q30-question.mp3" data-text="第30題。課文最後說，最甜美的是什麼？">🔊 聽題目</button>
        </div>
        <p class="question-text">30. ( <span class="blank-pill" id="ans-box-30">　</span> ) 課文最後說，最甜美的是什麼？</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="30" data-opt="A" data-audio="audio/zhongpu-115-exam2/q30-opt-a.mp3" data-text="A，冰淇淋"><span class="option-letter">A</span>冰淇淋</button>
          <button type="button" class="option-btn" data-qid="30" data-opt="B" data-audio="audio/zhongpu-115-exam2/q30-opt-b.mp3" data-text="B，紅豆冰"><span class="option-letter">B</span>紅豆冰</button>
          <button type="button" class="option-btn" data-qid="30" data-opt="C" data-audio="audio/zhongpu-115-exam2/q30-opt-c.mp3" data-text="C，芋冰"><span class="option-letter">C</span>芋冰</button>
          <button type="button" class="option-btn" data-qid="30" data-opt="D" data-audio="audio/zhongpu-115-exam2/q30-opt-d.mp3" data-text="D，童年的記憶"><span class="option-letter">D</span>童年的記憶</button>
        </div>
      </article>
    </section>

    <!-- ==================== 七、素養題（提供語音） ==================== -->
    <section>
      <div class="section-header">
        <div>
          <h2 class="section-title">七、素養題〔共8分〕</h2>
          <p class="section-subtitle">閱讀理解與生活情境應用（第 31 ~ 35 題）</p>
        </div>
        <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/sec-literacy-intro.mp3" data-text="七、素養題。共8分。請仔細閱讀並回答問題。">🔊 聽大題說明</button>
      </div>

      <!-- 第 31 題 -->
      <article class="question-card" id="q31" data-question="31" data-answer="B">
        <div class="question-head">
          <span class="question-number">第 31 題</span>
          <span class="ans-tag" id="tag-31">參考答案：B</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q31-question.mp3" data-text="第31題。小明看到媽媽買回來的蛋糕，口水都快流下來了。這時可以用課文中的哪一個詞？">🔊 聽題目</button>
        </div>
        <p class="question-text">31. ( <span class="blank-pill" id="ans-box-31">　</span> ) 1. 小明看到媽媽買回來的蛋糕，口水都快流下來了。這時可以用課文中的哪一個詞？〔2分〕</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="31" data-opt="A" data-audio="audio/zhongpu-115-exam2/q31-opt-a.mp3" data-text="A，遜色"><span class="option-letter">A</span>遜色</button>
          <button type="button" class="option-btn" data-qid="31" data-opt="B" data-audio="audio/zhongpu-115-exam2/q31-opt-b.mp3" data-text="B，垂涎三尺"><span class="option-letter">B</span>垂涎三尺</button>
          <button type="button" class="option-btn" data-qid="31" data-opt="C" data-audio="audio/zhongpu-115-exam2/q31-opt-c.mp3" data-text="C，俄頃"><span class="option-letter">C</span>俄頃</button>
          <button type="button" class="option-btn" data-qid="31" data-opt="D" data-audio="audio/zhongpu-115-exam2/q31-opt-d.mp3" data-text="D，消失殆盡"><span class="option-letter">D</span>消失殆盡</button>
        </div>
      </article>

      <!-- 第 32 題 -->
      <article class="question-card" id="q32" data-question="32" data-answer="A">
        <div class="question-head">
          <span class="question-number">第 32 題</span>
          <span class="ans-tag" id="tag-32">參考答案：A</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q32-question.mp3" data-text="第32題。小華想買芋冰。根據課文，賣芋冰的小販來的時候，會發出什麼聲音？">🔊 聽題目</button>
        </div>
        <p class="question-text">32. ( <span class="blank-pill" id="ans-box-32">　</span> ) 2. 小華想買芋冰。根據課文，賣芋冰的小販來的時候，會發出什麼聲音？〔2分〕</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="32" data-opt="A" data-audio="audio/zhongpu-115-exam2/q32-opt-a.mp3" data-text="A，喇叭聲"><span class="option-letter">A</span>喇叭聲</button>
          <button type="button" class="option-btn" data-qid="32" data-opt="B" data-audio="audio/zhongpu-115-exam2/q32-opt-b.mp3" data-text="B，鈴鐺聲"><span class="option-letter">B</span>鈴鐺聲</button>
          <button type="button" class="option-btn" data-qid="32" data-opt="C" data-audio="audio/zhongpu-115-exam2/q32-opt-c.mp3" data-text="C，鼓聲"><span class="option-letter">C</span>鼓聲</button>
          <button type="button" class="option-btn" data-qid="32" data-opt="D" data-audio="audio/zhongpu-115-exam2/q32-opt-d.mp3" data-text="D，哨子聲"><span class="option-letter">D</span>哨子聲</button>
        </div>
      </article>

      <!-- 第 33 題 -->
      <article class="question-card" id="q33" data-question="33" data-answer="A">
        <div class="question-head">
          <span class="question-number">第 33 題</span>
          <span class="ans-tag" id="tag-33">參考答案：A</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q33-question.mp3" data-text="第33題。作者每到夏天吃冰，都會想起童年的往事。這讓我們感覺作者的心情怎麼樣？">🔊 聽題目</button>
        </div>
        <p class="question-text">33. ( <span class="blank-pill" id="ans-box-33">　</span> ) 3. 作者每到夏天吃冰，都會想起童年的往事。這讓我們感覺作者的心情怎麼樣？〔2分〕</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="33" data-opt="A" data-audio="audio/zhongpu-115-exam2/q33-opt-a.mp3" data-text="A，懷念、開心"><span class="option-letter">A</span>懷念、開心</button>
          <button type="button" class="option-btn" data-qid="33" data-opt="B" data-audio="audio/zhongpu-115-exam2/q33-opt-b.mp3" data-text="B，生氣、討厭"><span class="option-letter">B</span>生氣、討厭</button>
          <button type="button" class="option-btn" data-qid="33" data-opt="C" data-audio="audio/zhongpu-115-exam2/q33-opt-c.mp3" data-text="C，害怕、緊張"><span class="option-letter">C</span>害怕、緊張</button>
          <button type="button" class="option-btn" data-qid="33" data-opt="D" data-audio="audio/zhongpu-115-exam2/q33-opt-d.mp3" data-text="D，無聊、想睡"><span class="option-letter">D</span>無聊、想睡</button>
        </div>
      </article>

      <!-- 生活資料公告海報 -->
      <div class="poster-card">
        <div class="poster-head">
          <h3 class="poster-title">📄 閱讀生活資料：消暑冰店 夏日優惠公告</h3>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/poster-info.mp3" data-text="閱讀生活資料：消暑冰店夏日優惠公告。日期：7月1日到7月31日。營業時間：下午1點到晚上8點。優惠：紅豆冰棒一枝10元，買3枝送1枝。提醒：請排隊購買，吃完的竹桿請丟進垃圾桶。">🔊 聽公告內容</button>
        </div>
        <div class="poster-body">
          <p style="margin: 0 0 6px 0; font-size: 1.15rem; font-weight: 800; color: #b45309;">【消暑冰店 夏日優惠公告】</p>
          <p style="margin: 4px 0;">📅 <strong>日期：</strong>7月1日到7月31日</p>
          <p style="margin: 4px 0;">⏰ <strong>營業時間：</strong>下午1點到晚上8點</p>
          <p style="margin: 4px 0;">🎁 <strong>優惠內容：</strong>紅豆冰棒一枝10元，買3枝送1枝</p>
          <p style="margin: 4px 0; color: #991b1b;">⚠️ <strong>貼心提醒：</strong>請排隊購買，吃完的竹桿請丟進垃圾桶。</p>
        </div>
      </div>

      <!-- 第 34 題 -->
      <article class="question-card" id="q34" data-question="34" data-answer="B">
        <div class="question-head">
          <span class="question-number">第 34 題 (4-1)</span>
          <span class="ans-tag" id="tag-34">參考答案：B</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q34-question.mp3" data-text="第34題。請閱讀生活資料，冰店下午幾點開始營業？">🔊 聽題目</button>
        </div>
        <p class="question-text">34. ( <span class="blank-pill" id="ans-box-34">　</span> ) 4.(1) 冰店下午幾點開始營業？〔1分〕</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="34" data-opt="A" data-audio="audio/zhongpu-115-exam2/q34-opt-a.mp3" data-text="A，上午10點"><span class="option-letter">A</span>上午10點</button>
          <button type="button" class="option-btn" data-qid="34" data-opt="B" data-audio="audio/zhongpu-115-exam2/q34-opt-b.mp3" data-text="B，下午1點"><span class="option-letter">B</span>下午1點</button>
          <button type="button" class="option-btn" data-qid="34" data-opt="C" data-audio="audio/zhongpu-115-exam2/q34-opt-c.mp3" data-text="C，晚上8點"><span class="option-letter">C</span>晚上8點</button>
        </div>
      </article>

      <!-- 第 35 題 -->
      <article class="question-card" id="q35" data-question="35" data-answer="A">
        <div class="question-head">
          <span class="question-number">第 35 題 (4-2)</span>
          <span class="ans-tag" id="tag-35">參考答案：A</span>
          <button class="listen-question" type="button" data-audio="audio/zhongpu-115-exam2/q35-question.mp3" data-text="第35題。吃完冰棒的竹桿，要怎麼處理？">🔊 聽題目</button>
        </div>
        <p class="question-text">35. ( <span class="blank-pill" id="ans-box-35">　</span> ) 4.(2) 吃完冰棒的竹桿，要怎麼處理？〔1分〕</p>
        <div class="options-grid">
          <button type="button" class="option-btn" data-qid="35" data-opt="A" data-audio="audio/zhongpu-115-exam2/q35-opt-a.mp3" data-text="A，丟進垃圾桶"><span class="option-letter">A</span>丟進垃圾桶</button>
          <button type="button" class="option-btn" data-qid="35" data-opt="B" data-audio="audio/zhongpu-115-exam2/q35-opt-b.mp3" data-text="B，丟在地上"><span class="option-letter">B</span>丟在地上</button>
          <button type="button" class="option-btn" data-qid="35" data-opt="C" data-audio="audio/zhongpu-115-exam2/q35-opt-c.mp3" data-text="C，放在桌上"><span class="option-letter">C</span>放在桌上</button>
        </div>
      </article>
    </section>

    <footer>
      <p>© 嘉義縣立中埔國中 特教班國文科第二次段考無障礙語音報讀系統</p>
      <p>支援微軟真人語音 MP3 與本機 Web Speech API 雙引擎備援</p>
    </footer>
  </main>

  <script>
    // 考卷題目清單（供目錄統計與自動索引）
    const questions = [
      {"section": "三、填充 Part A", "displayId": 1, "question": "夏日吃冰，是人生的一大＿＿________＿＿。", "answer": "享受", "options": ["享受", "童年", "便宜", "砂糖"]},
      {"section": "三、填充 Part A", "displayId": 2, "question": "如果＿＿________＿＿沒有冰，生活就會黯然失色。", "answer": "童年", "options": ["享受", "童年", "便宜", "砂糖"]},
      {"section": "三、填充 Part A", "displayId": 3, "question": "一枝冰棒只要一毛錢，實在有夠＿＿________＿＿。", "answer": "便宜", "options": ["享受", "童年", "便宜", "砂糖"]},
      {"section": "三、填充 Part A", "displayId": 4, "question": "糖廠的冰棒使用＿＿_______＿＿，不含糖精，乾淨又衛生。", "answer": "砂糖", "options": ["享受", "童年", "便宜", "砂糖"]},
      {"section": "三、填充 Part B", "displayId": 5, "question": "夜市裡的小吃＿＿＿＿＿＿，有雞排、珍珠奶茶，還有烤玉米。", "answer": "五花八門", "options": ["黯然失色", "五花八門", "遜色", "貨真價實", "垂涎三尺", "名聞遐邇", "俄頃", "消失殆盡"]},
      {"section": "三、填充 Part B", "displayId": 6, "question": "看到桌上香噴噴的炸雞，弟弟口水都快流下來，真是＿＿＿＿＿＿。", "answer": "垂涎三尺", "options": ["黯然失色", "五花八門", "遜色", "貨真價實", "垂涎三尺", "名聞遐邇", "俄頃", "消失殆盡"]},
      {"section": "三、填充 Part B", "displayId": 7, "question": "這家店的紅豆冰用料實在、價格公道，真是＿＿＿＿＿＿。", "answer": "貨真價實", "options": ["黯然失色", "五花八門", "遜色", "貨真價實", "垂涎三尺", "名聞遐邇", "俄頃", "消失殆盡"]},
      {"section": "三、填充 Part B", "displayId": 8, "question": "這家老冰店＿＿＿＿＿＿，很多人從很遠的地方來買。", "answer": "名聞遐邇", "options": ["黯然失色", "五花八門", "遜色", "貨真價實", "垂涎三尺", "名聞遐邇", "俄頃", "消失殆盡"]},
      {"section": "三、填充 Part B", "displayId": 9, "question": "老闆搖著刨冰機，＿＿＿＿＿＿就堆出一座小冰山。", "answer": "俄頃", "options": ["黯然失色", "五花八門", "遜色", "貨真價實", "垂涎三尺", "名聞遐邇", "俄頃", "消失殆盡"]},
      {"section": "三、填充 Part B", "displayId": 10, "question": "新手機雖然好看，但是電池比舊手機還＿＿＿＿＿＿。", "answer": "遜色", "options": ["黯然失色", "五花八門", "遜色", "貨真價實", "垂涎三尺", "名聞遐邇", "俄頃", "消失殆盡"]},
      {"section": "三、填充 Part B", "displayId": 11, "question": "一場大雨過後，沙灘上的沙堡已經＿＿＿＿＿＿。", "answer": "消失殆盡", "options": ["黯然失色", "五花八門", "遜色", "貨真價實", "垂涎三尺", "名聞遐邇", "俄頃", "消失殆盡"]},
      {"section": "三、填充 Part B", "displayId": 12, "question": "生日派對如果沒有蛋糕，好像就＿＿＿＿＿＿了。", "answer": "黯然失色", "options": ["黯然失色", "五花八門", "遜色", "貨真價實", "垂涎三尺", "名聞遐邇", "俄頃", "消失殆盡"]},
      {"section": "五、選擇題，注釋", "displayId": 13, "question": "「五花八門」是什麼意思？", "answer": "A", "options": ["A. 種類很多、各式各樣", "B. 只有一種", "C. 門壞掉了", "D. 很安靜"]},
      {"section": "五、選擇題，注釋", "displayId": 14, "question": "「垂涎三尺」是什麼樣子？", "answer": "B", "options": ["A. 很想睡覺", "B. 非常想吃，口水快流下來", "C. 很生氣", "D. 頭髮很長"]},
      {"section": "五、選擇題，注釋", "displayId": 15, "question": "「俄頃」是指什麼？", "answer": "C", "options": ["A. 很長的時間", "B. 一整年", "C. 一下子、很短的時間", "D. 明天"]},
      {"section": "五、選擇題，注釋", "displayId": 16, "question": "「名聞遐邇」是什麼意思？", "answer": "A", "options": ["A. 很有名，遠近的人都知道", "B. 沒有人知道", "C. 名字很長", "D. 很吵鬧"]},
      {"section": "五、選擇題，注釋", "displayId": 17, "question": "「遜色」是什麼意思？", "answer": "B", "options": ["A. 顏色很漂亮", "B. 比不上、比較差", "C. 非常好吃", "D. 很便宜"]},
      {"section": "五、選擇題，注釋", "displayId": 18, "question": "「貨真價實」是什麼意思？", "answer": "C", "options": ["A. 東西是假的", "B. 價錢很貴", "C. 東西是真的，價錢也實在", "D. 東西賣完了"]},
      {"section": "五、選擇題，注釋", "displayId": 19, "question": "「消失殆盡」是什麼意思？", "answer": "B", "options": ["A. 越來越多", "B. 差不多都不見了", "C. 剛剛出現", "D. 很好吃"]},
      {"section": "五、選擇題，注釋", "displayId": 20, "question": "「黯然失色」是什麼意思？", "answer": "A", "options": ["A. 失去光彩，變得不好玩", "B. 顏色很鮮豔", "C. 天氣很熱", "D. 很快樂"]},
      {"section": "六、閱讀理解", "displayId": 21, "question": "課文說，夏日做什麼事是人生的一大享受？", "answer": "A", "options": ["A. 吃冰", "B. 游泳", "C. 睡覺", "D. 看電視"]},
      {"section": "六、閱讀理解", "displayId": 22, "question": "作者認為哪個年紀最適合吃冰？", "answer": "B", "options": ["A. 幼稚園", "B. 小學到初中", "C. 大學", "D. 老年"]},
      {"section": "六、閱讀理解", "displayId": 23, "question": "作者小時候住在哪裡？", "answer": "C", "options": ["A. 海邊", "B. 山上", "C. 糖廠宿舍", "D. 夜市旁邊"]},
      {"section": "六、閱讀理解", "displayId": 24, "question": "糖廠最受歡迎的冰棒是哪兩種？", "answer": "B", "options": ["A. 芒果冰", "B. 花生冰和紅豆冰", "C. 巧克力冰", "D. 芋冰"]},
      {"section": "六、閱讀理解", "displayId": 25, "question": "那時候一枝冰棒要多少錢？", "answer": "A", "options": ["A. 一毛錢", "B. 十元", "C. 一百元", "D. 不用錢"]},
      {"section": "六、閱讀理解", "displayId": 26, "question": "小孩子吃完冰棒，會把什麼蒐集起來做遊戲？", "answer": "B", "options": ["A. 包裝紙", "B. 竹製的桿子", "C. 冰塊", "D. 糖精"]},
      {"section": "六、閱讀理解", "displayId": 27, "question": "刨冰常在哪裡賣？", "answer": "B", "options": ["A. 百貨公司", "B. 樹蔭下的小攤子", "C. 學校教室", "D. 醫院"]},
      {"section": "六、閱讀理解", "displayId": 28, "question": "刨冰機飛快地搖轉時，冰屑像什麼一樣飛落？", "answer": "C", "options": ["A. 雨滴", "B. 樹葉", "C. 雪花", "D. 星星"]},
      {"section": "六、閱讀理解", "displayId": 29, "question": "賣芋冰的小販騎什麼沿街叫賣？", "answer": "B", "options": ["A. 機車", "B. 腳踏車", "C. 汽車", "D. 公車"]},
      {"section": "六、閱讀理解", "displayId": 30, "question": "課文最後說，最甜美的是什麼？", "answer": "D", "options": ["A. 冰淇淋", "B. 紅豆冰", "C. 芋冰", "D. 童年的記憶"]},
      {"section": "七、素養題", "displayId": 31, "question": "小明看到媽媽買回來的蛋糕，口水都快流下來了。這時可以用課文中的哪一個詞？", "answer": "B", "options": ["A. 遜色", "B. 垂涎三尺", "C. 俄頃", "D. 消失殆盡"]},
      {"section": "七、素養題", "displayId": 32, "question": "小華想買芋冰。根據課文，賣芋冰的小販來的時候，會發出什麼聲音？", "answer": "A", "options": ["A. 喇叭聲", "B. 鈴鐺聲", "C. 鼓聲", "D. 哨子聲"]},
      {"section": "七、素養題", "displayId": 33, "question": "作者每到夏天吃冰，都會想起童年的往事。這讓我們感覺作者的心情怎麼樣？", "answer": "A", "options": ["A. 懷念、開心", "B. 生氣、討厭", "C. 害怕、緊張", "D. 無聊、想睡"]},
      {"section": "七、素養題", "displayId": 34, "question": "冰店下午幾點開始營業？", "answer": "B", "options": ["A. 上午10點", "B. 下午1點", "C. 晚上8點"]},
      {"section": "七、素養題", "displayId": 35, "question": "吃完冰棒的竹桿，要怎麼處理？", "answer": "A", "options": ["A. 丟進垃圾桶", "B. 丟在地上", "C. 放在桌上"]}
    ];

    let currentEngine = localStorage.getItem('voice_hub_engine') || 'mp3';
    let playbackRate = 0.9;
    const audioPlayer = document.getElementById('audioPlayer');
    const statusTitle = document.getElementById('statusTitle');
    const statusText = document.getElementById('statusText');
    const progressBar = document.getElementById('progressBar');
    const progressText = document.getElementById('progressText');

    let currentPlayingBtn = null;
    let playlist = [];
    let playlistIndex = -1;
    let isAutoPlayingAll = false;

    // 設定語音引擎
    function setEngine(engine) {
      currentEngine = engine;
      localStorage.setItem('voice_hub_engine', engine);
      document.getElementById('engineBtnMp3').classList.toggle('active', engine === 'mp3');
      document.getElementById('engineBtnNative').classList.toggle('active', engine === 'native');
      updateStatus(
        engine === 'mp3' ? '已切換為：微軟真人語音' : '已切換為：平板本機原生語音',
        engine === 'mp3' ? '使用預錄 MP3 音訊，所有設備皆可順暢發聲。' : '使用瀏覽器內建語音引擎朗讀。'
      );
    }

    // 設定語速
    function setPlaybackRate(rate) {
      playbackRate = parseFloat(rate) || 0.9;
      if (audioPlayer) audioPlayer.playbackRate = playbackRate;
    }

    // 更新狀態列
    function updateStatus(title, text) {
      if (statusTitle) statusTitle.textContent = title;
      if (statusText) statusText.textContent = text;
    }

    // 停止全部播放
    function stopAll() {
      if (audioPlayer) {
        audioPlayer.pause();
        audioPlayer.currentTime = 0;
      }
      if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
      }
      isAutoPlayingAll = false;
      playlist = [];
      playlistIndex = -1;
      document.querySelectorAll('.is-playing').forEach(el => el.classList.remove('is-playing'));
      document.querySelectorAll('.question-card.is-playing').forEach(el => el.classList.remove('is-playing'));
      currentPlayingBtn = null;
      updateStatus('已停止播放', '點選任何按鈕即可開始聽讀。');
    }

    // 原生語音播放
    function speakNative(text, onEnded) {
      if (!('speechSynthesis' in window)) {
        updateStatus('不支援原生語音', '您的裝置不支援 Web Speech API，請切換至微軟真人語音。');
        if (onEnded) onEnded();
        return;
      }
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = 'zh-TW';
      u.rate = playbackRate;

      u.onstart = () => {
        updateStatus('正在朗讀 (原生語音)', text);
      };
      u.onend = () => {
        if (onEnded) onEnded();
      };
      u.onerror = (e) => {
        console.warn('Native speech error:', e);
        if (onEnded) onEnded();
      };

      window.speechSynthesis.speak(u);
    }

    // 播放音訊核心函式（支援雙引擎與自動降級備援）
    function playAudio(audioSrc, fallbackText, buttonEl, cardEl, onEnded) {
      stopAll();

      if (buttonEl) {
        currentPlayingBtn = buttonEl;
        buttonEl.classList.add('is-playing');
      }
      if (cardEl) {
        cardEl.classList.add('is-playing');
        cardEl.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }

      if (currentEngine === 'native') {
        speakNative(fallbackText, () => {
          if (buttonEl) buttonEl.classList.remove('is-playing');
          if (cardEl && !isAutoPlayingAll) cardEl.classList.remove('is-playing');
          updateStatus('朗讀完成', fallbackText);
          if (onEnded) onEnded();
        });
        return;
      }

      // MP3 播放
      audioPlayer.src = audioSrc;
      audioPlayer.playbackRate = playbackRate;
      updateStatus('正在播放真人語音...', fallbackText);

      const playPromise = audioPlayer.play();
      if (playPromise !== undefined) {
        playPromise.then(() => {
          // 播放成功
        }).catch(err => {
          console.warn('MP3 play failed, falling back to native:', err);
          updateStatus('音訊播放受阻，自動切換原生語音', fallbackText);
          speakNative(fallbackText, () => {
            if (buttonEl) buttonEl.classList.remove('is-playing');
            if (cardEl && !isAutoPlayingAll) cardEl.classList.remove('is-playing');
            if (onEnded) onEnded();
          });
        });
      }

      audioPlayer.onended = () => {
        if (buttonEl) buttonEl.classList.remove('is-playing');
        if (cardEl && !isAutoPlayingAll) cardEl.classList.remove('is-playing');
        updateStatus('播放完成', fallbackText);
        if (onEnded) onEnded();
      };

      audioPlayer.onerror = (e) => {
        console.warn('MP3 error event, falling back to native:', e);
        speakNative(fallbackText, () => {
          if (buttonEl) buttonEl.classList.remove('is-playing');
          if (cardEl && !isAutoPlayingAll) cardEl.classList.remove('is-playing');
          if (onEnded) onEnded();
        });
      };
    }

    // 綁定大題說明、詞語框與海報點讀按鈕
    document.querySelectorAll('.listen-question, .word-bank-item').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        const audioSrc = btn.getAttribute('data-audio');
        const text = btn.getAttribute('data-text') || btn.textContent.trim();
        const cardEl = btn.closest('.question-card') || btn.closest('.word-bank-card') || btn.closest('.poster-card');
        playAudio(audioSrc, text, btn, cardEl);
      });
    });

    // 綁定選項點擊事件（兼具填答與發音）
    document.querySelectorAll('.option-btn').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        const qid = btn.getAttribute('data-qid');
        const optVal = btn.getAttribute('data-opt');
        const audioSrc = btn.getAttribute('data-audio');
        const text = btn.getAttribute('data-text') || optVal;
        const cardEl = document.getElementById('q' + qid);

        // 選取回饋
        if (cardEl) {
          cardEl.querySelectorAll('.option-btn').forEach(b => b.classList.remove('selected'));
          btn.classList.add('selected');
          const ansBox = document.getElementById('ans-box-' + qid);
          if (ansBox) {
            ansBox.textContent = optVal;
            ansBox.classList.add('filled');
          }
        }

        playAudio(audioSrc, text, btn, cardEl);
      });
    });

    // 測試語音功能
    function testAudio() {
      stopAll();
      updateStatus('語音測試', '正在測試發音...');
      if (currentEngine === 'native') {
        speakNative('語音測試正常，這是平板本機原生語音。');
      } else {
        playAudio('audio/zhongpu-115-exam2/q01-question.mp3', '語音測試正常，這是微軟真人語音。', null, null);
      }
    }

    // 播放全部題目（循序巡航）
    document.getElementById('playQuestions').addEventListener('click', () => {
      stopAll();
      isAutoPlayingAll = true;
      playlist = [];

      for (let i = 1; i <= 35; i++) {
        const card = document.getElementById('q' + i);
        if (card) {
          const listenBtn = card.querySelector('.listen-question');
          if (listenBtn) {
            playlist.push({
              qid: i,
              card: card,
              btn: listenBtn,
              audio: listenBtn.getAttribute('data-audio'),
              text: listenBtn.getAttribute('data-text')
            });
          }
        }
      }

      if (playlist.length === 0) return;
      playlistIndex = 0;
      playNextInPlaylist();
    });

    function playNextInPlaylist() {
      if (!isAutoPlayingAll || playlistIndex < 0 || playlistIndex >= playlist.length) {
        stopAll();
        updateStatus('全部題目播放完畢', '已完成 35 道題目的聽讀巡航。');
        if (progressBar) progressBar.value = 35;
        if (progressText) progressText.textContent = '35 / 35 題';
        return;
      }

      const item = playlist[playlistIndex];
      if (progressBar) progressBar.value = item.qid;
      if (progressText) progressText.textContent = `${item.qid} / 35 題`;

      playAudio(item.audio, item.text, item.btn, item.card, () => {
        playlistIndex++;
        setTimeout(playNextInPlaylist, 600);
      });
    }

    document.getElementById('stopAudio').addEventListener('click', stopAll);

    // 揭曉答案切換（預設關閉防劇透）
    function toggleAnswers() {
      const isShowing = document.body.classList.toggle('show-answers');
      const toggleBtn = document.getElementById('toggleAnswers');
      if (toggleBtn) {
        toggleBtn.textContent = isShowing ? '🙈 隱藏答案' : '👁 揭曉答案';
        toggleBtn.classList.toggle('active', isShowing);
      }
      updateStatus(
        isShowing ? '已揭曉參考答案' : '已隱藏參考答案',
        isShowing ? '畫面已標示綠色參考答案標籤。' : '已恢復純淨練習與測驗版面。'
      );
    }

    // 初始化引擎按鈕外觀
    setEngine(currentEngine);
  </script>
</body>
</html>
'''

with open('materials/zhongpu-115-exam2.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"materials/zhongpu-115-exam2.html written successfully! ({len(html_content):,} chars)")
