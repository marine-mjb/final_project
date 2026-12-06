<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>NET101 Cosmic Network Quiz - Weeks 10 to 12</title>
  <style>
    /* =========================================================================
       THEME TOKENS & BASE LAYOUT (100dvh, Zero External Dependencies)
       ========================================================================= */
    :root {
      --bg-top: #140c3f;
      --bg-bottom: #0c0830;
      --surface-card: rgba(20, 14, 58, 0.86);
      --surface-elevated: rgba(31, 22, 86, 0.88);
      --border-subtle: rgba(148, 132, 255, 0.28);
      --border-strong: rgba(167, 139, 250, 0.55);
      --text-primary: #f8fafc;
      --text-secondary: #cbd5e1;
      --text-muted: #94a3b8;
      --cyan: #22d3ee;
      --amber: #fbbf24;
      --emerald: #34d399;
      --coral: #fb7185;
      --violet: #a78bfa;
    }

    *, *::before, *::after {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    html, body {
      margin: 0;
      padding: 0;
      width: 100%;
      min-height: 100dvh;
      font-family: ui-rounded, "Hiragino Maru Gothic ProN", Quicksand, Comfortaa, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      font-size: clamp(14px, 1vw, 16px);
      line-height: 1.5;
      color: var(--text-primary);
      background: linear-gradient(180deg, var(--bg-top) 0%, var(--bg-bottom) 100%);
      overflow-x: hidden;
    }

    /* Full-screen animated Kurzgesagt + @breakdown background canvas */
    #bgCanvas {
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: 0;
      pointer-events: none;
      display: block;
    }

    /* Foreground App Shell sitting cleanly above canvas */
    .app-shell {
      position: relative;
      z-index: 10;
      min-height: 100dvh;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    .hud-bar {
      width: 100%;
      max-width: 1120px;
      margin: 0 auto;
      padding: 12px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      flex-wrap: wrap;
    }

    .brand-group {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }

    .brand-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 12px;
      border-radius: 999px;
      background: var(--surface-card);
      border: 1.5px solid var(--border-subtle);
      font-size: clamp(11px, 0.85vw, 12.5px);
      font-weight: 800;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: var(--cyan);
      box-shadow: 0 8px 24px rgba(5, 3, 24, 0.45);
      white-space: nowrap;
    }

    .brand-title {
      font-size: clamp(13px, 1.1vw, 15px);
      font-weight: 800;
      color: var(--text-primary);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .hud-controls {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 12px;
      border-radius: 999px;
      background: var(--surface-card);
      border: 1.5px solid var(--border-subtle);
      font-size: clamp(12px, 0.9vw, 13.5px);
      font-weight: 700;
      color: var(--text-primary);
      box-shadow: 0 8px 22px rgba(5, 3, 24, 0.45);
    }

    .icon-btn {
      min-width: 44px;
      min-height: 44px;
      padding: 8px 12px;
      border-radius: 999px;
      background: var(--surface-card);
      border: 1.5px solid var(--border-subtle);
      color: var(--text-primary);
      font-family: inherit;
      font-size: 13px;
      font-weight: 800;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: transform 140ms ease, border-color 140ms ease, background 140ms ease;
    }

    .icon-btn:hover {
      transform: translateY(-1px);
      border-color: var(--cyan);
      background: var(--surface-elevated);
    }

    .icon-btn:active {
      transform: translateY(1px);
    }

    /* Main Centered Stage */
    .stage {
      flex: 1;
      width: 100%;
      max-width: 860px;
      margin: 0 auto;
      padding: 8px 16px 24px;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .panel {
      width: 100%;
      border-radius: 26px;
      background: var(--surface-card);
      border: 2px solid var(--border-subtle);
      box-shadow: 0 24px 60px rgba(4, 2, 20, 0.72), inset 0 1px 0 rgba(255, 255, 255, 0.08);
      padding: clamp(18px, 3vw, 32px);
      animation: panelEnter 240ms ease-out;
    }

    @keyframes panelEnter {
      from {
        opacity: 0;
        transform: translateY(10px) scale(0.99);
      }
      to {
        opacity: 1;
        transform: translateY(0) scale(1);
      }
    }

    .hidden {
      display: none !important;
    }

    /* Start Screen Styling */
    .hero-header {
      text-align: center;
      margin-bottom: 22px;
    }

    .hero-kicker {
      display: inline-block;
      padding: 5px 14px;
      border-radius: 999px;
      background: rgba(34, 211, 238, 0.14);
      border: 1px solid rgba(34, 211, 238, 0.35);
      color: var(--cyan);
      font-size: 12px;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-bottom: 10px;
    }

    .hero-title {
      margin: 0 0 8px;
      font-size: clamp(24px, 3.6vw, 40px);
      line-height: 1.15;
      font-weight: 900;
      letter-spacing: -0.02em;
    }

    .hero-title span {
      color: var(--amber);
    }

    .hero-subtitle {
      margin: 0 auto;
      max-width: 600px;
      font-size: clamp(13.5px, 1.1vw, 15.5px);
      color: var(--text-secondary);
    }

    .section-block {
      margin-bottom: 18px;
    }

    .section-label {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
      font-weight: 800;
      letter-spacing: 0.07em;
      text-transform: uppercase;
      color: var(--violet);
      margin-bottom: 8px;
    }

    .topic-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
    }

    @media (min-width: 640px) {
      .topic-grid {
        grid-template-columns: repeat(4, minmax(0, 1fr));
      }
    }

    .choice-btn {
      min-height: 52px;
      padding: 10px 12px;
      border-radius: 16px;
      background: var(--surface-elevated);
      border: 2px solid var(--border-subtle);
      color: var(--text-primary);
      font-family: inherit;
      font-weight: 800;
      font-size: clamp(12.5px, 0.95vw, 14px);
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 2px;
      text-align: center;
      transition: transform 140ms ease, border-color 140ms ease, background 140ms ease, box-shadow 140ms ease;
    }

    .choice-btn:hover {
      transform: translateY(-2px);
      border-color: var(--border-strong);
    }

    .choice-btn.active {
      background: rgba(34, 211, 238, 0.16);
      border-color: var(--cyan);
      color: #ffffff;
      box-shadow: 0 0 0 3px rgba(34, 211, 238, 0.16);
    }

    .choice-sub {
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
    }

    .choice-btn.active .choice-sub {
      color: #bae6fd;
    }

    .count-grid {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 10px;
    }

    .count-btn {
      min-height: 50px;
      padding: 10px;
      border-radius: 16px;
      background: var(--surface-elevated);
      border: 2px solid var(--border-subtle);
      color: var(--text-primary);
      font-family: inherit;
      font-weight: 900;
      font-size: clamp(14px, 1.15vw, 16px);
      cursor: pointer;
      transition: transform 140ms ease, border-color 140ms ease, background 140ms ease;
    }

    .count-btn:hover {
      transform: translateY(-2px);
      border-color: var(--border-strong);
    }

    .count-btn.active {
      background: rgba(251, 191, 36, 0.18);
      border-color: var(--amber);
      color: var(--amber);
      box-shadow: 0 0 0 3px rgba(251, 191, 36, 0.16);
    }

    .start-cta {
      width: 100%;
      min-height: 56px;
      margin-top: 8px;
      padding: 14px 24px;
      border-radius: 18px;
      border: none;
      background: linear-gradient(135deg, var(--cyan) 0%, var(--emerald) 100%);
      color: #061224;
      font-family: inherit;
      font-size: clamp(15px, 1.25vw, 17px);
      font-weight: 900;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      cursor: pointer;
      box-shadow: 0 12px 30px rgba(34, 211, 238, 0.28);
      transition: transform 140ms ease, filter 140ms ease;
    }

    .start-cta:hover {
      transform: translateY(-2px);
      filter: brightness(1.05);
    }

    .start-cta:active {
      transform: translateY(1px);
    }

    .shortcut-hint {
      margin-top: 12px;
      text-align: center;
      font-size: 12px;
      color: var(--text-muted);
    }

    /* Quiz Screen Styling */
    .quiz-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 10px;
      flex-wrap: wrap;
    }

    .week-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 5px 12px;
      border-radius: 999px;
      font-size: 11.5px;
      font-weight: 800;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      background: rgba(167, 139, 250, 0.18);
      border: 1px solid rgba(167, 139, 250, 0.42);
      color: #e9d5ff;
    }

    .progress-label {
      font-size: 13px;
      font-weight: 800;
      color: var(--text-secondary);
    }

    .progress-track {
      width: 100%;
      height: 10px;
      border-radius: 999px;
      background: rgba(15, 10, 46, 0.85);
      border: 1px solid rgba(148, 132, 255, 0.22);
      overflow: hidden;
      margin-bottom: 18px;
    }

    .progress-fill {
      height: 100%;
      width: 0%;
      border-radius: 999px;
      background: linear-gradient(90deg, var(--cyan), var(--emerald));
      transition: width 260ms ease;
    }

    .question-text {
      margin: 0 0 18px;
      font-size: clamp(17px, 1.8vw, 22px);
      line-height: 1.38;
      font-weight: 800;
      color: var(--text-primary);
    }

    .options-list {
      display: grid;
      grid-template-columns: 1fr;
      gap: 11px;
    }

    .option-btn {
      width: 100%;
      min-height: 54px;
      padding: 12px 16px;
      border-radius: 16px;
      background: var(--surface-elevated);
      border: 2px solid var(--border-subtle);
      color: var(--text-primary);
      font-family: inherit;
      font-size: clamp(13.5px, 1.1vw, 15px);
      font-weight: 700;
      text-align: left;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 12px;
      transition: transform 130ms ease, border-color 130ms ease, background 130ms ease;
    }

    .option-btn:hover:not(:disabled) {
      transform: translateY(-1px);
      border-color: var(--cyan);
      background: rgba(42, 31, 112, 0.92);
    }

    .option-btn:disabled {
      cursor: default;
    }

    .option-key {
      flex: 0 0 30px;
      height: 30px;
      border-radius: 9px;
      background: rgba(15, 10, 46, 0.85);
      border: 1px solid rgba(148, 132, 255, 0.35);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 12.5px;
      font-weight: 800;
      color: var(--cyan);
    }

    .option-btn.correct {
      background: rgba(52, 211, 153, 0.2);
      border-color: var(--emerald);
      color: #ecfdf5;
    }

    .option-btn.correct .option-key {
      background: var(--emerald);
      border-color: var(--emerald);
      color: #042f2e;
    }

    .option-btn.wrong {
      background: rgba(251, 113, 133, 0.2);
      border-color: var(--coral);
      color: #fff1f2;
    }

    .option-btn.wrong .option-key {
      background: var(--coral);
      border-color: var(--coral);
      color: #4c0519;
    }

    .explanation-card {
      margin-top: 16px;
      padding: 14px 16px;
      border-radius: 16px;
      background: rgba(15, 11, 46, 0.85);
      border-left: 4px solid var(--cyan);
      border-top: 1px solid rgba(148, 132, 255, 0.2);
      border-right: 1px solid rgba(148, 132, 255, 0.2);
      border-bottom: 1px solid rgba(148, 132, 255, 0.2);
    }

    .explanation-card.is-wrong {
      border-left-color: var(--coral);
    }

    .explanation-title {
      font-size: 13px;
      font-weight: 900;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 4px;
      color: var(--emerald);
    }

    .explanation-card.is-wrong .explanation-title {
      color: var(--coral);
    }

    .explanation-body {
      margin: 0;
      font-size: clamp(13px, 1vw, 14.5px);
      color: var(--text-secondary);
    }

    .quiz-footer {
      margin-top: 18px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }

    .secondary-btn {
      min-height: 48px;
      padding: 10px 16px;
      border-radius: 14px;
      background: transparent;
      border: 1.5px solid var(--border-subtle);
      color: var(--text-secondary);
      font-family: inherit;
      font-size: 13px;
      font-weight: 800;
      cursor: pointer;
      transition: border-color 140ms ease, color 140ms ease;
    }

    .secondary-btn:hover {
      border-color: var(--text-primary);
      color: var(--text-primary);
    }

    .next-btn {
      min-height: 50px;
      padding: 12px 22px;
      border-radius: 15px;
      border: none;
      background: linear-gradient(135deg, var(--amber) 0%, #f59e0b 100%);
      color: #1e1300;
      font-family: inherit;
      font-size: 14px;
      font-weight: 900;
      letter-spacing: 0.03em;
      cursor: pointer;
      box-shadow: 0 10px 24px rgba(251, 191, 36, 0.24);
      transition: transform 130ms ease, opacity 130ms ease;
    }

    .next-btn:hover:not(:disabled) {
      transform: translateY(-1px);
    }

    .next-btn:disabled {
      opacity: 0.4;
      cursor: not-allowed;
    }

    /* Result Screen Styling */
    .result-header {
      text-align: center;
      margin-bottom: 20px;
    }

    .result-score {
      font-size: clamp(32px, 5vw, 48px);
      font-weight: 900;
      color: var(--amber);
      line-height: 1.1;
    }

    .stats-row {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 10px;
      margin-bottom: 20px;
    }

    .stat-box {
      padding: 12px;
      border-radius: 16px;
      background: var(--surface-elevated);
      border: 1.5px solid var(--border-subtle);
      text-align: center;
    }

    .stat-val {
      font-size: clamp(18px, 2vw, 24px);
      font-weight: 900;
      color: var(--cyan);
    }

    .stat-lbl {
      font-size: 11.5px;
      font-weight: 700;
      color: var(--text-muted);
      text-transform: uppercase;
    }

    .review-list {
      max-height: 300px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-bottom: 18px;
      padding-right: 4px;
    }

    .review-item {
      padding: 12px 14px;
      border-radius: 14px;
      background: rgba(15, 10, 46, 0.85);
      border: 1.5px solid rgba(251, 113, 133, 0.4);
    }

    .review-q {
      font-size: 13.5px;
      font-weight: 800;
      margin: 0 0 5px;
      color: var(--text-primary);
    }

    .review-a {
      font-size: 12.5px;
      font-weight: 700;
      color: var(--emerald);
      margin: 0 0 4px;
    }

    .review-exp {
      font-size: 12px;
      color: var(--text-secondary);
      margin: 0;
    }

    .result-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      justify-content: center;
    }

    .footer-note {
      text-align: center;
      padding: 10px 16px 14px;
      font-size: 11.5px;
      color: var(--text-muted);
    }
  </style>
