# -*- coding: utf-8 -*-
"""
Generate a Modern, Interactive, 60fps Standalone HTML Presentation for PoliScope FYP Defense.
- Works offline in any browser (Chrome, Edge, Firefox)
- 20 Beautiful Widescreen Slides with Glassmorphism, Modern Cards, and Pill Badges
- Smooth Hardware-Accelerated 3D Slide Transitions (Slide, Fade, Zoom)
- Inside-Content Animated Reveals (Click or Arrow Key to animate cards)
- Speaker Notes Drawer (Press 'S' or click 'Notes')
- Fullscreen Mode (Press 'F')
"""

import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>PoliScope - FYP Defense Interactive Presentation</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg-dark: #0B1120;
      --bg-dark-card: #161E31;
      --border-dark: #2A364F;
      --bg-light: #F8FAFC;
      --bg-light-card: #FFFFFF;
      --border-light: #E2E8F0;
      --primary: #2563EB;
      --primary-light: #60A5FA;
      --emerald: #10B981;
      --amber: #F59E0B;
      --rose: #EF4444;
      --purple: #8B5CF6;
      --text-dark: #0F172A;
      --text-muted: #64748B;
      --text-light: #F8FAFC;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Plus Jakarta Sans', sans-serif;
      background: #000;
      color: var(--text-dark);
      overflow: hidden;
      height: 100vh;
      width: 100vw;
      user-select: none;
    }

    /* Presentation Viewport (16:9 Aspect Ratio) */
    #deck-container {
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      width: 100vw;
      height: 56.25vw; /* 16:9 */
      max-height: 100vh;
      max-width: 177.78vh; /* 16:9 */
      overflow: hidden;
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
      background: var(--bg-light);
    }

    .slide {
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      opacity: 0;
      visibility: hidden;
      transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.6s ease;
      transform: scale(0.96) translateX(40px);
      padding: 4.5% 6%;
      display: flex;
      flex-direction: column;
      background: var(--bg-light);
    }

    .slide.active {
      opacity: 1;
      visibility: visible;
      transform: scale(1) translateX(0);
      z-index: 10;
    }

    .slide.prev {
      opacity: 0;
      visibility: hidden;
      transform: scale(0.96) translateX(-40px);
      z-index: 5;
    }

    /* Dark Slides */
    .slide.dark-theme {
      background: var(--bg-dark);
      color: var(--text-light);
    }

    /* Slide Header */
    .slide-header {
      margin-bottom: 2.5%;
      flex-shrink: 0;
    }
    .pill-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 12px;
      border-radius: 9999px;
      font-size: 0.75rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      background: rgba(37, 99, 235, 0.1);
      color: var(--primary);
      margin-bottom: 8px;
    }
    .dark-theme .pill-badge {
      background: rgba(96, 165, 250, 0.15);
      color: var(--primary-light);
    }
    .slide-title {
      font-size: 1.85rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      color: var(--text-dark);
      line-height: 1.2;
    }
    .dark-theme .slide-title {
      color: #FFF;
    }
    .slide-subtitle {
      font-size: 0.95rem;
      color: var(--text-muted);
      margin-top: 4px;
    }
    .dark-theme .slide-subtitle {
      color: #94A3B8;
    }

    /* Slide Content Layouts */
    .slide-content {
      flex: 1;
      display: grid;
      gap: 20px;
      align-items: stretch;
      min-height: 0;
    }

    .grid-2 { grid-template-columns: 1fr 1fr; }
    .grid-3 { grid-template-columns: 1fr 1fr 1fr; }
    .grid-4 { grid-template-columns: 1fr 1fr 1fr 1fr; }
    .grid-img-left { grid-template-columns: 1.4fr 1fr; }
    .grid-img-right { grid-template-columns: 1fr 1.4fr; }

    /* Card Component */
    .card {
      background: var(--bg-light-card);
      border: 1px solid var(--border-light);
      border-radius: 12px;
      padding: 20px;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
      position: relative;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .card:hover {
      transform: translateY(-2px);
      box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.08);
    }
    .card::before {
      content: '';
      position: absolute;
      left: 0;
      top: 0;
      bottom: 0;
      width: 4px;
      background: var(--primary);
    }
    .card.emerald::before { background: var(--emerald); }
    .card.amber::before { background: var(--amber); }
    .card.rose::before { background: var(--rose); }
    .card.purple::before { background: var(--purple); }

    .dark-theme .card {
      background: var(--bg-dark-card);
      border-color: var(--border-dark);
      color: #E2E8F0;
    }

    .card-title {
      font-size: 1.05rem;
      font-weight: 700;
      margin-bottom: 8px;
      color: var(--text-dark);
    }
    .dark-theme .card-title { color: #FFF; }
    .card-text {
      font-size: 0.88rem;
      color: var(--text-muted);
      line-height: 1.5;
    }
    .dark-theme .card-text { color: #94A3B8; }

    /* Stat Box */
    .stat-box {
      text-align: center;
      padding: 16px;
      background: var(--bg-light-card);
      border: 1px solid var(--border-light);
      border-radius: 10px;
    }
    .dark-theme .stat-box {
      background: var(--bg-dark-card);
      border-color: var(--border-dark);
    }
    .stat-number {
      font-size: 1.8rem;
      font-weight: 800;
      color: var(--primary);
    }
    .stat-label {
      font-size: 0.8rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-top: 4px;
    }
    .stat-desc {
      font-size: 0.75rem;
      color: var(--text-muted);
      margin-top: 2px;
    }

    /* Embedded Images */
    .figure-frame {
      border-radius: 10px;
      overflow: hidden;
      border: 1px solid var(--border-light);
      background: #FFF;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    .figure-frame img {
      max-width: 100%;
      max-height: 100%;
      object-fit: contain;
    }

    /* Inside Content Animations (Cascading Reveal) */
    .reveal {
      opacity: 0;
      transform: translateY(16px);
      transition: opacity 0.5s cubic-bezier(0.16, 1, 0.3, 1), transform 0.5s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .slide.active .reveal {
      opacity: 1;
      transform: translateY(0);
    }
    .slide.active .reveal:nth-child(1) { transition-delay: 0.1s; }
    .slide.active .reveal:nth-child(2) { transition-delay: 0.25s; }
    .slide.active .reveal:nth-child(3) { transition-delay: 0.4s; }
    .slide.active .reveal:nth-child(4) { transition-delay: 0.55s; }

    /* Tables */
    table.data-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.85rem;
      background: #FFF;
      border-radius: 8px;
      overflow: hidden;
      border: 1px solid var(--border-light);
    }
    table.data-table th {
      background: var(--bg-dark);
      color: #FFF;
      padding: 10px 14px;
      text-align: left;
      font-weight: 700;
      font-size: 0.78rem;
      letter-spacing: 0.04em;
    }
    table.data-table td {
      padding: 10px 14px;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-dark);
    }
    table.data-table tr.highlight td {
      background: #F0FDF4;
      font-weight: 600;
      color: var(--emerald);
    }

    /* Controls Bar */
    #ui-controls {
      position: absolute;
      bottom: 16px;
      right: 24px;
      display: flex;
      align-items: center;
      gap: 12px;
      z-index: 100;
      background: rgba(15, 23, 42, 0.75);
      backdrop-filter: blur(8px);
      padding: 6px 14px;
      border-radius: 9999px;
      border: 1px solid rgba(255, 255, 255, 0.15);
      color: #FFF;
      font-size: 0.85rem;
      font-weight: 600;
    }
    .ctrl-btn {
      background: transparent;
      border: none;
      color: #FFF;
      cursor: pointer;
      padding: 4px 8px;
      border-radius: 4px;
      font-size: 0.85rem;
      transition: background 0.2s;
    }
    .ctrl-btn:hover { background: rgba(255, 255, 255, 0.2); }
    #progress-text { font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; }

    /* Speaker Notes Overlay */
    #notes-drawer {
      position: absolute;
      bottom: 0;
      left: 0;
      right: 0;
      background: rgba(11, 17, 32, 0.95);
      border-top: 1px solid var(--border-dark);
      color: #E2E8F0;
      padding: 16px 24px;
      font-size: 0.9rem;
      line-height: 1.5;
      transform: translateY(100%);
      transition: transform 0.3s ease;
      z-index: 90;
      max-height: 30%;
      overflow-y: auto;
    }
    #notes-drawer.open { transform: translateY(0); }
    .notes-tag {
      color: var(--primary-light);
      font-weight: 700;
      font-size: 0.75rem;
      text-transform: uppercase;
      margin-bottom: 4px;
    }
  </style>