</head>
<body>
  <!-- Continuous Kurzgesagt Cosmic Networking + @breakdown Isometric Canvas -->
  <canvas id="bgCanvas" aria-hidden="true"></canvas>

  <div class="app-shell">
    <!-- Top HUD Bar -->
    <header class="hud-bar">
      <div class="brand-group">
        <span class="brand-badge">NET101</span>
        <span class="brand-title">Cosmic Network Quiz</span>
      </div>

      <div class="hud-controls">
        <div class="pill" id="bestPill" title="Best Score and Streak">
          <span style="color: var(--amber);">BEST</span>
          <span id="bestScoreVal">0</span>
          <span style="color: var(--text-muted);">|</span>
          <span style="color: var(--coral);">STREAK</span>
          <span id="bestStreakVal">0</span>
        </div>

        <div class="pill hidden" id="liveHud">
          <span style="color: var(--amber);">SCORE</span>
          <span id="liveScoreVal">0</span>
          <span style="color: var(--text-muted);">|</span>
          <span style="color: var(--emerald);">Q</span>
          <span id="liveProgressVal">1/10</span>
        </div>

        <button type="button" class="icon-btn" id="soundBtn" aria-label="Toggle Sound Effects">
          <span id="soundLabel">SFX: ON</span>
        </button>
      </div>
    </header>

    <!-- Main Quiz Stage -->
    <main class="stage">
      <!-- 1. Setup / Start Screen -->
      <section class="panel" id="startScreen" aria-labelledby="heroHeading">
        <div class="hero-header">
          <div class="hero-kicker">Networking 1 - Weeks 10, 11 &amp; 12</div>
          <h1 class="hero-title" id="heroHeading">Protocol, Wireless &amp; <span>VPN Quiz</span></h1>
          <p class="hero-subtitle">
            Test your mastery of IPv4/IPv6 headers and NAT, 802.11 wireless standards and transmission techniques, and VPN tunneling and security.
          </p>
        </div>

        <div class="section-block">
          <div class="section-label">
            <span>1. Select Topic Deck</span>
            <span>45 Questions Total</span>
          </div>
          <div class="topic-grid" id="topicGroup">
            <button type="button" class="choice-btn active" data-topic="ALL">
              <span>All Weeks</span>
              <span class="choice-sub">W10 + W11 + W12</span>
            </button>
            <button type="button" class="choice-btn" data-topic="W10">
              <span>Week 10</span>
              <span class="choice-sub">IPv4 &amp; IPv6</span>
            </button>
            <button type="button" class="choice-btn" data-topic="W11">
              <span>Week 11</span>
              <span class="choice-sub">Wireless Tech</span>
            </button>
            <button type="button" class="choice-btn" data-topic="W12">
              <span>Week 12</span>
              <span class="choice-sub">Other LAN / VPN</span>
            </button>
          </div>
        </div>

        <div class="section-block">
          <div class="section-label">
            <span>2. Choose Question Count</span>
            <span id="availableCountHint">Up to 45 available</span>
          </div>
          <div class="count-grid" id="countGroup">
            <button type="button" class="count-btn active" data-count="10">10</button>
            <button type="button" class="count-btn" data-count="20">20</button>
            <button type="button" class="count-btn" data-count="30">30</button>
            <button type="button" class="count-btn" data-count="ALL">All</button>
          </div>
        </div>

        <button type="button" class="start-cta" id="startQuizBtn">Launch Quiz Mission</button>
        <div class="shortcut-hint">
          Keys: 1-4 or A-D to answer, Enter or Space for next question.
        </div>
      </section>

      <!-- 2. Active Question Screen -->
      <section class="panel hidden" id="quizScreen" aria-live="polite">
        <div class="quiz-top">
          <span class="week-badge" id="qBadge">WEEK 10 · IPv4 &amp; IPv6</span>
          <span class="progress-label" id="qCounter">Question 1 of 10</span>
        </div>

        <div class="progress-track">
          <div class="progress-fill" id="progressBar"></div>
        </div>

        <h2 class="question-text" id="questionText">Loading question...</h2>

        <div class="options-list" id="optionsList"></div>

        <div class="explanation-card hidden" id="explanationCard">
          <div class="explanation-title" id="explanationTitle">Slide Reference</div>
          <p class="explanation-body" id="explanationBody"></p>
        </div>

        <div class="quiz-footer">
          <button type="button" class="secondary-btn" id="quitToMenuBtn">Exit to Setup</button>
          <button type="button" class="next-btn" id="nextBtn" disabled>Next Question</button>
        </div>
      </section>

      <!-- 3. Results & Missed Review Screen -->
      <section class="panel hidden" id="resultScreen">
        <div class="result-header">
          <div class="hero-kicker" id="resultRankBadge">MISSION COMPLETE</div>
          <div class="result-score" id="finalScoreText">0 pts</div>
          <p class="hero-subtitle" id="resultSummaryText">You answered 0 of 10 questions correctly.</p>
        </div>

        <div class="stats-row">
          <div class="stat-box">
            <div class="stat-val" id="accuracyVal">0%</div>
            <div class="stat-lbl">Accuracy</div>
          </div>
          <div class="stat-box">
            <div class="stat-val" id="bestRunStreakVal">0</div>
            <div class="stat-lbl">Best Streak</div>
          </div>
          <div class="stat-box">
            <div class="stat-val" id="missedVal">0</div>
            <div class="stat-lbl">Missed</div>
          </div>
        </div>

        <div class="review-list hidden" id="reviewList"></div>

        <div class="result-actions">
          <button type="button" class="secondary-btn hidden" id="toggleReviewBtn">Review Missed</button>
          <button type="button" class="next-btn hidden" id="retryMissedBtn">Retry Missed</button>
          <button type="button" class="start-cta" style="width: auto; margin-top: 0;" id="playAgainBtn">Play Again</button>
          <button type="button" class="secondary-btn" id="changeDeckBtn">Change Deck</button>
        </div>
      </section>
    </main>

    <footer class="footer-note">
      NET101 Networking 1 Study Simulator - Weeks 10, 11 &amp; 12
    </footer>
  </div>

  <script>
    (function () {
      "use strict";

      /* =====================================================================
         1. SAFE STORAGE & WEB AUDIO SOUND ENGINE (Guarded against errors)
         ===================================================================== */
      var STORAGE_KEY = "net101_quiz_records_v1";

      function safeReadStorage() {
        try {
          var raw = window.localStorage.getItem(STORAGE_KEY);
          if (!raw) return { bestScore: 0, bestStreak: 0 };
          var data = JSON.parse(raw);
          return {
            bestScore: Number(data.bestScore) || 0,
            bestStreak: Number(data.bestStreak) || 0
          };
        } catch (err) {
          return { bestScore: 0, bestStreak: 0 };
        }
      }

      function safeWriteStorage(scoreVal, streakVal) {
        try {
          var prev = safeReadStorage();
          var next = {
            bestScore: Math.max(prev.bestScore, Number(scoreVal) || 0),
            bestStreak: Math.max(prev.bestStreak, Number(streakVal) || 0)
          };
          window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
          return next;
        } catch (err) {
          return { bestScore: scoreVal, bestStreak: streakVal };
        }
      }

      var SoundEngine = (function () {
        var ctx = null;
        var muted = false;

        function ensureContext() {
          if (muted) return null;
          try {
            var AudioCtx = window.AudioContext || window.webkitAudioContext;
            if (!AudioCtx) return null;
            if (!ctx) ctx = new AudioCtx();
            if (ctx.state === "suspended") {
              ctx.resume().catch(function () {});
            }
            return ctx;
          } catch (err) {
            return null;
          }
        }

        function tone(freq, duration, type, delaySec, gainPeak) {
          var ac = ensureContext();
          if (!ac) return;
          try {
            var now = ac.currentTime + (delaySec || 0);
            var osc = ac.createOscillator();
            var gain = ac.createGain();
            osc.type = type || "sine";
            osc.frequency.setValueAtTime(freq, now);
            gain.gain.setValueAtTime(0.0001, now);
            gain.gain.exponentialRampToValueAtTime(gainPeak || 0.08, now + 0.015);
            gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);
            osc.connect(gain);
            gain.connect(ac.destination);
            osc.start(now);
            osc.stop(now + duration + 0.02);
          } catch (err) {
            // Ignore audio synthesis issues
          }
        }

        return {
          click: function () {
            tone(540, 0.06, "triangle", 0, 0.05);
          },
          correct: function () {
            tone(523.25, 0.11, "triangle", 0, 0.08);
            tone(659.25, 0.11, "triangle", 0.08, 0.08);
            tone(783.99, 0.18, "sine", 0.16, 0.09);
          },
          wrong: function () {
            tone(240, 0.14, "sawtooth", 0, 0.06);
            tone(185, 0.2, "sawtooth", 0.11, 0.06);
          },
          finish: function () {
            tone(523.25, 0.12, "triangle", 0, 0.08);
            tone(659.25, 0.12, "triangle", 0.1, 0.08);
            tone(783.99, 0.12, "triangle", 0.2, 0.08);
            tone(1046.5, 0.28, "sine", 0.3, 0.09);
          },
          toggleMute: function () {
            muted = !muted;
            if (!muted) {
              ensureContext();
              tone(620, 0.07, "triangle", 0, 0.06);
            }
            return muted;
          },
          isMuted: function () {
            return muted;
          }
        };
      })();

      /* =====================================================================
         2. QUESTION BANK (45 Questions: 15 W10, 15 W11, 15 W12)
         All 4 choices per question are length- and detail-balanced.
         ===================================================================== */
      var QUESTION_BANK = [
        // ---------------- WEEK 10: PROTOCOL VERSIONS (15) ----------------
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "What are the address bit sizes of IPv4 and IPv6 respectively?",
          options: [
            "IPv4 has 32-bit addresses; IPv6 has 128-bit addresses",
            "IPv4 has 16-bit addresses; IPv6 has 064-bit addresses",
            "IPv4 has 64-bit addresses; IPv6 has 128-bit addresses",
            "IPv4 has 32-bit addresses; IPv6 has 256-bit addresses"
          ],
          answer: 0,
          explanation: "Slide 3 & 27: IPv4 uses 32-bit addresses (4 bytes), while IPv6 expands the address space to 128 bits (16 bytes)."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "Which delaying tactics have kept IPv4 running despite running out of large address blocks?",
          options: [
            "IPv4 address markets and NAT sharing public addresses",
            "Mandatory IPsec headers and fixed 128-bit flow labels",
            "Stateless autoconfiguration and neighbor discovery",
            "Dropping header checksums and banning fragmentation"
          ],
          answer: 0,
          explanation: "Slide 3: IPv4-address markets and NAT—where multiple hosts share a single public IPv4 address—have allowed IPv4 to continue."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "In the IPv4 header, what is the binary Version number and maximum IHL word count?",
          options: [
            "Version is 0100 (4), and IHL can be at most 15 words",
            "Version is 0110 (6), and IHL can be at most 20 words",
            "Version is 0010 (2), and IHL can be at most 08 words",
            "Version is 1000 (8), and IHL can be at most 12 words"
          ],
          answer: 0,
          explanation: "Slide 7: IPv4 has Version 4 (0100), and IHL gives header length in 32-bit words up to a maximum of 15 words."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "How do Explicit Congestion Notification (ECN) bits in the IPv4 header operate?",
          options: [
            "Congested routers mark packets so senders slow down",
            "Routers decrement hop counts to stop routing loops",
            "Receivers check payload bytes after link framing",
            "Gateways map private ports to public addresses"
          ],
          answer: 0,
          explanation: "Slide 7: ECN bits let routers experiencing congestion mark packets so the sender knows to reduce its transmission rate."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "What happens to the IPv4 Time-to-Live (TTL) field at each router hop?",
          options: [
            "Decremented by 1 at each router; dropped at 0",
            "Doubled at each router; dropped above 576 bytes",
            "Stamped with hop clock; dropped after 15 hops",
            "Matched to MAC table; dropped on wireless links"
          ],
          answer: 0,
          explanation: "Slide 5 & 8: TTL is decremented by 1 at every router and discarded if it hits 0, preventing infinite routing loops."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "In the IPv4 Protocol field, which numbers identify ICMP, TCP, and UDP?",
          options: [
            "1 is ICMP, 6 is TCP, and 17 is UDP",
            "6 is ICMP, 17 is TCP, and 1 is UDP",
            "4 is ICMP, 41 is TCP, and 50 is UDP",
            "17 is ICMP, 1 is TCP, and 6 is UDP"
          ],
          answer: 0,
          explanation: "Slide 8: Common IPv4 Protocol values include 1 (ICMP), 4 (encapsulated IPv4), 6 (TCP), 17 (UDP), 41 (encapsulated IPv6), and 50 (ESP)."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "What does the IPv4 Header Checksum cover, and why is it included?",
          options: [
            "Header only (not body) to drop corrupted headers",
            "Body only (not header) to fix bit errors in data",
            "Full link frame to reassemble fragmented packets",
            "Destination IP only to verify NAT port mappings"
          ],
          answer: 0,
          explanation: "Slide 9: The Internet checksum covers the IPv4 header only—not the body—so packets with corrupted headers can be discarded."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "What are the binary bit weights of an IPv4 octet and its decimal range?",
          options: [
            "Weights 128, 64, 32, 16, 8, 4, 2, 1; range 0 to 255",
            "Weights 64, 32, 16, 8, 4, 2, 1, 0; range 1 to 256",
            "Weights 256, 128, 64, 32, 16, 8, 4; range 0 to 511",
            "Weights 16, 8, 4, 2, 1, 0, 0, 0; hex 0000 to FFFF"
          ],
          answer: 0,
          explanation: "Slide 10: Each 8-bit octet uses weights 128, 64, 32, 16, 8, 4, 2, 1 with decimal values from 0 up to 255."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "What are the first-octet address ranges for IPv4 Class A, Class B, and Class C?",
          options: [
            "Class A: 1-126, Class B: 128-191, Class C: 192-223",
            "Class A: 0-127, Class B: 128-192, Class C: 193-224",
            "Class A: 1-127, Class B: 128-223, Class C: 224-239",
            "Class A: 10-126, Class B: 172-191, Class C: 192-255"
          ],
          answer: 0,
          explanation: "Slide 11: Class A covers 1.0.0.0-126.255.255.255, Class B covers 128.0.0.0-191.255.255.255, and Class C covers 192.0.0.0-223.255.255.255."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "How are IPv4 Class D (224.0.0.0-239.255.255.255) and Class E (240.0.0.0-255.255.255.254) labeled?",
          options: [
            "Class D is Multicast; Class E is Reserved",
            "Class D is Private LAN; Class E is Public WAN",
            "Class D is Broadcast; Class E is Loopback",
            "Class D is Tunneling; Class E is Link-Local"
          ],
          answer: 0,
          explanation: "Slide 11: The IPv4 class table designates Class D (224.0.0.0-239.255.255.255) as Multicast and Class E (240.0.0.0-255.255.255.254) as Reserved."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "How does NAT translate packets between an inside LAN and an outside public network?",
          options: [
            "Maps local IP and source port to public IP and port",
            "Encapsulates IPv4 inside 128-bit IPv6 headers",
            "Assigns every LAN client a Class D multicast ID",
            "Converts decimal octets into 64-bit EUI-64 hex"
          ],
          answer: 0,
          explanation: "Slide 12 & 13: NAT records local IP addresses and source ports alongside outside public IP addresses and mapped ports in a translation table."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "In the IPv6 global address hierarchy diagram, what are the /32, /48, and /64 prefixes?",
          options: [
            "/32 ISP Prefix, /48 Customer Site, /64 LAN Prefix",
            "/08 ISP Prefix, /16 Customer Site, /24 LAN Prefix",
            "/16 ISP Prefix, /32 Customer Site, /48 LAN Prefix",
            "/48 ISP Prefix, /64 Customer Site, /96 LAN Prefix"
          ],
          answer: 0,
          explanation: "Slide 19: The IPv6 global prefix diagram shows /32 for the ISP Prefix, /48 for the Customer Site Prefix, and /64 for the LAN Prefix."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "How do Stateless and Stateful IPv6 address configurations differ?",
          options: [
            "Stateless needs no tracking server; Stateful uses DHCPv6",
            "Stateless uses manual typing; Stateful uses ARP frames",
            "Stateless relies on NAT tables; Stateful drops multicast",
            "Stateless skips IPsec; Stateful skips router hops"
          ],
          answer: 0,
          explanation: "Slide 21: Stateless configuration assigns an IPv6 address without a server tracking it, while Stateful uses a DHCPv6 server to track addresses."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "How do IPv6 fragmentation and neighboring-node discovery differ from IPv4?",
          options: [
            "Only sending hosts fragment; Neighbor Discovery replaces ARP",
            "Routers fragment all packets; IGMP replaces broadcast ARP",
            "Both hosts and routers fragment; PTR records replace ARP",
            "Routers fragment at every hop; DHCPv6 replaces ARP"
          ],
          answer: 0,
          explanation: "Slide 24, 26 & 27: IPv6 performs fragmentation only at the sending host (not routers) and uses Neighbor Discovery instead of broadcast ARP."
        },
        {
          week: "W10",
          badge: "WEEK 10 · IPv4 & IPv6",
          question: "Which DNS records, reverse zones, and minimum packet sizes match IPv4 and IPv6?",
          options: [
            "IPv4: A, IN-ADDR.ARPA, 576B; IPv6: AAAA, IP6.ARPA, 1280B",
            "IPv4: AAAA, IP6.ARPA, 1280B; IPv6: A, IN-ADDR.ARPA, 576B",
            "IPv4: PTR, IP6.ARPA, 1500B; IPv6: MX, IN-ADDR.ARPA, 576B",
            "IPv4: A, IP6.ARPA, 576B; IPv6: AAAA, IN-ADDR.ARPA, 1280B"
          ],
          answer: 0,
          explanation: "Slide 26 & 27: IPv4 uses A records, IN-ADDR.ARPA, and a 576-byte minimum packet size; IPv6 uses AAAA records, IP6.ARPA, and a 1280-byte minimum packet size."
        },

        // ---------------- WEEK 11: WIRELESS TECHNOLOGY (15) ----------------
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "Why is calling a setup a 'wireless environment' often misleading in networking?",
          options: [
            "Wireless gear links to cabled parts in a hybrid network",
            "Wireless clients need physical wires for WAN access",
            "Wireless routers cannot reach public ISP backbones",
            "Wireless links only run inside shielded copper pipes"
          ],
          answer: 0,
          explanation: "Slide 3: Most wireless networks include wireless devices talking to a cabled network in a mixed component network called a hybrid network."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "Which settings are highlighted in Slide 6 as strong fits for wireless connectivity?",
          options: [
            "Historic buildings hard to cable and mobile hospital staff",
            "Subsea cable vaults and fixed ocean repeater stations",
            "High-voltage grid yards with permanent fiber runs",
            "Static server cages with locked patch panels"
          ],
          answer: 0,
          explanation: "Slide 6: Wireless fits busy lobbies, moving staff like hospital doctors and nurses, isolated buildings, shifting departments, and historic structures."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "What are the frequency band, max data rate, and indoor range of IEEE 802.11b?",
          options: [
            "2.4 GHz band, 11 Mbps max rate, and 150 ft indoor range",
            "5.0 GHz band, 54 Mbps max rate, and 075 ft indoor range",
            "2.4 GHz band, 54 Mbps max rate, and 300 ft indoor range",
            "60.0 GHz band, 7 Gbps max rate, and 035 ft indoor range"
          ],
          answer: 0,
          explanation: "Slide 7: IEEE 802.11b uses 2.4 GHz radio waves, delivers up to 11 Mbps, reaches 150 ft indoors, and has weak security."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "How does IEEE 802.11a compare to IEEE 802.11b in speed, range, and compatibility?",
          options: [
            "Up to 5 GHz, 54 Mbps, 75 ft indoor range, not 802.11b compatible",
            "Up to 2.4 GHz, 11 Mbps, 150 ft indoor range, 802.11b compatible",
            "Up to 60 GHz, 7 Gbps, 35 ft room range, built-in AES security",
            "Up to 900 MHz, 300 Mbps, 3000 m range, Bluetooth compatible"
          ],
          answer: 0,
          explanation: "Slide 8: 802.11a runs up to 5 GHz at up to 54 Mbps, has a shorter 75 ft indoor range, costs more than 802.11b, and is not backward compatible with 802.11b."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "What key features characterize IEEE 802.11g in Slide 9?",
          options: [
            "2.4 GHz, 54 Mbps, 150 ft range, 802.11b compatible, WPA",
            "5.0 GHz, 1.3 Gbps, 75 ft range, 60 GHz beamforming, WEP",
            "60 GHz, 7 Gbps, 35 ft range, laser line-of-sight, RSN",
            "900 MHz, 11 Mbps, 3000 m range, open link, CDPD"
          ],
          answer: 0,
          explanation: "Slide 9: IEEE 802.11g operates at 2.4 GHz up to 54 Mbps with a 150 ft indoor range, 802.11b backward compatibility, and WPA security."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "Which standard replaced weak WEP encryption with AES and Robust Security Network (RSN)?",
          options: [
            "IEEE 802.11i specification",
            "IEEE 802.11r specification",
            "IEEE 802.11ad specification",
            "IEEE 802.11b specification"
          ],
          answer: 0,
          explanation: "Slide 10: 802.11i replaced WEP—which had known security flaws—by adopting AES with Robust Security Network (RSN) features."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "Which technology helped IEEE 802.11n ('Wireless N', ratified in 2009) reach up to 300 Mbps?",
          options: [
            "MIMO multiple antennas and signals with 802.11b/g support",
            "Single-frequency narrowband radio with steel wall bounce",
            "Focused infrared beams shielded from indoor room lights",
            "Carrier-managed compulsory VPN tunnels over leased lines"
          ],
          answer: 0,
          explanation: "Slide 11: Ratified in 2009, 802.11n uses MIMO technology with multiple antennas/signals for up to 300 Mbps and stays backward-compatible with 802.11b/g."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "What defines IEEE 802.11ac and its Wave 2 upgrade in Slides 12 and 13?",
          options: [
            "5 GHz only, 80/160 MHz channels, beamforming; Wave 2 adds MU-MIMO",
            "2.4 GHz only, 20 MHz channels, WEP encryption; Wave 2 caps 11 Mbps",
            "60 GHz only, 7 Gbps peak, line-of-sight laser; Wave 2 adds 3000 m",
            "900 MHz only, analog voice slots, CDPD; Wave 2 caps 35 ft WPAN"
          ],
          answer: 0,
          explanation: "Slide 12 & 13: 802.11ac operates only at 5 GHz with 80/160 MHz channels and beamforming, and Wave 2 adds MU-MIMO up to 6.93 Gbps."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "What are the distinct roles of IEEE 802.11ad and IEEE 802.11r?",
          options: [
            "802.11ad uses 60 GHz up to 7 Gbps; 802.11r aids VoWiFi roaming",
            "802.11ad uses 2.4 GHz up to 11 Mbps; 802.11r replaces IPsec",
            "802.11ad pairs mice under 35 ft; 802.11r sends satellite TV",
            "802.11ad replaces WAP radios; 802.11r adds 152-bit WEP"
          ],
          answer: 0,
          explanation: "Slide 13 & 14: 802.11ad operates at 60 GHz with theoretical speeds up to 7 Gbps, while 802.11r (Fast BSS Transition) supports VoWiFi handoffs."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "What are the two main components of a Wireless LAN (WLAN) listed on Slide 16?",
          options: [
            "Wireless-enabled client (Wireless NIC) and Access Point (WAP)",
            "VPN concentrator appliance and optical wavelength splitter",
            "Bluetooth host controller and solar laser beam receiver",
            "Cellular base tower and enterprise AAA accounting server"
          ],
          answer: 0,
          explanation: "Slide 16: A WLAN relies on a wireless LAN-enabled client (Wireless NIC) and an access point (WAP) or transceiver."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "Which wireless network type links two pre-existing networks across buildings via a wireless bridge?",
          options: [
            "Extended LAN linking separate building networks wirelessly",
            "WPAN linking personal Bluetooth gear within 35 feet",
            "CDPD sending packet data over idle analog voice slots",
            "Compulsory VPN tunnel managed by a carrier provider"
          ],
          answer: 0,
          explanation: "Slide 17: An Extended LAN uses a wireless bridge to connect two pre-existing networks across different buildings without cable."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "What are the range and key parts of a WPAN (Wireless Personal/Private Area Network)?",
          options: [
            "Under 35 ft Bluetooth ad hoc link with host controller & radio",
            "Wide-area cellular and satellite network via public carriers",
            "3000-meter single-frequency radio link between buildings",
            "Encrypted site-to-site tunnel joining branch LAN offices"
          ],
          answer: 0,
          explanation: "Slide 20 & 21: A WPAN is a short-range (<35 ft) ad hoc Bluetooth network for a person or small group using a host controller and Bluetooth radio."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "Why do infrared wireless networks need strong transmission signals?",
          options: [
            "Weak infrared beams face interference from light like sunlight",
            "Infrared signals drift off channel across 3000-meter hops",
            "Infrared links need frequency-hopping keys to stay in sync",
            "Infrared light bounces off steel studs and causes loops"
          ],
          answer: 0,
          explanation: "Slide 22: Infrared networks use an infrared light beam and require strong signals because weak ones suffer interference from light such as sunlight."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "How do LASER transmission and Narrowband radio transmission differ in Slides 23 and 24?",
          options: [
            "LASER needs line-of-sight; Narrowband reaches 3000 m but fades in steel",
            "LASER reaches 3000 m through walls; Narrowband fails in sunlight",
            "Both require line-of-sight within 35 ft over Bluetooth radios",
            "Neither is affected by obstacles or structural attenuation"
          ],
          answer: 0,
          explanation: "Slide 23 & 24: LASER requires a direct line of sight (blocked if broken), while Narrowband radio reaches 3000 m (9842 ft) without line of sight but attenuates in steel and load-bearing walls."
        },
        {
          week: "W11",
          badge: "WEEK 11 · WIRELESS",
          question: "How does Spread-Spectrum radio transmission protect data as it hops across frequencies?",
          options: [
            "Synchronized frequency hops; tapping requires the hopping algorithm",
            "Locks onto one narrow channel with fixed line-of-sight focus",
            "Sends plain text over idle public analog voice channels",
            "Swaps wireless adapters for wired hub links between rooms"
          ],
          answer: 0,
          explanation: "Slide 26 & 27: Spread-spectrum hops across frequencies on synchronized timing, adding built-in security unless the frequency-hopping algorithm is known."
        },

        // ---------------- WEEK 12: OTHER LAN / VPNs (15) ----------------
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "How does a Virtual Private Network (VPN) build a private link over public infrastructure?",
          options: [
            "Uses public links (Internet/ISP POP) as an encrypted tunnel",
            "Leases isolated physical fiber with no public routers",
            "Connects nearby Bluetooth devices inside a 35-foot room",
            "Replaces IP routing with 60 GHz wireless line-of-sight"
          ],
          answer: 0,
          explanation: "Slide 3: A VPN uses public transmission (the Internet or an ISP POP backbone) as a tunnel and encrypts traffic to block spying or interception."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "Which three types of VPNs are covered in Slide 6?",
          options: [
            "Remote-Access (VPDN), Site-to-Site Intranet, Site-to-Site Extranet",
            "Stateless Tunnel, Stateful Tunnel, Broadcast Multicast Tunnel",
            "Infrared Link, Laser Link, Spread-Spectrum Radio Link",
            "Class A VPN, Class B VPN, Class C NAT VPN"
          ],
          answer: 0,
          explanation: "Slide 6: The three VPN types are Remote-Access VPN (user-to-LAN / VPDN), Site-to-Site Intranet VPN (LAN-to-LAN), and Site-to-Site Extranet VPN (LAN-to-LAN)."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "How do Site-to-Site Intranet VPNs and Site-to-Site Extranet VPNs differ?",
          options: [
            "Intranet joins one firm's LANs; Extranet links partners/suppliers",
            "Intranet uses public Wi-Fi only; Extranet uses leased lines only",
            "Intranet is for mobile users; Extranet is for home printers",
            "Intranet skips encryption; Extranet turns off firewalls"
          ],
          answer: 0,
          explanation: "Slide 6 & 7: An Intranet VPN connects a company's own locations into one private network, while an Extranet VPN links LANs with partners, suppliers, or customers."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "Which three protocols power the vast majority of VPNs according to Slide 8?",
          options: [
            "PPTP (built into Windows), L2TP (Cisco rival), and IPsec",
            "ICMP, IGMP, and Neighbor Discovery Protocol (NDP)",
            "HTTP, FTP, and Simple Mail Transfer Protocol (SMTP)",
            "802.11b, 802.11g, and 802.11ac Wave 2"
          ],
          answer: 0,
          explanation: "Slide 8: PPTP (widely built into Windows), L2TP (original competitor to PPTP, prominent in Cisco), and IPsec power most VPNs."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "What is the difference between IPsec Tunnel mode and IPsec Transport mode?",
          options: [
            "Tunnel encrypts header and payload; Transport encrypts payload only",
            "Tunnel encrypts payload only; Transport encrypts header and payload",
            "Tunnel encrypts MACs only; Transport leaves payload in clear",
            "Tunnel works only on LANs; Transport works only on WANs"
          ],
          answer: 0,
          explanation: "Slide 9: IPsec Tunnel mode encrypts both the header and payload of each packet, whereas Transport mode encrypts only the payload."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "How do Voluntary tunneling and Compulsory tunneling differ in Slide 10?",
          options: [
            "Voluntary is client-managed; Compulsory is carrier-managed",
            "Voluntary is unencrypted; Compulsory uses 152-bit WEP",
            "Voluntary links branch LANs; Compulsory links home mice",
            "Voluntary uses IPv6 only; Compulsory uses Class E only"
          ],
          answer: 0,
          explanation: "Slide 10: Voluntary tunneling is managed by the VPN client, whereas compulsory tunneling is managed by the carrier network provider."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "Which three protocol roles are required for VPN tunneling in Slide 12?",
          options: [
            "Passenger protocol, Encapsulating protocol, Carrier protocol",
            "Application layer, Session layer, Physical copper cable",
            "Source address, TTL hop count, Checksum trailer",
            "AAA server, Firewall rule, Wireless access point"
          ],
          answer: 0,
          explanation: "Slide 12: Tunneling uses a Passenger protocol (original data), an Encapsulating protocol (GRE, IPsec, L2F, PPTP, L2TP), and a Carrier protocol."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "How does a VPN packet travel across Internet routers and get read at the destination?",
          options: [
            "Encrypted inner packet rides in clear outer packet; stripped at end",
            "Clear inner packet rides in encrypted outer packet; MAC routed",
            "No outer header is added; every router decrypts the payload",
            "Encrypted packets skip routers using direct laser beams"
          ],
          answer: 0,
          explanation: "Slide 13: The encrypted packet is placed inside an unencrypted outer packet for routing, and at the destination the outer packet is removed and the inner packet decrypted."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "Which four security elements are listed on Slide 14 for a well-designed VPN?",
          options: [
            "Firewalls, Encryption, IPsec, and an AAA Server",
            "WEP keys, Hub repeaters, ARP broadcasts, and NAT",
            "Laser beams, Infrared eyes, POP hubs, and CDPD",
            "TTL counters, ECN flags, PTR records, and Bridges"
          ],
          answer: 0,
          explanation: "Slide 14: A well-designed VPN relies on Firewalls, Encryption, IPsec, and an AAA Server to secure connections and data."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "What do Slides 15 and 16 state about Cisco 1700 routers and VPN Concentrators?",
          options: [
            "Cisco IOS adds firewall to 1700s; Concentrators scale to 10,000 users",
            "Add-on cards add firewall to 1700s; Concentrators cap at 50 users",
            "External WAPs add firewall to 1700s; Concentrators serve 1 PC",
            "IOS patches add IPv6 only; Concentrators cap at 254 LAN hosts"
          ],
          answer: 0,
          explanation: "Slide 15 & 16: Cisco 1700 routers can gain firewall features via Cisco IOS, and Cisco VPN Concentrators support models from 100 up to 10,000 simultaneous remote users."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "What are the two main advantages of VPNs emphasized in Slide 18?",
          options: [
            "Cost savings over leased lines and scalability as branches grow",
            "Zero ISP dependency and guaranteed zero packet delay",
            "Unencrypted broadcasts and 35-foot WPAN mobility",
            "No authentication servers and no firewall rules needed"
          ],
          answer: 0,
          explanation: "Slide 18: The two main advantages of VPNs are cost savings (avoiding costly long-distance leased lines) and scalability as company branches grow."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "Which disadvantage is noted on Slide 19 for VPN deployments?",
          options: [
            "Stability depends on Internet stability; standards may clash",
            "Costs rise steeply per user versus short-range Bluetooth",
            "VPN tunnels cannot cross ISP Point of Presence links",
            "VPNs block encryption between laptops and servers"
          ],
          answer: 0,
          explanation: "Slide 19: VPN stability depends largely on Internet stability outside an organization's control, and differing VPN technologies may not interoperate due to immature standards."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "Why do VPNs deliver greater cost savings as an organization adds more branch offices?",
          options: [
            "Extra leased lines raise cost steeply; VPNs use Internet links",
            "Leased lines need AAA servers; VPNs need no security care",
            "Branches talk via 35-ft WPANs instead of WAN circuits",
            "VPNs replace all routers with passive Ethernet hubs"
          ],
          answer: 0,
          explanation: "Slide 18: Buying extra long-distance leased lines increases cost steeply as branches expand, whereas VPNs use broadband/Internet links for private tunneling."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "What is the primary function of a VPN Concentrator shown in Slides 16 and 17?",
          options: [
            "Provides encrypted tunnel access with strong encryption & auth",
            "Acts as a 35-foot Bluetooth host controller for mice",
            "Replaces DNS servers with static IN-ADDR.ARPA tables",
            "Boosts narrowband radio across 3000-meter steel walls"
          ],
          answer: 0,
          explanation: "Slide 16 & 17: A VPN Concentrator lets users access corporate or other networks over the Internet through an encrypted tunnel with strong encryption and authentication."
        },
        {
          week: "W12",
          badge: "WEEK 12 · OTHER LAN / VPN",
          question: "Why must teams take proper security precautions before deploying a VPN?",
          options: [
            "Traffic crosses public lines where weak setup risks exposure",
            "Public routers automatically strip encryption from packets",
            "VPN protocols cannot encrypt data unless firewalls are off",
            "Tunnel protocols fail whenever AAA authentication is active"
          ],
          answer: 0,
          explanation: "Slide 14 & 19: Because VPN traffic traverses public lines, strong security knowledge and proper precautions (firewalls, encryption, IPsec, AAA) are essential before deployment."
        }
      ];

      /* =====================================================================
         3. CONTINUOUS KURZGESAGT COSMIC + @BREAKDOWN 6-LAYER ISOMETRIC CANVAS
         ===================================================================== */
      var canvas = document.getElementById("bgCanvas");
      var ctx = null;
      try {
        ctx = canvas ? canvas.getContext("2d") : null;
      } catch (err) {
        ctx = null;
      }

      var viewW = 0;
      var viewH = 0;
      var dpr = 1;
      var animTime = 0;
      var pulseBoost = 0;
      var stars = [];
      var cosmicNodes = [];
      var cosmicLinks = [];
      var dataCapsules = [];

      var breakdownLayers = [
        { code: "01", title: "COVER / HEADER",    color: "#22d3ee", yOffset: -92 },
        { code: "02", title: "PROTOCOL / RADIO",  color: "#34d399", yOffset: -55 },
        { code: "03", title: "ROUTING / ENCRYPT", color: "#fbbf24", yOffset: -18 },
        { code: "04", title: "LOGIC / CORE",      color: "#a78bfa", yOffset:  19 },
        { code: "05", title: "POWER / TUNNEL",    color: "#fb7185", yOffset:  56 },
        { code: "06", title: "BASE / CHASSIS",    color: "#38bdf8", yOffset:  93 }
      ];

      function initCanvasScene() {
        if (!canvas || !ctx) return;
        dpr = Math.min(window.devicePixelRatio || 1, 2);
        viewW = Math.max(window.innerWidth || document.documentElement.clientWidth || 800, 320);
        viewH = Math.max(window.innerHeight || document.documentElement.clientHeight || 600, 320);

        canvas.width = Math.round(viewW * dpr);
        canvas.height = Math.round(viewH * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

        // Twinkling four-point and small stars
        stars = [];
        var starTotal = Math.min(70, Math.floor((viewW * viewH) / 17000));
        for (var i = 0; i < starTotal; i++) {
          stars.push({
            x: (Math.sin(i * 12.9898) * 0.5 + 0.5) * viewW,
            y: (Math.sin(i * 78.233) * 0.5 + 0.5) * viewH,
            r: (i % 3) + 1.2,
            phase: i * 0.73,
            fourPoint: i % 4 === 0,
            color: i % 5 === 0 ? "#fde68a" : (i % 2 === 0 ? "#c4b5fd" : "#bae6fd")
          });
        }

        // Kurzgesagt planetary network nodes around the perimeter
        var specs = [
          { nx: 0.11, ny: 0.22, rad: 28, color: "#22d3ee", tag: "IPv4" },
          { nx: 0.89, ny: 0.20, rad: 32, color: "#fbbf24", tag: "IPv6" },
          { nx: 0.10, ny: 0.78, rad: 30, color: "#34d399", tag: "802.11" },
          { nx: 0.90, ny: 0.79, rad: 31, color: "#fb7185", tag: "VPN" },
          { nx: 0.50, ny: 0.10, rad: 20, color: "#a78bfa", tag: "POP" },
          { nx: 0.24, ny: 0.52, rad: 18, color: "#38bdf8", tag: "NAT" },
          { nx: 0.76, ny: 0.50, rad: 19, color: "#34d399", tag: "WAP" },
          { nx: 0.50, ny: 0.91, rad: 21, color: "#fbbf24", tag: "AAA" }
        ];

        var scaleFactor = viewW < 640 ? 0.72 : 1;
        cosmicNodes = specs.map(function (s, idx) {
          return {
            baseX: s.nx * viewW,
            baseY: s.ny * viewH,
            x: s.nx * viewW,
            y: s.ny * viewH,
            r: s.rad * scaleFactor,
            color: s.color,
            tag: s.tag,
            phase: idx * 1.1
          };
        });

        cosmicLinks = [
          [0, 4], [4, 1], [0, 5], [5, 2], [5, 6],
          [6, 1], [6, 3], [2, 7], [7, 3], [0, 2], [1, 3]
        ];

        dataCapsules = [];
        var palette = ["#22d3ee", "#fbbf24", "#34d399", "#fb7185", "#c084fc"];
        for (var c = 0; c < 18; c++) {
          dataCapsules.push({
            linkIdx: c % cosmicLinks.length,
            t: (c * 0.19) % 1,
            speed: 0.0022 + (c % 5) * 0.0005,
            dir: c % 2 === 0 ? 1 : -1,
            color: palette[c % palette.length]
          });
        }
      }

      function drawRoundedSlab(pts, fillStyle, strokeStyle, lineWidth) {
        if (!ctx || !pts || pts.length < 4) return;
        ctx.beginPath();
        ctx.moveTo(pts[0].x, pts[0].y);
        for (var i = 1; i < pts.length; i++) {
          ctx.lineTo(pts[i].x, pts[i].y);
        }
        ctx.closePath();
        ctx.fillStyle = fillStyle;
        ctx.fill();
        if (strokeStyle) {
          ctx.strokeStyle = strokeStyle;
          ctx.lineWidth = lineWidth || 1.5;
          ctx.stroke();
        }
      }

      function drawBackgroundBreakdown(t) {
        if (!ctx) return;

        // Smooth cycle between assembled (0.28) and exploded (1.0)
        var cycle = 0.5 - 0.5 * Math.cos(t * 0.016);
        var explodeSpread = 0.34 + 0.66 * cycle;
        var yaw = t * 0.0045;
        var cosY = Math.cos(yaw);
        var sinY = Math.sin(yaw);

        var centerX = viewW * 0.5;
        var centerY = viewH * 0.5;
        var unitScale = Math.min(viewW, viewH) < 640 ? 0.72 : 1.0;
        var halfW = 78 * unitScale;
        var halfD = 46 * unitScale;
        var slabThick = 6 * unitScale;

        function isoProject(lx, ly, lz) {
          var rx = lx * cosY - lz * sinY;
          var rz = lx * sinY + lz * cosY;
          return {
            x: centerX + rx * unitScale,
            y: centerY + (rz * 0.52 - ly) * unitScale
          };
        }

        ctx.save();
        ctx.globalAlpha = 0.32;

        for (var idx = 0; idx < breakdownLayers.length; idx++) {
          var layer = breakdownLayers[idx];
          // Staggered vertical spring-like offset per layer
          var stagger = Math.sin(t * 0.025 - idx * 0.55) * 4 * explodeSpread;
          var liftY = layer.yOffset * explodeSpread + stagger;
          var topY = liftY + slabThick * 0.5;
          var botY = liftY - slabThick * 0.5;

          var topCorners = [
            isoProject(-halfW, topY, -halfD),
            isoProject( halfW, topY, -halfD),
            isoProject( halfW, topY,  halfD),
            isoProject(-halfW, topY,  halfD)
          ];
          var botCorners = [
            isoProject(-halfW, botY, -halfD),
            isoProject( halfW, botY, -halfD),
            isoProject( halfW, botY,  halfD),
            isoProject(-halfW, botY,  halfD)
          ];

          // Draw visible isometric side faces for depth
          for (var e = 0; e < 4; e++) {
            var next = (e + 1) % 4;
            var sideFace = [topCorners[e], topCorners[next], botCorners[next], botCorners[e]];
            drawRoundedSlab(
              sideFace,
              "rgba(24, 16, 74, 0.72)",
              layer.color,
              1.15
            );
          }

          // Top plate
          drawRoundedSlab(
            topCorners,
            "rgba(36, 24, 102, 0.55)",
            layer.color,
            1.5
          );

          // Center dot on top plate
          var midPt = isoProject(0, topY, 0);
          ctx.beginPath();
          ctx.arc(midPt.x, midPt.y, 3 * unitScale, 0, Math.PI * 2);
          ctx.fillStyle = layer.color;
          ctx.fill();

          // Thin leader line + accent dot + 01-06 mono label
          var onLeft = idx % 2 === 0;
          var anchor = topCorners[onLeft ? 3 : 1];
          var elbowX = anchor.x + (onLeft ? -32 : 32) * unitScale;
          var elbowY = anchor.y - 5 * unitScale;
          var tipX = elbowX + (onLeft ? -22 : 22) * unitScale;

          ctx.beginPath();
          ctx.moveTo(anchor.x, anchor.y);
          ctx.lineTo(elbowX, elbowY);
          ctx.lineTo(tipX, elbowY);
          ctx.strokeStyle = layer.color;
          ctx.lineWidth = 1.15;
          ctx.stroke();

          ctx.beginPath();
          ctx.arc(anchor.x, anchor.y, 2.5 * unitScale, 0, Math.PI * 2);
          ctx.fillStyle = layer.color;
          ctx.fill();

          ctx.font = "700 " + Math.max(9, Math.round(10 * unitScale)) + "px ui-monospace, SFMono-Regular, Menlo, monospace";
          ctx.fillStyle = layer.color;
          ctx.textAlign = onLeft ? "right" : "left";
          ctx.textBaseline = "middle";
          ctx.fillText(
            layer.code + " " + layer.title,
            tipX + (onLeft ? -5 : 5) * unitScale,
            elbowY
          );
        }

        ctx.restore();
      }

      function renderCanvasFrame() {
        try {
          if (!ctx || !viewW || !viewH) return;
          animTime += 1;
          if (pulseBoost > 0.01) {
            pulseBoost *= 0.93;
          } else {
            pulseBoost = 0;
          }

          // 1. Deep navy-purple Kurzgesagt vertical gradient
          var bgGrad = ctx.createLinearGradient(0, 0, 0, viewH);
          bgGrad.addColorStop(0, "#140c3f");
          bgGrad.addColorStop(1, "#0c0830");
          ctx.fillStyle = bgGrad;
          ctx.fillRect(0, 0, viewW, viewH);

          // 2. Subtle radial violet/indigo nebula clouds
          var neb1 = ctx.createRadialGradient(viewW * 0.22, viewH * 0.25, 10, viewW * 0.22, viewH * 0.25, viewW * 0.45);
          neb1.addColorStop(0, "rgba(124, 58, 237, 0.16)");
          neb1.addColorStop(1, "rgba(12, 8, 48, 0)");
          ctx.fillStyle = neb1;
          ctx.fillRect(0, 0, viewW, viewH);

          var neb2 = ctx.createRadialGradient(viewW * 0.78, viewH * 0.72, 10, viewW * 0.78, viewH * 0.72, viewW * 0.42);
          neb2.addColorStop(0, "rgba(34, 211, 238, 0.10)");
          neb2.addColorStop(1, "rgba(12, 8, 48, 0)");
          ctx.fillStyle = neb2;
          ctx.fillRect(0, 0, viewW, viewH);

          // 3. Twinkling four-point and small stars
          for (var s = 0; s < stars.length; s++) {
            var st = stars[s];
            var alpha = 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(animTime * 0.03 + st.phase));
            ctx.save();
            ctx.globalAlpha = alpha;
            ctx.fillStyle = st.color;
            if (st.fourPoint) {
              var sz = st.r * 2.2;
              ctx.beginPath();
              ctx.moveTo(st.x, st.y - sz);
              ctx.quadraticCurveTo(st.x, st.y, st.x + sz, st.y);
              ctx.quadraticCurveTo(st.x, st.y, st.x, st.y + sz);
              ctx.quadraticCurveTo(st.x, st.y, st.x - sz, st.y);
              ctx.quadraticCurveTo(st.x, st.y, st.x, st.y - sz);
              ctx.fill();
            } else {
              ctx.beginPath();
              ctx.arc(st.x, st.y, st.r, 0, Math.PI * 2);
              ctx.fill();
            }
            ctx.restore();
          }

          // 4. Update node float positions
          for (var n = 0; n < cosmicNodes.length; n++) {
            var nd = cosmicNodes[n];
            nd.x = nd.baseX + Math.sin(animTime * 0.015 + nd.phase) * 9;
            nd.y = nd.baseY + Math.cos(animTime * 0.012 + nd.phase) * 7;
          }

          // 5. Curved network links between nodes
          var curves = [];
          for (var l = 0; l < cosmicLinks.length; l++) {
            var pair = cosmicLinks[l];
            var nA = cosmicNodes[pair[0]];
            var nB = cosmicNodes[pair[1]];
            var mx = (nA.x + nB.x) * 0.5;
            var my = (nA.y + nB.y) * 0.5;
            var dx = nB.x - nA.x;
            var dy = nB.y - nA.y;
            var dist = Math.hypot(dx, dy) || 1;
            var bend = (l % 2 === 0 ? 1 : -1) * 26;
            var cpX = mx - (dy / dist) * bend;
            var cpY = my + (dx / dist) * bend;

            ctx.save();
            ctx.beginPath();
            ctx.moveTo(nA.x, nA.y);
            ctx.quadraticCurveTo(cpX, cpY, nB.x, nB.y);
            ctx.strokeStyle = "rgba(148, 132, 255, 0.22)";
            ctx.lineWidth = 2;
            if (l % 3 === 1) ctx.setLineDash([6, 7]);
            ctx.stroke();
            ctx.restore();

            curves.push({ nA: nA, cpX: cpX, cpY: cpY, nB: nB });
          }

          // 6. Integrated @breakdown 6-layer isometric animation in background
          drawBackgroundBreakdown(animTime);

          // 7. Animated glowing data capsules traveling along curved paths
          var speedMult = 1 + pulseBoost * 1.4;
          for (var p = 0; p < dataCapsules.length; p++) {
            var cap = dataCapsules[p];
            cap.t += cap.speed * cap.dir * speedMult;
            if (cap.t > 1) cap.t = 0;
            if (cap.t < 0) cap.t = 1;

            var crv = curves[cap.linkIdx];
            if (!crv) continue;
            var inv = 1 - cap.t;
            var px = inv * inv * crv.nA.x + 2 * inv * cap.t * crv.cpX + cap.t * cap.t * crv.nB.x;
            var py = inv * inv * crv.nA.y + 2 * inv * cap.t * crv.cpY + cap.t * cap.t * crv.nB.y;

            ctx.save();
            ctx.beginPath();
            ctx.arc(px, py, 4.2 + pulseBoost * 2.2, 0, Math.PI * 2);
            ctx.fillStyle = cap.color;
            ctx.shadowColor = cap.color;
            ctx.shadowBlur = 10 + pulseBoost * 10;
            ctx.fill();
            ctx.restore();
          }

          // 8. Flat-vector circular network nodes with soft halo & shadow crescent
          for (var k = 0; k < cosmicNodes.length; k++) {
            var node = cosmicNodes[k];
            var rad = node.r * (1 + pulseBoost * 0.08);

            ctx.save();
            // Soft outer halo
            ctx.beginPath();
            ctx.arc(node.x, node.y, rad + 6, 0, Math.PI * 2);
            ctx.fillStyle = "rgba(167, 139, 250, 0.12)";
            ctx.fill();

            // Main disc
            ctx.beginPath();
            ctx.arc(node.x, node.y, rad, 0, Math.PI * 2);
            ctx.fillStyle = node.color;
            ctx.fill();

            // One-sided shadow crescent
            ctx.beginPath();
            ctx.arc(node.x + rad * 0.24, node.y + rad * 0.22, rad * 0.92, 0, Math.PI * 2);
            ctx.fillStyle = "rgba(12, 8, 48, 0.34)";
            ctx.fill();

            // Inner ring & label
            ctx.beginPath();
            ctx.arc(node.x, node.y, rad * 0.68, 0, Math.PI * 2);
            ctx.fillStyle = "rgba(20, 12, 63, 0.68)";
            ctx.fill();

            ctx.font = "800 " + Math.max(9, Math.round(rad * 0.36)) + "px ui-monospace, SFMono-Regular, Menlo, monospace";
            ctx.fillStyle = "#f8fafc";
            ctx.textAlign = "center";
            ctx.textBaseline = "middle";
            ctx.fillText(node.tag, node.x, node.y);
            ctx.restore();
          }
        } catch (err) {
          // Canvas error guarded so foreground UI always stays crisp and visible
        }
      }

      function loopCanvas() {
        renderCanvasFrame();
        window.requestAnimationFrame(loopCanvas);
      }

      try {
        initCanvasScene();
        renderCanvasFrame();
        window.addEventListener("resize", function () {
          initCanvasScene();
          renderCanvasFrame();
        });
        window.requestAnimationFrame(loopCanvas);
      } catch (err) {
        // Fallback if canvas initialization fails
      }

      /* =====================================================================
         4. QUIZ GAME STATE & UI CONTROLLER
         ===================================================================== */
      var startScreen = document.getElementById("startScreen");
      var quizScreen = document.getElementById("quizScreen");
      var resultScreen = document.getElementById("resultScreen");

      var bestScoreVal = document.getElementById("bestScoreVal");
      var bestStreakVal = document.getElementById("bestStreakVal");
      var liveHud = document.getElementById("liveHud");
      var liveScoreVal = document.getElementById("liveScoreVal");
      var liveProgressVal = document.getElementById("liveProgressVal");
      var soundBtn = document.getElementById("soundBtn");
      var soundLabel = document.getElementById("soundLabel");

      var topicGroup = document.getElementById("topicGroup");
      var countGroup = document.getElementById("countGroup");
      var availableCountHint = document.getElementById("availableCountHint");
      var startQuizBtn = document.getElementById("startQuizBtn");

      var qBadge = document.getElementById("qBadge");
      var qCounter = document.getElementById("qCounter");
      var progressBar = document.getElementById("progressBar");
      var questionText = document.getElementById("questionText");
      var optionsList = document.getElementById("optionsList");
      var explanationCard = document.getElementById("explanationCard");
      var explanationTitle = document.getElementById("explanationTitle");
      var explanationBody = document.getElementById("explanationBody");
      var quitToMenuBtn = document.getElementById("quitToMenuBtn");
      var nextBtn = document.getElementById("nextBtn");

      var resultRankBadge = document.getElementById("resultRankBadge");
      var finalScoreText = document.getElementById("finalScoreText");
      var resultSummaryText = document.getElementById("resultSummaryText");
      var accuracyVal = document.getElementById("accuracyVal");
      var bestRunStreakVal = document.getElementById("bestRunStreakVal");
      var missedVal = document.getElementById("missedVal");
      var reviewList = document.getElementById("reviewList");
      var toggleReviewBtn = document.getElementById("toggleReviewBtn");
      var retryMissedBtn = document.getElementById("retryMissedBtn");
      var playAgainBtn = document.getElementById("playAgainBtn");
      var changeDeckBtn = document.getElementById("changeDeckBtn");

      var selectedTopic = "ALL";
      var selectedCount = 10;
      var deck = [];
      var currentIdx = 0;
      var score = 0;
      var streak = 0;
      var maxRunStreak = 0;
      var correctTotal = 0;
      var answered = false;
      var missedItems = [];
      var lastRunQuestions = [];

      function refreshBestBadge(rec) {
        var data = rec || safeReadStorage();
        bestScoreVal.textContent = String(data.bestScore);
        bestStreakVal.textContent = String(data.bestStreak);
      }

      function getFilteredPool(topic) {
        if (!topic || topic === "ALL") return QUESTION_BANK.slice();
        return QUESTION_BANK.filter(function (q) {
          return q.week === topic;
        });
      }

      function shuffleArray(arr) {
        var copy = arr.slice();
        for (var i = copy.length - 1; i > 0; i--) {
          var j = Math.floor(Math.random() * (i + 1));
          var tmp = copy[i];
          copy[i] = copy[j];
          copy[j] = tmp;
        }
        return copy;
      }

      function updateSetupHint() {
        var poolSize = getFilteredPool(selectedTopic).length;
        availableCountHint.textContent = poolSize + " questions in selected deck";
      }

      function showPanel(target) {
        startScreen.classList.add("hidden");
        quizScreen.classList.add("hidden");
        resultScreen.classList.add("hidden");
        target.classList.remove("hidden");
      }

      function startSession(customQuestions) {
        SoundEngine.click();
        pulseBoost = 0.65;

        var chosen;
        if (Array.isArray(customQuestions) && customQuestions.length > 0) {
          chosen = shuffleArray(customQuestions);
        } else {
          var pool = shuffleArray(getFilteredPool(selectedTopic));
          if (selectedCount === "ALL") {
            chosen = pool;
          } else {
            var limit = Math.min(Number(selectedCount) || 10, pool.length);
            chosen = pool.slice(0, limit);
          }
        }

        lastRunQuestions = chosen.slice();
        deck = chosen;
        currentIdx = 0;
        score = 0;
        streak = 0;
        maxRunStreak = 0;
        correctTotal = 0;
        missedItems = [];

        liveHud.classList.remove("hidden");
        showPanel(quizScreen);
        renderQuestion();
      }

      function renderQuestion() {
        answered = false;
        nextBtn.disabled = true;
        nextBtn.textContent = (currentIdx === deck.length - 1) ? "See Results" : "Next Question";
        explanationCard.classList.add("hidden");
        explanationCard.classList.remove("is-wrong");

        var item = deck[currentIdx];
        qBadge.textContent = item.badge;
        qCounter.textContent = "Question " + (currentIdx + 1) + " of " + deck.length;
        liveScoreVal.textContent = String(score);
        liveProgressVal.textContent = (currentIdx + 1) + "/" + deck.length;

        var pct = ((currentIdx + 1) / deck.length) * 100;
        progressBar.style.width = pct + "%";
        questionText.textContent = item.question;

        // Shuffle answer choices while tracking the right text
        var rightText = item.options[item.answer];
        var shuffledOpts = shuffleArray(item.options);
        var shuffledRightIdx = shuffledOpts.indexOf(rightText);

        optionsList.innerHTML = "";
        var letters = ["A", "B", "C", "D"];

        for (var i = 0; i < shuffledOpts.length; i++) {
          (function (optIndex, optText) {
            var btn = document.createElement("button");
            btn.type = "button";
            btn.className = "option-btn";
            btn.dataset.index = String(optIndex);

            var keySpan = document.createElement("span");
            keySpan.className = "option-key";
            keySpan.textContent = (optIndex + 1) + "·" + letters[optIndex];

            var txtSpan = document.createElement("span");
            txtSpan.textContent = optText;

            btn.appendChild(keySpan);
            btn.appendChild(txtSpan);

            btn.addEventListener("click", function () {
              handleAnswer(optIndex, shuffledRightIdx, rightText, item);
            });

            optionsList.appendChild(btn);
          })(i, shuffledOpts[i]);
        }
      }

      function handleAnswer(pickedIdx, rightIdx, rightText, originalItem) {
        if (answered) return;
        answered = true;
        nextBtn.disabled = false;

        var allBtns = optionsList.querySelectorAll(".option-btn");
        for (var i = 0; i < allBtns.length; i++) {
          allBtns[i].disabled = true;
          var idxNum = Number(allBtns[i].dataset.index);
          if (idxNum === rightIdx) {
            allBtns[i].classList.add("correct");
          } else if (idxNum === pickedIdx && pickedIdx !== rightIdx) {
            allBtns[i].classList.add("wrong");
          }
        }

        explanationCard.classList.remove("hidden");
        explanationBody.textContent = originalItem.explanation;

        if (pickedIdx === rightIdx) {
          streak += 1;
          if (streak > maxRunStreak) maxRunStreak = streak;
          correctTotal += 1;
          var gained = 100 + Math.min(streak - 1, 5) * 20;
          score += gained;
          liveScoreVal.textContent = String(score);
          pulseBoost = 1.0;

          explanationCard.classList.remove("is-wrong");
          explanationTitle.textContent = "Correct  +" + gained + " pts";
          SoundEngine.correct();
        } else {
          streak = 0;
          pulseBoost = 0.35;
          missedItems.push({
            questionObj: originalItem,
            correctAnswerText: rightText
          });

          explanationCard.classList.add("is-wrong");
          explanationTitle.textContent = "Incorrect - Answer: " + rightText;
          SoundEngine.wrong();
        }
      }

      function advanceQuestion() {
        if (!answered) return;
        SoundEngine.click();
        if (currentIdx < deck.length - 1) {
          currentIdx += 1;
          renderQuestion();
        } else {
          finishSession();
        }
      }

      function finishSession() {
        liveHud.classList.add("hidden");
        var updatedBest = safeWriteStorage(score, maxRunStreak);
        refreshBestBadge(updatedBest);
        SoundEngine.finish();

        var totalQ = deck.length || 1;
        var acc = Math.round((correctTotal / totalQ) * 100);

        finalScoreText.textContent = score + " pts";
        resultSummaryText.textContent = "You answered " + correctTotal + " of " + totalQ + " questions correctly.";
        accuracyVal.textContent = acc + "%";
        bestRunStreakVal.textContent = String(maxRunStreak);
        missedVal.textContent = String(missedItems.length);

        if (acc >= 90) {
          resultRankBadge.textContent = "NETWORK ARCHITECT";
        } else if (acc >= 70) {
          resultRankBadge.textContent = "PACKET ENGINEER";
        } else if (acc >= 50) {
          resultRankBadge.textContent = "LINK CADET";
        } else {
          resultRankBadge.textContent = "TRAINING RUN";
        }

        reviewList.innerHTML = "";
        reviewList.classList.add("hidden");
        toggleReviewBtn.textContent = "Review Missed";

        if (missedItems.length > 0) {
          toggleReviewBtn.classList.remove("hidden");
          retryMissedBtn.classList.remove("hidden");
          for (var i = 0; i < missedItems.length; i++) {
            var m = missedItems[i];
            var box = document.createElement("div");
            box.className = "review-item";

            var qEl = document.createElement("p");
            qEl.className = "review-q";
            qEl.textContent = (i + 1) + ". " + m.questionObj.question;

            var aEl = document.createElement("p");
            aEl.className = "review-a";
            aEl.textContent = "Correct: " + m.correctAnswerText;

            var eEl = document.createElement("p");
            eEl.className = "review-exp";
            eEl.textContent = m.questionObj.explanation;

            box.appendChild(qEl);
            box.appendChild(aEl);
            box.appendChild(eEl);
            reviewList.appendChild(box);
          }
        } else {
          toggleReviewBtn.classList.add("hidden");
          retryMissedBtn.classList.add("hidden");
        }

        showPanel(resultScreen);
      }

      /* =====================================================================
         5. EVENT LISTENERS (Click, Touch, Keyboard, Sound, Setup)
         ===================================================================== */
      topicGroup.addEventListener("click", function (e) {
        var btn = e.target.closest(".choice-btn");
        if (!btn) return;
        SoundEngine.click();
        selectedTopic = btn.dataset.topic || "ALL";
        var btns = topicGroup.querySelectorAll(".choice-btn");
        for (var i = 0; i < btns.length; i++) {
          btns[i].classList.toggle("active", btns[i] === btn);
        }
        updateSetupHint();
      });

      countGroup.addEventListener("click", function (e) {
        var btn = e.target.closest(".count-btn");
        if (!btn) return;
        SoundEngine.click();
        var rawCount = btn.dataset.count;
        selectedCount = rawCount === "ALL" ? "ALL" : Number(rawCount);
        var btns = countGroup.querySelectorAll(".count-btn");
        for (var i = 0; i < btns.length; i++) {
          btns[i].classList.toggle("active", btns[i] === btn);
        }
      });

      startQuizBtn.addEventListener("click", function () {
        startSession(null);
      });

      nextBtn.addEventListener("click", advanceQuestion);

      quitToMenuBtn.addEventListener("click", function () {
        SoundEngine.click();
        liveHud.classList.add("hidden");
        showPanel(startScreen);
      });

      playAgainBtn.addEventListener("click", function () {
        if (lastRunQuestions.length > 0) {
          startSession(lastRunQuestions);
        } else {
          startSession(null);
        }
      });

      changeDeckBtn.addEventListener("click", function () {
        SoundEngine.click();
        liveHud.classList.add("hidden");
        showPanel(startScreen);
      });

      toggleReviewBtn.addEventListener("click", function () {
        SoundEngine.click();
        var isHidden = reviewList.classList.toggle("hidden");
        toggleReviewBtn.textContent = isHidden ? "Review Missed" : "Hide Review";
      });

      retryMissedBtn.addEventListener("click", function () {
        if (missedItems.length === 0) return;
        var missedOnly = missedItems.map(function (m) {
          return m.questionObj;
        });
        startSession(missedOnly);
      });

      soundBtn.addEventListener("click", function () {
        var isMuted = SoundEngine.toggleMute();
        soundLabel.textContent = isMuted ? "SFX: OFF" : "SFX: ON";
      });

      document.addEventListener("keydown", function (e) {
        if (quizScreen.classList.contains("hidden")) return;
        var key = (e.key || "").toUpperCase();
        var map = { "1": 0, "A": 0, "2": 1, "B": 1, "3": 2, "C": 2, "4": 3, "D": 3 };

        if (!answered && Object.prototype.hasOwnProperty.call(map, key)) {
          var btns = optionsList.querySelectorAll(".option-btn");
          var target = btns[map[key]];
          if (target && !target.disabled) {
            e.preventDefault();
            target.click();
          }
          return;
        }

        if (answered && (e.key === "Enter" || e.key === " ") && !nextBtn.disabled) {
          e.preventDefault();
          advanceQuestion();
        }
      });

      // Initialize immediately
      refreshBestBadge();
      updateSetupHint();
      showPanel(startScreen);
    })();
  </script>
</body>
</html>