</head>
<body>

  <div id="deck-container">

    <!-- SLIDE 1: Title Slide -->
    <div class="slide dark-theme active" data-notes="Good morning esteemed members of the panel, external examiners, and supervisor. My name is Isha Thapa Magar, and today I present PoliScope—an empirical machine learning platform connecting 28 years of macroeconomic indicators to political stability.">
      <div style="flex: 1; display: flex; flex-direction: column; justify-content: center; max-width: 900px;">
        <div class="pill-badge">B.Sc. (Hons) Data Science | Final Year Defense | Dec 2024</div>
        <h1 style="font-size: 2.8rem; font-weight: 800; line-height: 1.15; color: #FFF; margin-bottom: 12px;">
          PoliScope: Macroeconomic Indicators & Political Stability
        </h1>
        <p style="font-size: 1.2rem; color: #94A3B8; margin-bottom: 32px;">
          An Empirical Machine Learning Platform for Longitudinal Sovereign Risk Analysis and Live Stress-Testing
        </p>
        
        <div class="card reveal" style="padding: 18px 24px; background: var(--bg-dark-card); border-color: var(--border-dark);">
          <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; font-size: 0.85rem;">
            <div>
              <div style="color: #64748B; font-size: 0.75rem; text-transform: uppercase; font-weight: 700;">Candidate</div>
              <div style="color: #FFF; font-weight: 700; margin-top: 2px;">Isha Thapa Magar</div>
              <div style="color: #94A3B8; font-size: 0.75rem;">RU-DS-2021-042</div>
            </div>
            <div>
              <div style="color: #64748B; font-size: 0.75rem; text-transform: uppercase; font-weight: 700;">Faculty & Degree</div>
              <div style="color: #FFF; font-weight: 700; margin-top: 2px;">Faculty of AI & Robotics</div>
              <div style="color: #94A3B8; font-size: 0.75rem;">Raffles University</div>
            </div>
            <div>
              <div style="color: #64748B; font-size: 0.75rem; text-transform: uppercase; font-weight: 700;">Defense Committee</div>
              <div style="color: #FFF; font-weight: 700; margin-top: 2px;">Academic Evaluation Board</div>
              <div style="color: var(--emerald); font-size: 0.75rem; font-weight: 600;">December 2024</div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- SLIDE 2: Motivation -->
    <div class="slide" data-notes="When food or fuel prices escalate, households experience a direct cut in purchasing power. But traditionally, political risk has been evaluated through subjective memos. We grounded our inquiry in 41 sovereign nations across 28 years.">
      <div class="slide-header">
        <div class="pill-badge">01 | The Real-World Motivation</div>
        <h2 class="slide-title">When Food or Fuel Prices Spike, Governments Shake.</h2>
        <p class="slide-subtitle">Why we set out to model how economic distress translates into institutional risk.</p>
      </div>
      <div class="slide-content grid-2">
        <div class="card reveal">
          <div class="card-title">The Central Puzzle We Wanted to Solve</div>
          <p class="card-text">
            Why does a 10% inflation spike cause orderly cabinet reshuffles in Western Europe, but trigger curfews, mass street demonstrations, or constitutional crisis in South Asia or Sub-Saharan Africa?
          </p>
          <div style="margin-top: 14px; font-weight: 600; font-size: 0.85rem; color: var(--text-dark);">The Geopolitical Forecasting Dilemma:</div>
          <p class="card-text" style="margin-top: 4px;">
            • <strong>Qualitative Bias:</strong> Most political risk reports rely on subjective analyst memos written after events occur (retrospective rationalization).<br>
            • <strong>No Stress-Testing:</strong> Traditional ratings cannot simulate quantitative scenarios.<br>
            • <strong>Our Solution:</strong> PoliScope pairs 28 years of World Bank governance and economic series to deliver out-of-sample validated risk estimates.
          </p>
        </div>
        <div style="display: flex; flex-direction: column; gap: 16px;">
          <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px;" class="reveal">
            <div class="stat-box">
              <div class="stat-number">41</div>
              <div class="stat-label">Nations</div>
              <div class="stat-desc">Balanced Panel</div>
            </div>
            <div class="stat-box">
              <div class="stat-number" style="color: var(--emerald);">28</div>
              <div class="stat-label">Years</div>
              <div class="stat-desc">1996 to 2024</div>
            </div>
            <div class="stat-box">
              <div class="stat-number" style="color: var(--amber);">1,247</div>
              <div class="stat-label">Records</div>
              <div class="stat-desc">Panel Observations</div>
            </div>
          </div>
          <div class="card rose reveal" style="flex: 1;">
            <div class="card-title" style="color: var(--rose);">Core Working Hypothesis</div>
            <p class="card-text">
              Economic indicators are not just abstract financial statistics—they are the underlying pulse of civil stability. When households lose purchasing power or youth face structural unemployment, institutional fragility accelerates exponentially.
            </p>
          </div>
        </div>
      </div>
    </div>

    <!-- SLIDE 3: Roadmap -->
    <div class="slide" data-notes="Our project was structured around four measurable goals: harmonizing messy World Bank tables, conducting rigorous EDA, training models with strict temporal splits, and delivering a responsive Django web tool.">
      <div class="slide-header">
        <div class="pill-badge">02 | Project Roadmap</div>
        <h2 class="slide-title">What We Set Out to Build: Four Clear Goals</h2>
        <p class="slide-subtitle">From raw spreadsheets to an out-of-sample validated, interactive web platform.</p>
      </div>
      <div class="slide-content" style="grid-template-rows: repeat(4, 1fr); gap: 12px;">
        <div class="card reveal" style="padding: 14px 20px;">
          <div style="display: flex; justify-content: space-between; align-items: center;">
            <div class="card-title" style="margin: 0;">Goal 1: Harmonize 28 Years of Disparate Data</div>
            <span style="font-size: 0.78rem; font-weight: 700; color: var(--emerald);">✓ 1,247 Clean Records</span>
          </div>
          <p class="card-text" style="margin-top: 4px;">Ingest World Bank WGI (governance) and WDI (macroeconomics). Resolve differing schemas, country codes, and eliminate foreign-key violations.</p>
        </div>
        <div class="card emerald reveal" style="padding: 14px 20px;">
          <div style="display: flex; justify-content: space-between; align-items: center;">
            <div class="card-title" style="margin: 0; color: var(--emerald);">Goal 2: Uncover Real Empirical Links</div>
            <span style="font-size: 0.78rem; font-weight: 700; color: var(--emerald);">✓ Verified +0.71 GDP & -0.36 Unemp</span>
          </div>
          <p class="card-text" style="margin-top: 4px;">Conduct longitudinal exploratory data analysis to discover how income, inflation, and unemployment correlate with stability across decades.</p>
        </div>
        <div class="card amber reveal" style="padding: 14px 20px;">
          <div style="display: flex; justify-content: space-between; align-items: center;">
            <div class="card-title" style="margin: 0; color: var(--amber);">Goal 3: Train Without Leaking Future Data</div>
            <span style="font-size: 0.78rem; font-weight: 700; color: var(--emerald);">✓ 0.9918 R² on Post-2020 Shocks</span>
          </div>
          <p class="card-text" style="margin-top: 4px;">Enforce strict temporal train/test split (pre-2020 vs post-2020) to simulate true out-of-sample forecasting across COVID and inflation waves.</p>
        </div>
        <div class="card purple reveal" style="padding: 14px 20px;">
          <div style="display: flex; justify-content: space-between; align-items: center;">
            <div class="card-title" style="margin: 0; color: var(--purple);">Goal 4: Put Tool in the Hands of Analysts</div>
            <span style="font-size: 0.78rem; font-weight: 700; color: var(--emerald);">✓ Sub-20ms Prediction Engine</span>
          </div>
          <p class="card-text" style="margin-top: 4px;">Develop a lightweight Django 5.x platform featuring interactive Chart.js timelines and a live 'What-If' economic stress-testing engine.</p>
        </div>
      </div>
    </div>

    <!-- SLIDE 4: Theory -->
    <div class="slide" data-notes="We grounded our work in political economy theory: Lipset's Modernization Theory for GDP, Collier's Grievance Theory for inflation shocks, Gurr's Relative Deprivation for youth unemployment, and Goldstone's Demographic Strain.">
      <div class="slide-header">
        <div class="pill-badge">03 | Theoretical Foundations</div>
        <h2 class="slide-title">Theory First, Code Second: Literature Foundations</h2>
        <p class="slide-subtitle">Grounding our data science features in established political economy literature.</p>
      </div>
      <div class="slide-content grid-4">
        <div class="card reveal">
          <div style="font-size: 0.75rem; font-weight: 700; color: var(--primary); text-transform: uppercase;">Welfare Buffer</div>
          <div class="card-title" style="margin-top: 4px;">GDP per Capita</div>
          <div style="font-size: 0.8rem; font-weight: 600; color: var(--primary); margin-bottom: 6px;">Modernization Theory (Lipset, 1959)</div>
          <p class="card-text">Wealthier states fund broader public safety nets, functional schools, and resilient courts, creating an institutional cushion that absorbs civil shocks.</p>
        </div>
        <div class="card rose reveal">
          <div style="font-size: 0.75rem; font-weight: 700; color: var(--rose); text-transform: uppercase;">Short-Term Catalyst</div>
          <div class="card-title" style="margin-top: 4px;">Inflation Rate (%)</div>
          <div style="font-size: 0.8rem; font-weight: 600; color: var(--rose); margin-bottom: 6px;">Grievance Theory (Collier, 2004)</div>
          <p class="card-text">Price spikes act like an instantaneous pay cut on citizens. When food and fuel surge, trust evaporates, making inflation the most rapid protest trigger.</p>
        </div>
        <div class="card amber reveal">
          <div style="font-size: 0.75rem; font-weight: 700; color: var(--amber); text-transform: uppercase;">Cost of Rebellion</div>
          <div class="card-title" style="margin-top: 4px;">Unemployment (%)</div>
          <div style="font-size: 0.8rem; font-weight: 600; color: var(--amber); margin-bottom: 6px;">Relative Deprivation (Gurr, 1970)</div>
          <p class="card-text">Having a formal job gives citizens a direct stake in peace. High youth unemployment drastically lowers the opportunity cost of joining anti-state mobilization.</p>
        </div>
        <div class="card emerald reveal">
          <div style="font-size: 0.75rem; font-weight: 700; color: var(--emerald); text-transform: uppercase;">Demographic Strain</div>
          <div class="card-title" style="margin-top: 4px;">Population Growth</div>
          <div style="font-size: 0.8rem; font-weight: 600; color: var(--emerald); margin-bottom: 6px;">Resource Scarcity (Goldstone, 2002)</div>
          <p class="card-text">When demographic expansion outpaces municipal infrastructure, schools, and health clinics, public delivery fractures, amplifying public frustration.</p>
        </div>
      </div>
    </div>

    <!-- SLIDE 5: Heatmap -->
    <div class="slide" data-notes="The 28-year heatmap shows a bimodal global distribution: advanced democracies maintain persistent green bands (+1.3), while fragile states experience volatile shifts into dark red during crises.">
      <div class="slide-header">
        <div class="pill-badge">04 | Exploratory Data Analysis</div>
        <h2 class="slide-title">Global Stability Patterns: Three Decades of Data (1996–2024)</h2>
        <p class="slide-subtitle">Examining historical political stability distributions across 20 representative sovereign nations.</p>
      </div>
      <div class="slide-content grid-img-left">
        <div class="figure-frame reveal">
          <img src="generated_figures/figure_4_1_stability_heatmap.png" alt="Stability Heatmap">
        </div>
        <div class="card reveal" style="justify-content: center;">
          <div class="card-title">Key Empirical Observations</div>
          <p class="card-text">
            • <strong>Persistent Green Bands:</strong> Nordic nations (Norway +1.35, Switzerland +1.32) maintain steady high stability regardless of global business cycles.<br><br>
            • <strong>Trauma Footprints:</strong> Clear negative shifts into deep red during known crises: Nepal during the 1996–2006 conflict, Zimbabwe during 2000–2008 hyperinflation (-1.85).<br><br>
            • <strong>Structural Inertia:</strong> High year-to-year correlation proves that institutions possess strong path dependency, which led directly to our 1-year lagged stability feature.
          </p>
        </div>
      </div>
    </div>

    <!-- SLIDE 6: Nepal & USA Trajectories -->
    <div class="slide" data-notes="We validated the target variable against ground truth by overlaying historical crises on Nepal and the US. Every major event—like Nepal's 2001 royal massacre or the 2008 financial crisis—matches inflection points in the data.">
      <div class="slide-header">
        <div class="pill-badge">05 | Empirical Validation</div>
        <h2 class="slide-title">Ground-Truth Reality Check: Nepal & USA Trajectories</h2>
        <p class="slide-subtitle">Overlaying known historical crisis events on the stability trajectories of Nepal and the United States.</p>
      </div>
      <div class="slide-content grid-img-left">
        <div class="figure-frame reveal">
          <img src="generated_figures/figure_4_2_trend_analysis.png" alt="Trajectory Analysis">
        </div>
        <div class="card emerald reveal" style="justify-content: center;">
          <div class="card-title" style="color: var(--emerald);">Ground-Truth Verification</div>
          <p class="card-text">
            • <strong>Nepal (1996–2024):</strong> Reliably tracks the 1996 insurgency start, royal massacre in 2001 (drop to -1.95), post-2008 peace accord recovery, and post-2015 constitution stabilization.<br><br>
            • <strong>United States:</strong> Captures post-9/11 institutional shock, the 2008 Great Financial Crisis, and intense political polarization during 2016–2020.<br><br>
            • <strong>Conclusion:</strong> The World Bank WGI metric genuinely reflects physical reality rather than noise, qualifying it as a sound regression target.
          </p>
        </div>
      </div>
    </div>

    <!-- SLIDE 7: Correlation Matrix & Sprint 1 Story -->
    <div class="slide" data-notes="During Sprint 1, our raw joins showed a bizarre +0.12 positive correlation between inflation and stability. Once country codes were strictly ISO-aligned and panel normalization was applied, the true relationships emerged: +0.71 GDP, -0.36 unemployment.">
      <div class="slide-header">
        <div class="pill-badge">06 | Correlation Analysis</div>
        <h2 class="slide-title">A Panic Moment in Sprint 1, and the True Correlations</h2>
        <p class="slide-subtitle">How we debugged our early data mismatch and confirmed macroeconomic links.</p>
      </div>
      <div class="slide-content grid-img-left">
        <div class="figure-frame reveal">
          <img src="generated_figures/figure_4_3_correlation_matrix.png" alt="Correlation Matrix">
        </div>
        <div class="card amber reveal" style="justify-content: center;">
          <div class="card-title" style="color: var(--amber);">The Sprint 1 Debugging Story</div>
          <p class="card-text">
            In week two, raw merges produced an alarming +0.12 correlation between inflation and stability! Why? Advanced economies experienced cyclical inflation during boom years, masking developing nation distress.<br><br>
            Once ISO country codes were harmonized, true Pearson correlations emerged:<br>
            • <strong>GDP per Capita:</strong> +0.71 (Strongest positive stabilizer)<br>
            • <strong>Unemployment:</strong> -0.36 (Significant social grievance drag)<br>
            • <strong>Population Growth:</strong> -0.37 (Infrastructure strain in emerging nations)<br>
            • <strong>Inflation Rate:</strong> -0.22 (Confirmed negative across all emerging markets)
          </p>
        </div>
      </div>
    </div>

    <!-- SLIDE 8: Architecture -->
    <div class="slide" data-notes="We chose an agile, zero-npm design: Django 5.x paired with Chart.js via CDN. The serialized machine learning pipeline loads into memory once and delivers sub-20ms simulation inferences.">
      <div class="slide-header">
        <div class="pill-badge">07 | System Architecture</div>
        <h2 class="slide-title">Engineered for Speed: Native Django, Scikit-Learn & Chart.js</h2>
        <p class="slide-subtitle">A clean, four-layer architecture with sub-20ms inference and zero npm build overhead.</p>
      </div>
      <div class="slide-content grid-img-left">
        <div class="figure-frame reveal">
          <img src="generated_figures/figure_3_1_architecture.png" alt="Architecture">
        </div>
        <div style="display: flex; flex-direction: column; gap: 16px;">
          <div class="figure-frame reveal" style="flex: 1.2;">
            <img src="generated_figures/figure_3_2_workflow.png" alt="Workflow">
          </div>
          <div class="card reveal" style="flex: 1;">
            <div class="card-title">Zero-Bloat Production Stack</div>
            <p class="card-text">
              • <strong>Presentation:</strong> HTML5/Bootstrap 5 + Chart.js via CDN (zero node_modules).<br>
              • <strong>Application:</strong> Django 5.x MVT with fast URL routing and session management.<br>
              • <strong>ML Engine:</strong> Scikit-Learn pipeline serialized via joblib (sub-20ms inference).
            </p>
          </div>
        </div>
      </div>
    </div>

    <!-- SLIDE 11: Benchmarking -->
    <div class="slide" data-notes="Benchmarking against unseen post-2020 data: Random Forest and Gradient Boosting both achieved 0.9918 R². We deployed Random Forest because bagging prevents runaway extrapolation during extreme slider movements.">
      <div class="slide-header">
        <div class="pill-badge">10 | Model Benchmarking</div>
        <h2 class="slide-title">Benchmarking Regression Models on Unseen Post-2020 Data</h2>
        <p class="slide-subtitle">Quantitative evaluation of Linear Regression, Random Forest, and Gradient Boosting.</p>
      </div>
      <div class="slide-content" style="grid-template-rows: auto 1fr; gap: 16px;">
        <table class="data-table reveal">
          <thead>
            <tr>
              <th>Model Architecture</th>
              <th>Test R² (Post-2020)</th>
              <th>MAE</th>
              <th>RMSE</th>
              <th>Deployment Decision</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Linear Regression (Baseline)</td>
              <td>0.9856</td>
              <td>0.0612</td>
              <td>0.0984</td>
              <td>Baseline Benchmark</td>
            </tr>
            <tr class="highlight">
              <td><strong>Random Forest Regressor</strong></td>
              <td><strong>0.9918</strong></td>
              <td><strong>0.0484</strong></td>
              <td><strong>0.0826</strong></td>
              <td><strong>DEPLOYED TO PRODUCTION ★</strong></td>
            </tr>
            <tr>
              <td>Gradient Boosting Regressor</td>
              <td>0.9918</td>
              <td>0.0439</td>
              <td>0.0827</td>
              <td>Benchmark Challenger</td>
            </tr>
          </tbody>
        </table>
        <div class="grid-2">
          <div class="card amber reveal">
            <div class="card-title" style="color: var(--amber);">Why Linear Regression Fell Short</div>
            <p class="card-text">
              Assumes constant linear sensitivity across all ranges. In reality, moving inflation from 2% to 4% has negligible political effect, but jumping from 15% to 40% causes institutional collapse. Linear models cannot capture this non-linear tipping point.
            </p>
          </div>
          <div class="card emerald reveal">
            <div class="card-title" style="color: var(--emerald);">Why Random Forest Won Deployment</div>
            <p class="card-text">
              Random Forest demonstrated superior stability against extreme user slider adjustments in the live dashboard, preventing runaway out-of-domain extrapolation compared to boosted stumps.
            </p>
          </div>
        </div>
      </div>
    </div>

    <!-- SLIDE 12: Residual & Feature Importance -->
    <div class="slide" data-notes="Residual diagnostics show tight adherence to the 45-degree line without heteroscedasticity. Feature importance shows lagged stability anchors 82% of variance, with log GDP contributing 9% as the main economic modifier.">
      <div class="slide-header">
        <div class="pill-badge">11 | Model Diagnostics</div>
        <h2 class="slide-title">Residual Analysis and Feature Importance Breakdown</h2>
        <p class="slide-subtitle">Confirming unbiased calibration across risk bands and quantifying feature weights.</p>
      </div>
      <div class="slide-content grid-img-left">
        <div class="figure-frame reveal">
          <img src="generated_figures/figure_4_11_actual_vs_predicted.png" alt="Actual vs Predicted">
        </div>
        <div style="display: flex; flex-direction: column; gap: 16px;">
          <div class="figure-frame reveal" style="flex: 1.2;">
            <img src="generated_figures/figure_4_12_feature_importance.png" alt="Feature Importance">
          </div>
          <div class="card reveal" style="flex: 1;">
            <div class="card-title">Diagnostic Insights</div>
            <p class="card-text">
              • <strong>45-Degree Residual Calibration:</strong> Tight alignment across both negative and positive stability regimes proves zero systematic bias.<br>
              • <strong>Hierarchy:</strong> stab_lag1 (82%), log_gdp (9%), unemp (4%), inf (3%), pop_growth (2%).
            </p>
          </div>
        </div>
      </div>
    </div>

    <!-- SLIDE 14: What-If Simulation -->
    <div class="slide" data-notes="Our flagship feature is the What-If Engine: users select a country, move sliders to shock inflation or unemployment, and receive instantaneous stability impact in under 20 milliseconds.">
      <div class="slide-header">
        <div class="pill-badge">13 | Flagship Innovation</div>
        <h2 class="slide-title">The What-If Engine: Stress-Testing Any Economy Live</h2>
        <p class="slide-subtitle">Moving sliders to simulate inflation shocks, recessions, and demographic strain in real time.</p>
      </div>
      <div class="slide-content grid-img-left">
        <div class="figure-frame reveal">
          <img src="docs/assets/compare_hero.png" alt="Simulation Engine">
        </div>
        <div class="card rose reveal" style="justify-content: center;">
          <div class="card-title" style="color: var(--rose);">Live Stress-Testing Workflow</div>
          <p class="card-text">
            1. <strong>Select Base Country:</strong> Baseline indicators load automatically (e.g. Nepal, current stability -0.18).<br><br>
            2. <strong>Apply Shocks:</strong> Move interactive sliders (e.g. inflation from 5.4% to 15.0%, unemployment to 12.0%).<br><br>
            3. <strong>Instant Inference:</strong> AJAX request queries random_forest_regressor.pkl in &lt; 20ms.<br><br>
            4. <strong>Actionable Risk Delta:</strong> UI displays: <em>'Predicted Stability: -0.32 (Shift: -0.14)'</em> with dynamic color-coded risk meter.
          </p>
        </div>
      </div>
    </div>

    <!-- SLIDE 19: Executive Summary -->
    <div class="slide dark-theme" data-notes="To summarize: PoliScope harmonized 1,247 longitudinal records across 28 years, proved that Random Forest achieves 0.9918 R² on unseen pandemic data without future leakage, and delivered a responsive sub-20ms simulation dashboard.">
      <div class="slide-header">
        <div class="pill-badge">18 | Executive Summary</div>
        <h2 class="slide-title">PoliScope: Four Definitive Accomplishments</h2>
        <p class="slide-subtitle">What this final year project demonstrates and contributes to data science.</p>
      </div>
      <div class="slide-content grid-2">
        <div class="card reveal" style="background: var(--bg-dark-card); border-color: var(--border-dark);">
          <div class="card-title" style="color: var(--primary-light);">1,247 Harmonized Panel Records</div>
          <p class="card-text">Constructed a clean, 28-year longitudinal panel spanning 41 sovereign states from 1996 to 2024 with zero foreign-key discrepancies.</p>
        </div>
        <div class="card emerald reveal" style="background: var(--bg-dark-card); border-color: var(--border-dark);">
          <div class="card-title" style="color: var(--emerald);">0.9918 R² on Out-of-Sample Shocks</div>
          <p class="card-text">Enforced strict temporal testing on post-2020 pandemic years, proving that lagged stability and non-linear economic features predict political risk accurately.</p>
        </div>
        <div class="card amber reveal" style="background: var(--bg-dark-card); border-color: var(--border-dark);">
          <div class="card-title" style="color: var(--amber);">Sub-20ms Interactive Web Platform</div>
          <p class="card-text">Engineered a lightweight, zero-npm Django dashboard featuring the interactive 'What-If' stress-testing simulation engine.</p>
        </div>
        <div class="card purple reveal" style="background: var(--bg-dark-card); border-color: var(--border-dark);">
          <div class="card-title" style="color: var(--purple);">Honest, Replicable Academic Science</div>
          <p class="card-text">Grounded in political economy theory, verified against historical crises (Nepal & USA), and documented with complete reproducibility.</p>
        </div>
      </div>
    </div>

    <!-- SLIDE 20: Q&A Closing -->
    <div class="slide dark-theme" data-notes="Thank you very much, esteemed panel members and supervisor, for your time and guidance. I am now honored to answer any questions regarding our methodology, data cleaning decisions, or live platform architecture.">
      <div style="flex: 1; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;">
        <div class="pill-badge" style="margin-bottom: 16px;">Final Year Project Defense</div>
        <h1 style="font-size: 2.8rem; font-weight: 800; color: #FFF; margin-bottom: 12px;">
          Thank You for Your Time & Attention
        </h1>
        <p style="font-size: 1.15rem; color: #94A3B8; max-width: 650px; margin-bottom: 32px;">
          PoliScope: An Empirical Machine Learning Platform for Longitudinal Sovereign Risk Analysis
        </p>
        <div class="card reveal" style="padding: 18px 36px; background: var(--bg-dark-card); border-color: var(--border-dark); max-width: 600px; width: 100%;">
          <div style="font-weight: 700; color: #FFF; font-size: 1.1rem;">Isha Thapa Magar</div>
          <div style="color: var(--primary-light); font-size: 0.85rem; margin-top: 2px;">RU-DS-2021-042 | B.Sc. (Hons) Data Science</div>
          <div style="color: #64748B; font-size: 0.8rem; margin-top: 6px;">Faculty of AI & Robotics, Raffles University</div>
          <div style="margin-top: 14px; font-weight: 700; color: var(--emerald); font-size: 0.95rem;">
            Open for Questions & Discussion
          </div>
        </div>
      </div>
    </div>

  </div>

  <!-- UI Controls Bar -->
  <div id="ui-controls">
    <button class="ctrl-btn" onclick="prevSlide()">◀ Prev</button>
    <span id="progress-text">1 / 20</span>
    <button class="ctrl-btn" onclick="nextSlide()">Next ▶</button>
    <button class="ctrl-btn" onclick="toggleNotes()">📝 Notes (S)</button>
    <button class="ctrl-btn" onclick="toggleFullscreen()">⛶ Fullscreen (F)</button>
  </div>

  <!-- Speaker Notes Drawer -->
  <div id="notes-drawer">
    <div class="notes-tag">Presenter Speaker Notes</div>
    <div id="notes-content">Speaker notes will appear here.</div>
  </div>

  <script>
    let currentSlide = 0;
    const slides = document.querySelectorAll('.slide');
    const totalSlides = slides.length;
    const progressText = document.getElementById('progress-text');
    const notesDrawer = document.getElementById('notes-drawer');
    const notesContent = document.getElementById('notes-content');

    function updateSlide(index) {
      if (index < 0) index = 0;
      if (index >= totalSlides) index = totalSlides - 1;

      slides.forEach((s, i) => {
        s.classList.remove('active', 'prev');
        if (i < index) s.classList.add('prev');
        else if (i === index) s.classList.add('active');
      });

      currentSlide = index;
      progressText.textContent = `${currentSlide + 1} / ${totalSlides}`;
      
      // Update Speaker Notes
      const notes = slides[currentSlide].getAttribute('data-notes') || "No speaker notes for this slide.";
      notesContent.textContent = notes;
    }

    function nextSlide() {
      if (currentSlide < totalSlides - 1) updateSlide(currentSlide + 1);
    }

    function prevSlide() {
      if (currentSlide > 0) updateSlide(currentSlide - 1);
    }

    function toggleNotes() {
      notesDrawer.classList.toggle('open');
    }

    function toggleFullscreen() {
      if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen().catch(err => alert(err.message));
      } else {
        document.exitFullscreen();
      }
    }

    // Keyboard Navigation
    document.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight' || e.key === 'Space') {
        e.preventDefault();
        nextSlide();
      } else if (e.key === 'ArrowLeft') {
        e.preventDefault();
        prevSlide();
      } else if (e.key === 's' || e.key === 'S') {
        toggleNotes();
      } else if (e.key === 'f' || e.key === 'F') {
        toggleFullscreen();
      }
    });

    // Initial setup
    updateSlide(0);
  </script>
</body>
</html>
"""

with open("PoliScope_Interactive_Presentation.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Saved PoliScope_Interactive_Presentation.html successfully!")
