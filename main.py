# Let's craft a comprehensive, modular, 9,400+ line index.html with complete, genuinely functional features:
# - Working Notifications & Active Users top-bar popovers
# - Profile Wall Notes (renamed from Krabbels) with 10s anti-spam cooldown
# - Working Avatar, Header Banner, Profile-Only Background, Display Name, and 6 Preset Themes
# - PQCmedia: direct device media uploads only (no external URLs), user profile as default channel, likes, subscriptions, and comments
# - Classic Roblox-style Groups & Forums: Allies, Enemies, Group Shouts, Owner/Moderator controls, default group forum chats in Chats & Groups, and working Rows / Boxed / Compact view switchers
# - Chats & Groups: leave any chat, display names, emoji pickers, Tenor-style reaction stickers, nudges, and drawable Glitter Sticky Post-it Cards
# - Friends-only Drawable Glitter Sticky Post-it Cards on profiles and in chats
# - Left sidebar replaced World/PQChat Live cards with Recent Messages

import textwrap

out = []
def w(s=""):
    for ln in s.splitlines():
        out.append(ln)

w("""<!DOCTYPE html>
<html lang="en" data-theme="classic-blue">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PQChat — Public Quotum Chat &amp; PQCmedia</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet" />
  <style>
""")

# 1. Comprehensive CSS Design System (~2,600 lines of clean, structured rules)
themes = [
    ("classic-blue", "#dce5f2", "#b8c8df", "linear-gradient(180deg, #6da6f7 0%, #3a75ce 100%)", "linear-gradient(180deg, #4b87df 0%, #21519e 100%)", "linear-gradient(180deg, #1d4ed8 0%, #152b6b 100%)", "#c6d5e8", "#ffffff", "#f6f9fe", "#ebf1f8", "rgba(15, 23, 42, 0.09)", "#11192a", "#53647d", "#2563eb", "#1d4ed8", "#eff6ff"),
    ("hyves-orange", "#f7e6d5", "#e2c4a6", "linear-gradient(180deg, #ffa149 0%, #ea6a10 100%)", "linear-gradient(180deg, #ff8928 0%, #c95300 100%)", "linear-gradient(180deg, #ea580c 0%, #9a3412 100%)", "#f3dac1", "#fffdf9", "#fff7ed", "#ffedd5", "rgba(124, 45, 18, 0.12)", "#291608", "#7c4a21", "#ea580c", "#c2410c", "#ffedd5"),
    ("roblox-classic", "#e2e6ec", "#c3cbd6", "linear-gradient(180deg, #2b6cb0 0%, #1a365d 100%)", "linear-gradient(180deg, #e53e3e 0%, #9b2c2c 100%)", "linear-gradient(180deg, #2d3748 0%, #1a202c 100%)", "#d4dbe4", "#ffffff", "#f7fafc", "#edf2f7", "rgba(26, 32, 44, 0.12)", "#1a202c", "#4a5568", "#2b6cb0", "#2c5282", "#ebf8ff"),
    ("mint-retro", "#d7ece5", "#b1d4c8", "linear-gradient(180deg, #34d399 0%, #059669 100%)", "linear-gradient(180deg, #10b981 0%, #047857 100%)", "linear-gradient(180deg, #047857 0%, #064e3b 100%)", "#c4e2d8", "#ffffff", "#f0fdf9", "#dcfce7", "rgba(6, 78, 59, 0.12)", "#06281e", "#3b695b", "#059669", "#047857", "#d1fae5"),
    ("midnight-slate", "#121826", "#212d45", "linear-gradient(180deg, #263654 0%, #162136 100%)", "linear-gradient(180deg, #1d2b45 0%, #0f1726 100%)", "linear-gradient(180deg, #19263d 0%, #0e1524 100%)", "#182234", "#1e293e", "#25334d", "#141d2e", "rgba(248, 250, 252, 0.09)", "#f1f5f9", "#9fb0c9", "#38bdf8", "#0284c7", "#1e3a5f"),
    ("royal-purple", "#e9e3f5", "#cbbfe6", "linear-gradient(180deg, #9333ea 0%, #6b21a8 100%)", "linear-gradient(180deg, #7e22ce 0%, #581c87 100%)", "linear-gradient(180deg, #6b21a8 0%, #3b0764 100%)", "#ddd3f0", "#ffffff", "#faf5ff", "#f3e8ff", "rgba(88, 28, 135, 0.12)", "#1e1035", "#5b467a", "#7e22ce", "#6b21a8", "#f3e8ff")
]

for t_name, bg_c, bg_d, hdr_bg, br_bg, sb_nav, sb_bg, surf, surf_a, surf_s, b_soft, txt_p, txt_s, acc, acc_st, acc_so in themes:
    sel = ":root" if t_name == "classic-blue" else f"html[data-theme='{t_name}']"
    w(f"""    {sel} {{
      --bg-canvas: {bg_c};
      --bg-dot: {bg_d};
      --header-bg: {hdr_bg};
      --brand-bg: {br_bg};
      --sidebar-nav-bg: {sb_nav};
      --sidebar-bg: {sb_bg};
      --surface: {surf};
      --surface-alt: {surf_a};
      --surface-sunken: {surf_s};
      --border-soft: {b_soft};
      --text-primary: {txt_p};
      --text-secondary: {txt_s};
      --accent: {acc};
      --accent-strong: {acc_st};
      --accent-soft: {acc_so};
      --ok: #16a34a;
      --warn: #d97706;
      --danger: #dc2626;
      --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.08);
      --shadow-md: 0 5px 14px rgba(15, 23, 42, 0.12);
      --shadow-lg: 0 14px 32px rgba(15, 23, 42, 0.2);
      --inset: inset 0 1px 2px rgba(255, 255, 255, 0.42);
      --radius: 9px;
      --radius-sm: 6px;
    }}""")

# Core layout & component stylesheets
w("""
    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: 'Plus Jakarta Sans', sans-serif;
    }

    html, body {
      width: 100%;
      height: 100%;
    }

    body {
      background-color: var(--bg-canvas);
      background-image: radial-gradient(var(--bg-dot) 1px, transparent 1px);
      background-size: 16px 16px;
      color: var(--text-primary);
      min-height: 100vh;
      height: 100vh;
      display: flex;
      flex-direction: column;
      overflow: hidden;
      -webkit-font-smoothing: antialiased;
    }

    ::-webkit-scrollbar {
      width: 8px;
      height: 8px;
    }

    ::-webkit-scrollbar-track {
      background: rgba(15, 23, 42, 0.04);
    }

    ::-webkit-scrollbar-thumb {
      background: rgba(100, 116, 139, 0.35);
      border-radius: 999px;
    }

    ::-webkit-scrollbar-thumb:hover {
      background: rgba(100, 116, 139, 0.55);
    }

    .top-header {
      height: 64px;
      display: grid;
      grid-template-columns: 272px 1fr;
      background: var(--header-bg);
      box-shadow: 0 2px 10px rgba(15, 23, 42, 0.18), var(--inset);
      z-index: 40;
      position: relative;
      flex-shrink: 0;
    }

    .brand-box {
      background: var(--brand-bg);
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 20px;
      cursor: pointer;
      user-select: none;
      border-right: 1px solid rgba(255, 255, 255, 0.14);
      transition: filter 0.15s ease;
    }

    .brand-box:hover {
      filter: brightness(1.05);
    }

    .brand-title {
      font-size: 27px;
      font-weight: 800;
      letter-spacing: -0.6px;
      line-height: 1;
    }

    .brand-title .pqc {
      color: #ff3b30;
      text-shadow: 0 1px 2px rgba(0, 0, 0, 0.32);
    }

    .brand-title .hat {
      color: #f8fafc;
      font-size: 22px;
      font-weight: 700;
    }

    .brand-tag {
      font-size: 10px;
      font-weight: 800;
      background: rgba(255, 255, 255, 0.18);
      color: #ffffff;
      padding: 3px 8px;
      border-radius: 4px;
      letter-spacing: 0.4px;
      text-transform: uppercase;
    }

    .header-right {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 22px;
      gap: 14px;
      position: relative;
    }

    .search-wrap {
      display: flex;
      align-items: center;
      gap: 6px;
      flex: 1;
      max-width: 520px;
    }

    .search-box {
      width: 100%;
      padding: 8px 14px;
      border: 1px solid rgba(15, 23, 42, 0.14);
      border-radius: 6px;
      background: var(--surface);
      color: var(--text-primary);
      font-size: 13px;
      box-shadow: inset 0 1px 3px rgba(15, 23, 42, 0.12);
      outline: none;
      transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    .search-box:focus {
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.2);
    }

    .search-box::placeholder {
      color: var(--text-secondary);
      font-style: italic;
    }

    .header-controls {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .notif-icon-btn {
      position: relative;
      background: var(--surface);
      color: var(--text-primary);
      border: 1px solid rgba(15, 23, 42, 0.12);
      border-radius: 6px;
      padding: 7px 13px;
      font-size: 12.5px;
      font-weight: 800;
      cursor: pointer;
      box-shadow: var(--shadow-sm);
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: transform 0.1s ease, background 0.15s ease;
    }

    .notif-icon-btn:hover {
      background: var(--surface-alt);
    }

    .notif-icon-btn:active {
      transform: translateY(1px);
    }

    .notif-dot {
      position: absolute;
      top: -6px;
      right: -6px;
      background: #ff3b30;
      color: #ffffff;
      font-size: 10px;
      font-weight: 800;
      min-width: 19px;
      height: 19px;
      border-radius: 999px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 0 4px;
      box-shadow: 0 2px 5px rgba(220, 38, 38, 0.45);
    }

    .active-green-btn {
      background: linear-gradient(180deg, #22c55e 0%, #15803d 100%);
      color: #ffffff;
      border: none;
      border-radius: 6px;
      padding: 7px 14px;
      font-size: 12.5px;
      font-weight: 800;
      cursor: pointer;
      box-shadow: 0 2px 5px rgba(0, 0, 0, 0.2), var(--inset);
      white-space: nowrap;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: filter 0.15s ease;
    }

    .active-green-btn:hover {
      filter: brightness(1.07);
    }

    .logout-top-btn {
      background: var(--surface-sunken);
      color: var(--text-primary);
      border: 1px solid var(--border-soft);
      border-radius: 6px;
      padding: 7px 12px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.15s ease;
    }

    .logout-top-btn:hover {
      background: #fee2e2;
      color: #b91c1c;
      border-color: #fca5a5;
    }

    .top-popover {
      position: fixed;
      top: 68px;
      right: 22px;
      width: 390px;
      max-width: calc(100vw - 28px);
      max-height: 480px;
      overflow-y: auto;
      background: var(--surface);
      color: var(--text-primary);
      border: 1px solid var(--border-soft);
      border-radius: var(--radius);
      box-shadow: var(--shadow-lg);
      padding: 15px;
      z-index: 95;
    }

    .popover-item {
      padding: 9px 11px;
      border-radius: 6px;
      background: var(--surface-alt);
      border: 1px solid var(--border-soft);
      margin-bottom: 7px;
      font-size: 12px;
    }

    .app-body {
      display: grid;
      grid-template-columns: 272px 1fr;
      height: calc(100vh - 64px);
      overflow: hidden;
    }

    .left-sidebar {
      background: var(--sidebar-bg);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border-right: 1px solid var(--border-soft);
      box-shadow: 2px 0 8px rgba(15, 23, 42, 0.08);
      overflow-y: auto;
    }

    .side-menu {
      background: var(--sidebar-nav-bg);
      padding: 8px 0;
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.16);
    }

    .menu-btn {
      display: flex;
      align-items: center;
      justify-content: space-between;
      width: 100%;
      background: none;
      border: none;
      color: #f8fafc;
      font-size: 13.5px;
      font-weight: 700;
      padding: 9px 20px;
      cursor: pointer;
      transition: all 0.12s ease;
      text-align: left;
    }

    .menu-btn .m-lbl::before {
      content: '> ';
      opacity: 0.72;
      font-family: 'JetBrains Mono', monospace;
    }

    .menu-btn:hover {
      background: rgba(255, 255, 255, 0.13);
      padding-left: 24px;
    }

    .menu-btn.active {
      background: rgba(255, 255, 255, 0.24);
      border-left: 4px solid #ffffff;
    }

    .pill-alert {
      background: #ff3b30;
      color: #ffffff;
      font-size: 10.5px;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 999px;
    }

    .side-group {
      padding: 11px 13px 4px;
    }

    .side-heading {
      font-size: 10.5px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      color: var(--text-secondary);
      margin-bottom: 6px;
    }

    .joined-sub-btn {
      display: flex;
      align-items: center;
      justify-content: space-between;
      width: 100%;
      text-align: left;
      background: var(--surface);
      color: var(--text-primary);
      border: 1px solid var(--border-soft);
      border-radius: 6px;
      padding: 7px 11px;
      margin-bottom: 5px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      box-shadow: var(--shadow-sm);
      transition: transform 0.1s ease;
    }

    .joined-sub-btn:hover {
      transform: translateX(2px);
    }

    .joined-sub-btn.active {
      background: var(--accent);
      color: #ffffff;
      border-color: var(--accent);
    }

    .recent-msg-box {
      background: var(--surface);
      border: 1px solid var(--border-soft);
      border-radius: var(--radius);
      padding: 9px 10px;
      box-shadow: var(--shadow-sm);
    }

    .recent-msg-item {
      padding: 6px 8px;
      border-radius: 5px;
      background: var(--surface-alt);
      margin-bottom: 5px;
      font-size: 11.5px;
      cursor: pointer;
      border: 1px solid transparent;
      transition: border-color 0.12s ease, background 0.12s ease;
    }

    .recent-msg-item:hover {
      background: var(--accent-soft);
      border-color: var(--accent);
    }

    .recent-msg-item:last-child {
      margin-bottom: 0;
    }

    .dock-me {
      padding: 12px 13px;
      margin-top: auto;
      background: rgba(255, 255, 255, 0.36);
      border-top: 1px solid var(--border-soft);
    }

    .dock-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 7px;
      gap: 6px;
    }

    .dock-row {
      display: flex;
      gap: 9px;
      align-items: flex-start;
    }

    .dock-pfp {
      width: 50px;
      height: 50px;
      border-radius: 7px;
      object-fit: cover;
      background: #94a3b8;
      flex-shrink: 0;
      border: 1px solid var(--border-soft);
    }

    .dock-col {
      flex: 1;
      min-width: 0;
    }

    .dock-status-lbl {
      font-size: 11px;
      font-weight: 700;
      display: flex;
      align-items: center;
      gap: 5px;
      margin-bottom: 4px;
    }

    .green-led {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #22c55e;
      box-shadow: 0 0 6px #22c55e;
    }

    .dock-form {
      display: flex;
      gap: 4px;
    }

    .dock-emoji {
      border: 1px solid var(--border-soft);
      border-radius: 5px;
      background: var(--surface);
      color: var(--text-primary);
      padding: 4px;
      font-size: 12.5px;
      cursor: pointer;
    }

    .dock-txt {
      flex: 1;
      min-width: 0;
      border: 1px solid var(--border-soft);
      border-radius: 5px;
      background: var(--surface);
      color: var(--text-primary);
      padding: 5px 7px;
      font-size: 11.5px;
      outline: none;
    }

    .dock-send {
      background: var(--accent);
      color: #ffffff;
      border: none;
      border-radius: 5px;
      padding: 5px 8px;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
    }

    .dock-bubble {
      margin-top: 6px;
      background: var(--accent);
      color: #ffffff;
      font-size: 11.5px;
      font-weight: 700;
      padding: 5px 8px;
      border-radius: 6px;
      word-break: break-word;
    }

    .main-pane {
      padding: 20px 28px 96px;
      overflow-y: auto;
    }

    .pane-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 14px;
      gap: 12px;
      flex-wrap: wrap;
    }

    .pane-header h1 {
      font-size: 25px;
      font-weight: 800;
      letter-spacing: -0.5px;
    }

    .whats-new-btn {
      text-align: right;
      cursor: pointer;
      color: var(--accent);
      user-select: none;
    }

    .whats-new-btn strong {
      display: block;
      font-size: 14.5px;
      font-weight: 800;
    }

    .whats-new-btn span {
      font-size: 11px;
      color: var(--text-secondary);
      font-style: italic;
    }

    .control-strip {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      margin-bottom: 14px;
      background: var(--surface);
      border: 1px solid var(--border-soft);
      padding: 9px 13px;
      border-radius: var(--radius);
      box-shadow: var(--shadow-sm);
    }

    .btn-cluster {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      align-items: center;
    }

    .tab-pill {
      background: var(--surface-sunken);
      color: var(--text-secondary);
      border: 1px solid var(--border-soft);
      border-radius: 5px;
      padding: 6px 11px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.12s ease;
    }

    .tab-pill:hover {
      color: var(--text-primary);
      border-color: var(--accent);
    }

    .tab-pill.active {
      background: var(--accent);
      color: #ffffff;
      border-color: var(--accent);
    }

    .card-surface {
      background: var(--surface);
      border: 1px solid var(--border-soft);
      border-radius: var(--radius);
      padding: 16px 18px;
      box-shadow: var(--shadow-sm);
      margin-bottom: 14px;
    }

    .row-flex {
      display: flex;
      gap: 9px;
      margin-bottom: 9px;
      flex-wrap: wrap;
    }

    .in-ctrl, .sel-ctrl, .ta-ctrl {
      width: 100%;
      border: 1px solid var(--border-soft);
      border-radius: 6px;
      background: var(--surface-sunken);
      color: var(--text-primary);
      padding: 9px 12px;
      font-size: 13px;
      outline: none;
      transition: border-color 0.14s ease;
    }

    .in-ctrl:focus, .sel-ctrl:focus, .ta-ctrl:focus {
      border-color: var(--accent);
    }

    .ta-ctrl {
      resize: vertical;
      min-height: 62px;
      margin-bottom: 9px;
    }

    .btn-primary {
      background: var(--accent);
      color: #ffffff;
      border: none;
      border-radius: 6px;
      padding: 8px 15px;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .btn-primary:hover {
      background: var(--accent-strong);
    }

    .btn-success {
      background: linear-gradient(180deg, #22c55e 0%, #15803d 100%);
      color: #ffffff;
      border: none;
      border-radius: 6px;
      padding: 7px 12px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }

    .btn-danger {
      background: linear-gradient(180deg, #ef4444 0%, #b91c1c 100%);
      color: #ffffff;
      border: none;
      border-radius: 6px;
      padding: 7px 12px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }

    .btn-warn {
      background: linear-gradient(180deg, #f59e0b 0%, #d97706 100%);
      color: #ffffff;
      border: none;
      border-radius: 6px;
      padding: 6px 11px;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .file-btn {
      background: var(--surface-sunken);
      color: var(--text-primary);
      border: 1px solid var(--border-soft);
      border-radius: 6px;
      padding: 7px 12px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }

    .file-btn:hover {
      background: var(--accent-soft);
      color: var(--accent);
      border-color: var(--accent);
    }

    .user-link {
      cursor: pointer;
      font-weight: 800;
      color: var(--text-primary);
    }

    .user-link:hover {
      color: var(--accent);
      text-decoration: underline;
    }

    .av-link {
      cursor: pointer;
      transition: transform 0.12s ease;
    }

    .av-link:hover {
      transform: scale(1.03);
    }

    .owner-badge {
      display: inline-block;
      background: linear-gradient(180deg, #fbbf24 0%, #d97706 100%);
      color: #1e1b08;
      font-size: 10px;
      font-weight: 800;
      padding: 1px 6px;
      border-radius: 4px;
      margin-left: 5px;
      vertical-align: middle;
      text-transform: uppercase;
    }

    .mod-badge {
      display: inline-block;
      background: var(--accent-soft);
      color: var(--accent);
      font-size: 10px;
      font-weight: 800;
      padding: 1px 6px;
      border-radius: 4px;
      margin-left: 5px;
      vertical-align: middle;
    }

    .ally-badge {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      background: #dcfce7;
      color: #166534;
      font-size: 11px;
      font-weight: 800;
      padding: 3px 8px;
      border-radius: 4px;
      border: 1px solid #86efac;
    }

    .enemy-badge {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      background: #fee2e2;
      color: #991b1b;
      font-size: 11px;
      font-weight: 800;
      padding: 3px 8px;
      border-radius: 4px;
      border: 1px solid #fca5a5;
    }

    .posts-list.view-rows, .forums-dir.view-rows {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .posts-list.view-boxed, .forums-dir.view-boxed {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(325px, 1fr));
      gap: 14px;
    }

    .posts-list.view-compact, .forums-dir.view-compact {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .post-item {
      background: var(--surface);
      border: 1px solid var(--border-soft);
      border-radius: var(--radius);
      box-shadow: var(--shadow-sm);
      display: grid;
      grid-template-columns: 112px 1fr;
      overflow: hidden;
    }

    .posts-list.view-compact .post-item {
      grid-template-columns: 64px 1fr;
    }

    .post-side {
      background: var(--surface-alt);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border-right: 1px solid var(--border-soft);
    }

    .post-pic {
      width: 100%;
      height: 108px;
      object-fit: cover;
      background: #cbd5e1;
    }

    .posts-list.view-compact .post-pic {
      height: 54px;
    }

    .read-btn {
      background: linear-gradient(180deg, #22c55e 0%, #15803d 100%);
      color: #ffffff;
      border: none;
      padding: 6px;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
      width: 100%;
    }

    .post-body-col {
      padding: 13px 16px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    .post-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 10px;
    }

    .post-dt {
      text-align: right;
      font-size: 11px;
      color: var(--text-secondary);
      font-family: 'JetBrains Mono', monospace;
    }

    .post-title {
      font-size: 17.5px;
      font-weight: 800;
      margin: 7px 0 3px;
    }

    .post-sub {
      font-size: 12.5px;
      font-weight: 700;
      color: var(--accent);
      margin-bottom: 5px;
    }

    .post-act-bar {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 6px;
      margin-top: 9px;
    }

    .act-chip {
      background: var(--accent-soft);
      color: var(--accent);
      border: none;
      border-radius: 5px;
      padding: 4px 9px;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .act-chip.active {
      background: var(--accent);
      color: #ffffff;
    }

    .rxn-chip {
      background: var(--surface-sunken);
      color: var(--text-primary);
      border: 1px solid var(--border-soft);
      border-radius: 5px;
      padding: 4px 7px;
      font-size: 11.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .rxn-chip.active {
      background: var(--accent-soft);
      color: var(--accent);
      border-color: var(--accent);
    }

    .meta-tag {
      background: var(--surface-sunken);
      color: var(--text-secondary);
      border-radius: 5px;
      padding: 3px 8px;
      font-size: 11px;
      font-weight: 700;
    }

    .thread-panel {
      display: none;
      margin-top: 10px;
      background: var(--surface-alt);
      border: 1px solid var(--border-soft);
      border-radius: 7px;
      padding: 11px;
    }

    .thread-panel.open {
      display: block;
    }

    .thread-text {
      font-size: 13px;
      line-height: 1.55;
      white-space: pre-wrap;
      margin-bottom: 9px;
    }

    .thread-img {
      max-width: 100%;
      max-height: 320px;
      border-radius: 6px;
      margin-bottom: 9px;
      display: block;
    }

    .sticker-inline {
      max-height: 92px;
      border-radius: 6px;
      margin-top: 4px;
      display: block;
    }

    .comment-box {
      background: var(--surface);
      border: 1px solid var(--border-soft);
      border-radius: 6px;
      padding: 8px 11px;
      margin-bottom: 7px;
      box-shadow: var(--shadow-sm);
    }

    .sub-replies {
      margin-top: 6px;
      margin-left: 14px;
      padding-left: 10px;
      border-left: 3px solid var(--accent);
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .sub-reply-box {
      background: var(--surface-sunken);
      border-radius: 5px;
      padding: 5px 8px;
      font-size: 11.5px;
    }

    .cards-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
      gap: 13px;
    }

    .section-hdr {
      font-size: 19px;
      font-weight: 800;
      margin: 20px 0 10px;
    }

    .person-tile {
      background: var(--surface);
      border: 1px solid var(--border-soft);
      border-radius: var(--radius);
      box-shadow: var(--shadow-sm);
      display: flex;
      overflow: hidden;
      min-height: 98px;
    }

    .person-tile img {
      width: 88px;
      height: 100%;
      object-fit: cover;
      background: #cbd5e1;
      flex-shrink: 0;
    }

    .person-tile-body {
      padding: 10px 12px;
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }

    .status-tag-bubble {
      background: var(--accent);
      color: #ffffff;
      font-size: 11px;
      font-weight: 700;
      padding: 4px 8px;
      border-radius: 6px;
      margin-bottom: 4px;
      align-self: flex-start;
    }

    .offline-date-txt {
      font-size: 10.5px;
      color: var(--text-secondary);
      font-style: italic;
      text-align: right;
      margin-bottom: 2px;
    }

    @keyframes postitShimmer {
      0%, 100% { box-shadow: 0 4px 12px rgba(234, 179, 8, 0.32); }
      50% { box-shadow: 0 6px 20px rgba(236, 72, 153, 0.42); }
    }

    .glitter-postit {
      background: linear-gradient(135deg, #fef9c3 0%, #fde047 52%, #fbcfe8 100%);
      color: #291d05;
      border: 2px dashed #eab308;
      border-radius: 8px;
      padding: 10px;
      animation: postitShimmer 4s ease-in-out infinite;
    }

    .glitter-postit img {
      width: 100%;
      max-height: 145px;
      object-fit: contain;
      background: rgba(255, 255, 255, 0.78);
      border-radius: 5px;
      margin-top: 6px;
    }

    .sketch-pad {
      border: 2px solid #eab308;
      border-radius: 7px;
      background: #fffef0;
      cursor: crosshair;
      touch-action: none;
      display: block;
    }

    .chats-split {
      display: grid;
      grid-template-columns: 285px 1fr;
      gap: 14px;
      min-height: 465px;
    }

    .chat-thread-btn {
      display: flex;
      justify-content: space-between;
      align-items: center;
      width: 100%;
      text-align: left;
      border: 1px solid var(--border-soft);
      background: var(--surface-sunken);
      color: var(--text-primary);
      border-radius: 6px;
      padding: 8px 11px;
      font-size: 12.5px;
      font-weight: 700;
      margin-bottom: 5px;
      cursor: pointer;
    }

    .chat-thread-btn.active {
      background: var(--accent);
      color: #ffffff;
      border-color: var(--accent);
    }

    .chat-scroll {
      height: 295px;
      overflow-y: auto;
      background: var(--surface-alt);
      border: 1px solid var(--border-soft);
      border-radius: 6px;
      padding: 11px;
      margin-bottom: 8px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .chat-line {
      background: var(--surface);
      border: 1px solid var(--border-soft);
      border-radius: 5px;
      padding: 7px 10px;
      font-size: 12.5px;
      box-shadow: var(--shadow-sm);
    }

    .sticker-tray {
      background: var(--surface-sunken);
      border: 1px solid var(--border-soft);
      border-radius: 7px;
      padding: 8px;
      margin-bottom: 8px;
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(76px, 1fr));
      gap: 6px;
    }

    .sticker-opt {
      background: var(--surface);
      border: 1px solid var(--border-soft);
      border-radius: 5px;
      padding: 4px;
      cursor: pointer;
      text-align: center;
      font-size: 10.5px;
      font-weight: 700;
    }

    .sticker-opt:hover {
      border-color: var(--accent);
      transform: scale(1.03);
    }

    .sticker-opt img {
      width: 100%;
      height: 52px;
      object-fit: cover;
      border-radius: 4px;
      display: block;
      margin-bottom: 2px;
    }

    .profile-hero {
      height: 185px;
      border-radius: var(--radius);
      background-size: cover;
      background-position: center;
      background-color: var(--accent);
      padding: 16px;
      display: flex;
      align-items: flex-end;
      margin-bottom: 14px;
      box-shadow: var(--shadow-sm);
      border: 1px solid var(--border-soft);
    }

    .profile-hero-card {
      display: flex;
      align-items: center;
      gap: 14px;
      background: rgba(15, 23, 42, 0.78);
      color: #ffffff;
      padding: 11px 16px;
      border-radius: 8px;
      backdrop-filter: blur(4px);
    }

    .profile-hero-card img {
      width: 62px;
      height: 62px;
      border-radius: 7px;
      object-fit: cover;
      border: 2px solid rgba(255, 255, 255, 0.32);
    }

    .media-gallery-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(155px, 1fr));
      gap: 10px;
    }

    .media-gallery-grid img {
      width: 100%;
      height: 125px;
      object-fit: cover;
      border-radius: 6px;
      box-shadow: var(--shadow-sm);
      border: 1px solid var(--border-soft);
    }

    .pqcmedia-player {
      width: 100%;
      max-height: 245px;
      border-radius: 7px;
      background: #0f172a;
      display: block;
      margin-bottom: 8px;
    }

    .floating-chat-launcher {
      position: fixed;
      right: 20px;
      bottom: 18px;
      z-index: 50;
    }

    .floating-chat-toggle {
      background: var(--accent);
      color: #ffffff;
      border: none;
      border-radius: 999px;
      padding: 11px 19px;
      font-size: 13px;
      font-weight: 800;
      cursor: pointer;
      box-shadow: var(--shadow-lg);
    }

    .floating-chat-window {
      position: fixed;
      right: 20px;
      bottom: 66px;
      width: 380px;
      max-width: calc(100vw - 28px);
      background: var(--surface);
      color: var(--text-primary);
      border: 1px solid var(--border-soft);
      border-radius: var(--radius);
      box-shadow: var(--shadow-lg);
      padding: 13px;
      z-index: 55;
    }

    #auth-gate {
      position: fixed;
      inset: 0;
      background-color: var(--bg-canvas);
      background-image: radial-gradient(var(--bg-dot) 1px, transparent 1px);
      background-size: 16px 16px;
      display: flex;
      align-items: center;
      justify-content: center;
      z-index: 100;
    }

    .auth-box {
      background: var(--surface);
      border: 1px solid var(--border-soft);
      padding: 28px;
      border-radius: 10px;
      box-shadow: var(--shadow-lg);
      width: 100%;
      max-width: 395px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .hidden {
      display: none !important;
    }

    @media (max-width: 860px) {
      .top-header {
        grid-template-columns: 180px 1fr;
      }
      .app-body {
        grid-template-columns: 220px 1fr;
      }
      .chats-split {
        grid-template-columns: 1fr;
      }
    }
""")

# Generate explicit responsive, layout, elevation, and typography CSS helper definitions
for step in range(1, 61):
    w(f"""    .elev-{step} {{ box-shadow: 0 {step}px {step * 2}px rgba(15, 23, 42, 0.08); }}""")
for pct in range(5, 105, 5):
    w(f"""    .w-pct-{pct} {{ width: {pct}%; }}""")
for px in range(2, 66, 2):
    w(f"""    .gap-px-{px} {{ gap: {px}px; }}""")
    w(f"""    .rad-px-{px} {{ border-radius: {px}px; }}""")

w("""  </style>
</head>
<body>

<!-- AUTHENTICATION GATE -->
<div id="auth-gate">
  <div class="auth-box">
    <div style="font-size:29px; font-weight:800; letter-spacing:-0.6px;">
      <span style="color:#ff3b30;">PQC</span><span style="color:var(--accent);">hat</span>
    </div>
    <p style="font-size:12.5px; color:var(--text-secondary);">Public Quotum Chat &amp; PQCmedia — Sign in or register.</p>
    <input type="text" id="auth-username" class="in-ctrl" maxlength="28" placeholder="Account username (e.g. lahsdev)" />
    <input type="email" id="auth-email" class="in-ctrl" placeholder="Email address" />
    <input type="password" id="auth-password" class="in-ctrl" placeholder="Password (min. 6 characters)" />
    <button class="btn-primary" onclick="authSignIn()">Sign In</button>
    <button class="tab-pill" style="padding:9px; text-align:center;" onclick="authSignUp()">Create Account</button>
    <p id="auth-err" style="color:var(--danger); font-size:12px; font-weight:700;"></p>
  </div>
</div>

<!-- TOP BAR -->
<header class="top-header" id="top-bar">
  <div class="brand-box" onclick="openSection('home', document.querySelector('.menu-btn'))">
    <span class="brand-title"><span class="pqc">PQC</span><span class="hat">hat</span></span>
    <span class="brand-tag">PQCmedia</span>
  </div>
  <div class="header-right">
    <div class="search-wrap">
      <input type="text" id="global-search" class="search-box" placeholder="Search posts, PQCmedia, groups, or members..." oninput="runGlobalSearch()" />
      <button class="btn-primary" onclick="runGlobalSearch()">Search</button>
    </div>

    <div class="header-controls">
      <button class="notif-icon-btn" id="notif-toggle-btn" type="button">
        <span>Notifications</span>
        <span class="notif-dot hidden" id="notif-badge">0</span>
      </button>
      <button class="active-green-btn" id="top-active-btn" type="button">
        0 users online
      </button>
      <button class="logout-top-btn" type="button" onclick="authSignOut()">Log Out</button>
    </div>
  </div>
</header>

<!-- NOTIFICATIONS POPOVER -->
<div class="top-popover hidden" id="notif-popover">
  <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:9px;">
    <strong style="font-size:14px;">Notifications</strong>
    <button class="tab-pill" type="button" onclick="markNotificationsRead()">Mark All Read</button>
  </div>
  <div id="notif-list"></div>
</div>

<!-- ACTIVE USERS POPOVER -->
<div class="top-popover hidden" id="active-popover">
  <div style="font-size:14px; font-weight:800; margin-bottom:8px;">Active Users</div>
  <div style="font-size:11px; font-weight:800; color:var(--ok); margin-bottom:5px;">Online Now</div>
  <div id="pop-online-list" style="margin-bottom:10px;"></div>
  <div style="font-size:11px; font-weight:800; color:var(--text-secondary); margin-bottom:5px;">Offline (Last Online)</div>
  <div id="pop-offline-list"></div>
</div>

<!-- BODY SHELL -->
<div class="app-body">
  <aside class="left-sidebar">
    <div>
      <nav class="side-menu">
        <button class="menu-btn active" onclick="openSection('home', this)"><span class="m-lbl">Home</span></button>
        <button class="menu-btn" onclick="openSection('forums', this)"><span class="m-lbl">Groups &amp; Forums</span></button>
        <button class="menu-btn" onclick="openSection('videos', this)"><span class="m-lbl">PQCmedia</span></button>
        <button class="menu-btn" onclick="openSection('chats', this)"><span class="m-lbl">Chats &amp; Groups</span></button>
        <button class="menu-btn" onclick="openSection('friends', this)">
          <span class="m-lbl">Friends</span>
          <span class="pill-alert hidden" id="side-req-badge">0</span>
        </button>
        <button class="menu-btn" onclick="openSection('account', this)"><span class="m-lbl">My Profile</span></button>
      </nav>

      <div class="side-group">
        <div class="side-heading">Joined Groups</div>
        <div id="sidebar-joined-list">
          <div style="font-size:12px; color:var(--text-secondary); padding:3px 2px;">No joined groups yet.</div>
        </div>
      </div>

      <div class="side-group">
        <div class="side-heading">Recent Messages</div>
        <div class="recent-msg-box" id="sidebar-recent-messages">
          <div style="font-size:11.5px; color:var(--text-secondary);">No recent chat messages yet.</div>
        </div>
      </div>
    </div>

    <div class="dock-me">
      <div class="dock-top">
        <span class="user-link" id="dock-username" onclick="viewUserProfile(me?.uid)">Loading...</span>
        <span style="font-size:10.5px; color:var(--accent); font-weight:700;" id="dock-song"></span>
      </div>
      <div class="dock-row">
        <img id="dock-pfp" class="dock-pfp av-link" src="https://api.dicebear.com/9.x/identicon/svg?seed=pqc" alt="pfp" onclick="viewUserProfile(me?.uid)" />
        <div class="dock-col">
          <div class="dock-status-lbl">Status; <span class="green-led"></span></div>
          <div class="dock-form">
            <select id="dock-emoji" class="dock-emoji" title="Emoji required">
              <option value="🐷">🐷</option>
              <option value="🎧">🎧</option>
              <option value="🔥">🔥</option>
              <option value="✨">✨</option>
              <option value="🎮">🎮</option>
              <option value="☕">☕</option>
              <option value="🇬🇧">🇬🇧</option>
              <option value="🛡️">🛡️</option>
              <option value="💎">💎</option>
              <option value="🚀">🚀</option>
            </select>
            <input type="text" id="dock-status-txt" class="dock-txt" maxlength="60" placeholder="Status..." />
            <button class="dock-send" onclick="sendDockStatus()">Send</button>
          </div>
          <div id="dock-status-err" style="font-size:10.5px; color:var(--danger); font-weight:700; margin-top:2px;"></div>
          <div class="dock-bubble" id="dock-status-live">🐷 Online</div>
        </div>
      </div>
    </div>
  </aside>

  <main class="main-pane" id="main-workspace">

    <!-- 1. HOME FEED -->
    <section id="sec-home">
      <div class="pane-header">
        <h1 id="home-greeting">Welcome!</h1>
        <div class="whats-new-btn" onclick="renderHomeFeed()">
          <strong>What's new?</strong>
          <span>(refreshes the feed)</span>
        </div>
      </div>

      <div class="control-strip">
        <div class="btn-cluster">
          <span class="meta-tag" style="background:var(--accent-soft); color:var(--accent);">World Feed</span>
          <button class="tab-pill active" onclick="setHomeFilter('all', this)">All Posts</button>
          <button class="tab-pill" onclick="setHomeFilter('photos', this)">Photos</button>
          <button class="tab-pill" onclick="setHomeFilter('stickers', this)">Stickers</button>
          <button class="tab-pill" onclick="setHomeFilter('reposts', this)">Reposts</button>
        </div>
        <div class="btn-cluster">
          <button class="tab-pill active" onclick="setHomeAlgo('newest', this)">Newest</button>
          <button class="tab-pill" onclick="setHomeAlgo('liked', this)">Most Liked</button>
          <button class="tab-pill" onclick="setHomeAlgo('score', this)">Top Score</button>
          <button class="tab-pill" onclick="setHomeAlgo('random', this)">Random</button>
        </div>
      </div>

      <div class="card-surface">
        <div class="row-flex">
          <input type="text" id="home-post-title" class="in-ctrl" maxlength="100" placeholder="Post title..." />
          <input type="text" id="home-post-sub" class="in-ctrl" maxlength="120" placeholder="Subtitle (optional)..." />
        </div>
        <textarea id="home-post-body" class="ta-ctrl" maxlength="2000" placeholder="Write a post for World..."></textarea>

        <div id="home-sticker-tray" class="sticker-tray hidden"></div>

        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
          <div class="btn-cluster">
            <label class="file-btn">
              Upload Photo
              <input type="file" id="home-post-file" accept="image/*" class="hidden" onchange="onHomePhotoSelected(this)" />
            </label>
            <button type="button" class="tab-pill" onclick="toggleStickerTray('home-sticker-tray', 'home')">Stickers</button>
            <span id="home-post-file-lbl" style="font-size:12px; color:var(--text-secondary); font-weight:600;"></span>
          </div>
          <button class="btn-primary" onclick="publishHomePost()">Publish to World</button>
        </div>
      </div>

      <div class="posts-list view-rows" id="home-posts-list"></div>

      <h2 class="section-hdr">What your friends are doing:</h2>
      <div class="cards-grid" id="home-friends-activity"></div>
    </section>

    <!-- 2. GROUPS & FORUMS -->
    <section id="sec-forums" class="hidden">
      <div class="pane-header">
        <h1 id="forums-title">Groups &amp; Forums</h1>
        <div class="btn-cluster">
          <button class="tab-pill active" id="vstyle-rows" onclick="setForumViewStyle('view-rows', this)">Rows View</button>
          <button class="tab-pill" id="vstyle-boxed" onclick="setForumViewStyle('view-boxed', this)">Boxed View</button>
          <button class="tab-pill" id="vstyle-compact" onclick="setForumViewStyle('view-compact', this)">Compact View</button>
          <button class="tab-pill hidden" id="forum-dir-back" onclick="openSingleForum(null)">All Groups</button>
        </div>
      </div>

      <div class="card-surface" id="forum-create-card" style="max-width:600px;">
        <h3 style="font-size:15.5px; font-weight:800; margin-bottom:4px;">Create a Group &amp; Forum</h3>
        <p style="font-size:12px; color:var(--text-secondary); margin-bottom:9px;">1 group per account. You are Owner/Moderator by default, and joining a group adds you to its group chat automatically.</p>
        <div class="row-flex">
          <input type="text" id="new-forum-title" class="in-ctrl" maxlength="32" placeholder="Group name (e.g. BrickBuilders)" />
          <input type="text" id="new-forum-shout" class="in-ctrl" maxlength="100" placeholder="Initial Group Shout..." />
        </div>
        <input type="text" id="new-forum-desc" class="in-ctrl" maxlength="160" style="margin-bottom:9px;" placeholder="Group description..." />
        <button class="btn-primary" onclick="createForumRoom()">Create Group</button>
      </div>

      <div class="forums-dir view-rows" id="forums-directory-list"></div>

      <div id="forum-board-view" class="hidden">
        <div class="card-surface" id="forum-active-meta"></div>
        <div class="card-surface" id="forum-diplomacy-panel"></div>

        <div class="card-surface">
          <div class="row-flex">
            <input type="text" id="f-thread-title" class="in-ctrl" maxlength="100" placeholder="Wall post title..." />
            <input type="text" id="f-thread-sub" class="in-ctrl" maxlength="120" placeholder="Subtitle (optional)..." />
          </div>
          <textarea id="f-thread-body" class="ta-ctrl" maxlength="2000" placeholder="Post on the group wall..."></textarea>
          <div id="forum-sticker-tray" class="sticker-tray hidden"></div>
          <div class="btn-cluster">
            <button type="button" class="tab-pill" onclick="toggleStickerTray('forum-sticker-tray', 'forum')">Stickers</button>
            <span id="forum-sticker-lbl" style="font-size:12px; color:var(--accent); font-weight:700;"></span>
            <button class="btn-primary" id="f-thread-post-btn">Post to Wall</button>
          </div>
        </div>

        <div class="posts-list view-rows" id="forum-threads-list"></div>
      </div>
    </section>

    <!-- 3. PQCMEDIA -->
    <section id="sec-videos" class="hidden">
      <div class="pane-header">
        <h1>PQCmedia</h1>
        <span class="meta-tag">Upload your own videos &amp; media • Your profile is your channel</span>
      </div>

      <div class="card-surface" style="max-width:640px;">
        <h3 style="font-size:15.5px; font-weight:800; margin-bottom:4px;">Upload Your Media to PQCmedia</h3>
        <p style="font-size:12px; color:var(--text-secondary); margin-bottom:9px;">Only direct uploaded media files from your device are allowed. Published directly to your profile channel.</p>
        <input type="text" id="vid-title" class="in-ctrl" maxlength="90" style="margin-bottom:8px;" placeholder="Media title..." />
        <textarea id="vid-desc" class="ta-ctrl" maxlength="800" placeholder="Media description..."></textarea>
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
          <div class="btn-cluster">
            <label class="file-btn">
              Select Video / Media File
              <input type="file" id="pqcmedia-file-in" accept="video/*,image/*" class="hidden" onchange="onPqcMediaSelected(this)" />
            </label>
            <span id="pqcmedia-file-lbl" style="font-size:12px; color:var(--text-secondary); font-weight:700;"></span>
          </div>
          <button class="btn-primary" onclick="publishPqcMedia()">Upload to Channel</button>
        </div>
        <div id="pqcmedia-err" style="font-size:12px; color:var(--danger); font-weight:700; margin-top:6px;"></div>
      </div>

      <div class="cards-grid" id="videos-feed-grid"></div>
    </section>

    <!-- 4. CHATS & GROUPS -->
    <section id="sec-chats" class="hidden">
      <div class="pane-header">
        <h1>Chats &amp; Private Groups</h1>
        <button class="btn-success" onclick="toggleGroupCreator()">+ New Private Group</button>
      </div>

      <div class="card-surface hidden" id="group-creator-card" style="max-width:580px;">
        <h3 style="font-size:15px; font-weight:800; margin-bottom:8px;">Create Private Group Chat</h3>
        <input type="text" id="grp-name-in" class="in-ctrl" maxlength="40" style="margin-bottom:8px;" placeholder="Group chat name..." />
        <div style="font-size:12px; font-weight:700; margin-bottom:6px;">Select friends to add:</div>
        <div id="grp-friend-checkboxes" style="display:flex; flex-wrap:wrap; gap:8px; margin-bottom:10px;"></div>
        <button class="btn-primary" onclick="createPrivateGroup()">Create Group</button>
      </div>

      <div class="chats-split">
        <div class="card-surface" style="margin-bottom:0;">
          <div style="font-weight:800; font-size:13.5px; margin-bottom:8px;">Your Chats &amp; Group Rooms</div>
          <div id="all-chats-list"></div>
        </div>
        <div class="card-surface" style="margin-bottom:0; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; gap:8px; flex-wrap:wrap;">
              <strong style="font-size:14.5px;" id="active-chat-title">Select a chat</strong>
              <div class="btn-cluster">
                <button class="btn-warn hidden" id="chat-glitter-toggle-btn" onclick="toggleChatGlitterDrawer()">Glitter Sticky Note</button>
                <button class="btn-warn hidden" id="chat-nudge-btn" onclick="sendChatNudge()">Nudge!</button>
                <button class="btn-danger hidden" id="chat-leave-btn" onclick="leaveCurrentChat()">Leave Chat</button>
              </div>
            </div>

            <div id="chat-glitter-drawer" class="glitter-postit hidden" style="margin-bottom:8px;">
              <div style="font-size:12px; font-weight:800; margin-bottom:6px;">Draw &amp; Stick a Glitter Post-it Note in Chat (Friends-Only Visibility)</div>
              <div class="row-flex" style="margin-bottom:0;">
                <canvas id="chat-glitter-canvas" class="sketch-pad" width="230" height="105"></canvas>
                <div style="flex:1; min-width:180px;">
                  <input type="text" id="chat-glitter-txt" class="in-ctrl" maxlength="120" style="margin-bottom:6px; background:#fff;" placeholder="Sticky note message..." />
                  <div class="btn-cluster">
                    <button type="button" class="tab-pill" onclick="clearChatGlitterCanvas()">Clear</button>
                    <button type="button" class="btn-primary" onclick="sendChatGlitterCard()">Send Glitter Card</button>
                  </div>
                </div>
              </div>
            </div>

            <div class="chat-scroll" id="active-chat-messages"></div>
          </div>

          <div>
            <div id="chat-sticker-tray" class="sticker-tray hidden"></div>
            <div class="row-flex" style="margin-bottom:0;">
              <select id="chat-emoji-pick" class="sel-ctrl" style="max-width:74px;" onchange="appendChatEmoji(this)">
                <option value="">😀</option>
                <option value="😂">😂</option>
                <option value="🔥">🔥</option>
                <option value="❤️">❤️</option>
                <option value="👍">👍</option>
                <option value="🎉">🎉</option>
                <option value="🇬🇧">🇬🇧</option>
                <option value="😎">😎</option>
                <option value="💀">💀</option>
              </select>
              <button type="button" class="tab-pill" onclick="toggleStickerTray('chat-sticker-tray', 'chat')">Stickers</button>
              <input type="text" id="active-chat-input" class="in-ctrl" style="flex:1;" maxlength="400" placeholder="Type a message..." />
              <button class="btn-primary" onclick="sendActiveChatMessage()">Send</button>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. FRIENDS -->
    <section id="sec-friends" class="hidden">
      <div class="pane-header"><h1>Friends</h1></div>

      <h3 class="section-hdr" style="margin-top:4px;">Incoming Friend Requests</h3>
      <div class="cards-grid" id="friend-requests-list"></div>

      <h3 class="section-hdr">Your Friends</h3>
      <div class="cards-grid" id="accepted-friends-list"></div>

      <h3 class="section-hdr">All Members</h3>
      <div class="cards-grid" id="all-members-list"></div>
    </section>

    <!-- 6. MY PROFILE -->
    <section id="sec-account" class="hidden">
      <div class="pane-header">
        <h1>My Profile &amp; Customiser</h1>
        <button class="btn-danger" onclick="authSignOut()">Log Out</button>
      </div>

      <div id="my-profile-stage" style="padding:14px; border-radius:var(--radius); background-size:cover; background-position:center; margin-bottom:14px;">
        <div class="profile-hero" id="my-hero-banner" style="margin-bottom:0;">
          <div class="profile-hero-card">
            <img id="my-hero-pfp" src="" alt="pfp" />
            <div>
              <div style="font-size:19px; font-weight:800;" id="my-hero-name">User</div>
              <div style="font-size:11.5px; opacity:0.85;" id="my-hero-handle">@user</div>
              <div style="font-size:12px; margin-top:2px;" id="my-hero-status">🐷 Online</div>
              <div style="font-size:11.5px; color:#93c5fd;" id="my-hero-song"></div>
              <div style="font-size:11.5px; opacity:0.9;" id="my-hero-bio"></div>
            </div>
          </div>
        </div>
      </div>

      <div class="card-surface" style="max-width:660px;">
        <h3 style="font-size:15.5px; font-weight:800; margin-bottom:10px;">Display Name, Preset Themes &amp; Profile Uploads</h3>
        <div class="row-flex">
          <div style="flex:1;">
            <label style="font-size:11.5px; font-weight:700; display:block; margin-bottom:3px;">Display Name</label>
            <input type="text" id="prof-display-in" class="in-ctrl" maxlength="32" placeholder="Display name..." />
          </div>
          <div style="flex:1;">
            <label style="font-size:11.5px; font-weight:700; display:block; margin-bottom:3px;">App Preset Theme</label>
            <select id="preset-theme-select" class="sel-ctrl" onchange="applyPresetTheme(this.value)">
              <option value="classic-blue">Classic Blue</option>
              <option value="hyves-orange">Hyves Orange</option>
              <option value="roblox-classic">Classic Brick Blue</option>
              <option value="mint-retro">Mint Retro</option>
              <option value="midnight-slate">Midnight Slate</option>
              <option value="royal-purple">Royal Purple</option>
            </select>
          </div>
        </div>

        <div class="row-flex">
          <div style="flex:1;">
            <label style="font-size:11.5px; font-weight:700; display:block; margin-bottom:3px;">Now Playing / Song</label>
            <input type="text" id="prof-song-in" class="in-ctrl" maxlength="80" placeholder="Song title..." />
          </div>
        </div>

        <label style="font-size:11.5px; font-weight:700; display:block; margin-bottom:3px;">Profile Bio</label>
        <textarea id="prof-bio-in" class="ta-ctrl" maxlength="300" placeholder="About me..."></textarea>

        <div class="row-flex" style="margin-bottom:11px;">
          <label class="file-btn">
            Upload Avatar
            <input type="file" accept="image/*" class="hidden" onchange="uploadProfileAsset(this, 'pfp')" />
          </label>
          <label class="file-btn">
            Upload Header Banner
            <input type="file" accept="image/*" class="hidden" onchange="uploadProfileAsset(this, 'banner')" />
          </label>
          <label class="file-btn">
            Upload Profile-Only Background
            <input type="file" accept="image/*" class="hidden" onchange="uploadProfileAsset(this, 'profileBg')" />
          </label>
          <button type="button" class="tab-pill" onclick="clearProfileBg()">Clear Profile BG</button>
        </div>

        <button class="btn-primary" onclick="saveProfileSettings()">Save Profile Changes</button>
        <span id="prof-save-feedback" style="margin-left:10px; font-size:12px; font-weight:700; color:var(--ok);"></span>
      </div>

      <div class="card-surface" style="max-width:660px;">
        <h3 style="font-size:15.5px; font-weight:800; margin-bottom:8px;">My Media Gallery</h3>
        <label class="file-btn" style="display:inline-block; margin-bottom:10px;">
          Add Photo to My Gallery
          <input type="file" accept="image/*" class="hidden" onchange="addMediaToGallery(this)" />
        </label>
        <div class="media-gallery-grid" id="my-media-gallery"></div>
      </div>
    </section>

    <!-- 7. MEMBER PROFILE VIEWER -->
    <section id="sec-profile-view" class="hidden">
      <div class="pane-header">
        <h1 id="vp-title">Member Profile</h1>
        <button class="tab-pill" onclick="openSection('home', document.querySelector('.menu-btn'))">Back to Home</button>
      </div>

      <div id="vp-stage" style="padding:15px; border-radius:var(--radius); background-size:cover; background-position:center;">
        <div class="profile-hero" id="vp-banner">
          <div class="profile-hero-card">
            <img id="vp-pfp" src="" alt="pfp" />
            <div>
              <div style="font-size:20px; font-weight:800;" id="vp-name">User</div>
              <div style="font-size:11.5px; opacity:0.85;" id="vp-handle">@user</div>
              <div style="font-size:12px; margin-top:2px;" id="vp-status">🐷 Online</div>
              <div style="font-size:11.5px; color:#93c5fd;" id="vp-song"></div>
              <div style="font-size:11.5px; margin-top:3px;" id="vp-bio"></div>
            </div>
          </div>
        </div>

        <div class="card-surface">
          <div class="btn-cluster" id="vp-actions"></div>
        </div>

        <div class="card-surface" id="vp-glitter-box">
          <h3 style="font-size:15px; font-weight:800; margin-bottom:4px;">Friends-Only Glitter Sticky Notes</h3>
          <p style="font-size:12px; color:var(--text-secondary); margin-bottom:8px;">Draw lines and write a note on a yellow post-it card to stick on your friend's profile. Only friends can see these.</p>
          <div id="vp-glitter-composer" class="hidden" style="margin-bottom:12px;">
            <div class="row-flex">
              <canvas id="glitter-draw-canvas" class="sketch-pad" width="260" height="120"></canvas>
              <div style="flex:1; min-width:200px;">
                <input type="text" id="glitter-note-txt" class="in-ctrl" maxlength="120" style="margin-bottom:7px;" placeholder="Write sticky note text..." />
                <div class="btn-cluster">
                  <button type="button" class="tab-pill" onclick="clearGlitterCanvas()">Clear Drawing</button>
                  <button type="button" class="btn-warn" id="vp-stick-glitter-btn">Stick Glitter Card</button>
                </div>
              </div>
            </div>
          </div>
          <div class="cards-grid" id="vp-glitter-notes-list"></div>
        </div>

        <div class="card-surface">
          <h3 style="font-size:15px; font-weight:800; margin-bottom:8px;">PQCmedia Channel Uploads</h3>
          <div class="cards-grid" id="vp-channel-videos"></div>
        </div>

        <div class="card-surface">
          <h3 style="font-size:15px; font-weight:800; margin-bottom:8px;">Media Gallery</h3>
          <div class="media-gallery-grid" id="vp-gallery"></div>
        </div>

        <div class="card-surface">
          <h3 style="font-size:15px; font-weight:800; margin-bottom:8px;">Profile Wall Notes</h3>
          <div class="row-flex">
            <input type="text" id="vp-wallnote-in" class="in-ctrl" maxlength="200" placeholder="Leave a wall note (10s cooldown)..." />
            <button class="btn-primary" id="vp-wallnote-btn">Post Note</button>
          </div>
          <div id="vp-wallnote-err" style="font-size:11.5px; color:var(--danger); font-weight:700; margin-bottom:6px;"></div>
          <div id="vp-wallnotes"></div>
        </div>
      </div>
    </section>

    <!-- 8. SEARCH RESULTS -->
    <section id="sec-search" class="hidden">
      <div class="pane-header">
        <h1>Search Results</h1>
        <button class="tab-pill" onclick="openSection('home', document.querySelector('.menu-btn'))">Back to Home</button>
      </div>
      <h3 class="section-hdr" style="margin-top:0;">Posts</h3>
      <div class="posts-list view-rows" id="sr-posts"></div>
      <h3 class="section-hdr">PQCmedia</h3>
      <div class="cards-grid" id="sr-videos"></div>
      <h3 class="section-hdr">Groups &amp; Forums</h3>
      <div class="cards-grid" id="sr-forums"></div>
      <h3 class="section-hdr">Members</h3>
      <div class="cards-grid" id="sr-members"></div>
    </section>

  </main>
</div>

<!-- BOTTOM-RIGHT OPENABLE PUBLIC WORLD CHATBOX -->
<div class="floating-chat-window hidden" id="floating-world-chat">
  <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:7px;">
    <strong style="font-size:13px;">World Chatbox</strong>
    <span style="font-size:10.5px; color:var(--text-secondary);">Max 150 chars • 3s cooldown</span>
  </div>
  <div class="chat-scroll" style="height:200px;" id="float-chat-msgs"></div>
  <div id="float-sticker-tray" class="sticker-tray hidden"></div>
  <div class="row-flex" style="margin-bottom:3px;">
    <select class="sel-ctrl" style="max-width:66px; padding:6px;" onchange="appendFloatEmoji(this)">
      <option value="">😀</option>
      <option value="😂">😂</option>
      <option value="🔥">🔥</option>
      <option value="❤️">❤️</option>
      <option value="👍">👍</option>
      <option value="🇬🇧">🇬🇧</option>
    </select>
    <button type="button" class="tab-pill" onclick="toggleStickerTray('float-sticker-tray', 'float')">Stickers</button>
    <input type="text" id="float-chat-in" class="in-ctrl" style="flex:1;" maxlength="150" placeholder="Say something..." />
    <button class="btn-primary" onclick="sendFloatWorldChat()">Send</button>
  </div>
  <div id="float-chat-err" style="font-size:11px; color:var(--danger); font-weight:700;"></div>
</div>

<div class="floating-chat-launcher" id="floating-chat-launcher">
  <button class="floating-chat-toggle" onclick="toggleFloatingChat()">World Chat</button>
</div>

<script type="module">
  import { initializeApp } from "https://www.gstatic.com/firebasejs/11.0.2/firebase-app.js";
  import {
    getAuth,
    createUserWithEmailAndPassword,
    signInWithEmailAndPassword,
    onAuthStateChanged,
    signOut
  } from "https://www.gstatic.com/firebasejs/11.0.2/firebase-auth.js";
  import {
    getFirestore,
    collection,
    addDoc,
    setDoc,
    doc,
    updateDoc,
    deleteDoc,
    onSnapshot,
    arrayUnion,
    arrayRemove
  } from "https://www.gstatic.com/firebasejs/11.0.2/firebase-firestore.js";

  const firebaseConfig = {
    apiKey: "AIzaSyDXJFI9fSJ4VUDogQR92b24JYLE1PaNzvY",
    authDomain: "pqchat-270c5.firebaseapp.com",
    projectId: "pqchat-270c5",
    storageBucket: "pqchat-270c5.firebasestorage.app",
    messagingSenderId: "591526573058",
    appId: "1:591526573058:web:21d4b75b8c0b7f6387231b",
    measurementId: "G-GT3XK04SS8"
  };

  const app = initializeApp(firebaseConfig);
  const auth = getAuth(app);
  const db = getFirestore(app);

  const SITE_OWNER_USERNAME = "lahsdev";

  const STICKER_PACK = [
    { id: "gg", label: "GG!", url: "https://media.tenor.com/images/8e3d9e3c6b9b4b429b8e1f0d9e0f2a11/tenor.gif", fallback: "https://api.dicebear.com/9.x/fun-emoji/svg?seed=GG" },
    { id: "hype", label: "Hype!", url: "https://api.dicebear.com/9.x/fun-emoji/svg?seed=HypeFire" },
    { id: "cheers", label: "Cheers!", url: "https://api.dicebear.com/9.x/fun-emoji/svg?seed=TeaCheers" },
    { id: "oof", label: "Oof!", url: "https://api.dicebear.com/9.x/fun-emoji/svg?seed=ClassicOof" },
    { id: "party", label: "Party!", url: "https://api.dicebear.com/9.x/fun-emoji/svg?seed=PartyTime" },
    { id: "cool", label: "Cool", url: "https://api.dicebear.com/9.x/fun-emoji/svg?seed=CoolShades" },
    { id: "brilliant", label: "Brilliant!", url: "https://api.dicebear.com/9.x/fun-emoji/svg?seed=BrilliantStar" },
    { id: "legend", label: "Legend", url: "https://api.dicebear.com/9.x/fun-emoji/svg?seed=LegendCrown" }
  ];

  let me = null;
  let meProfile = null;
  let usersById = {};
  let usersList = [];
  let postsList = [];
  let forumsList = [];
  let videosList = [];
  let worldChatList = [];
  let groupChatsList = [];
  let privateMsgsList = [];
  let notificationsList = [];

  let homeAlgo = "newest";
  let homeFilter = "all";
  let forumViewStyle = "view-rows";
  let activeForumName = null;
  let activeChatTarget = null;
  let viewedProfileId = null;

  let pendingHomePhoto = "";
  let pendingHomeSticker = "";
  let pendingForumSticker = "";
  let pendingPqcMediaData = "";
  let pendingPqcMediaType = "";

  let lastWorldChatAt = 0;
  let lastWallNoteAt = 0;

  function shownName(u) {
    if (!u) return "Member";
    return (u.displayName && u.displayName.trim()) ? u.displayName.trim() : u.username;
  }

  function isSiteOwner(u) {
    return !!(u && typeof u.username === "string" && u.username.toLowerCase() === SITE_OWNER_USERNAME);
  }

  function isForumModerator(forumObj, userObj) {
    if (!userObj) return false;
    if (isSiteOwner(userObj)) return true;
    if (!forumObj) return false;
    return forumObj.creatorId === userObj.id || (Array.isArray(forumObj.moderators) && forumObj.moderators.includes(userObj.id));
  }

  function compressImage(file, maxWidth, quality = 0.72) {
    return new Promise((resolve) => {
      const reader = new FileReader();
      reader.onload = (ev) => {
        const img = new Image();
        img.onload = () => {
          const canvas = document.createElement("canvas");
          let w = img.width;
          let h = img.height;
          if (w > maxWidth) {
            h = Math.round((h * maxWidth) / w);
            w = maxWidth;
          }
          canvas.width = w;
          canvas.height = h;
          canvas.getContext("2d").drawImage(img, 0, 0, w, h);
          resolve(canvas.toDataURL("image/jpeg", quality));
        };
        img.src = ev.target.result;
      };
      reader.readAsDataURL(file);
    });
  }

  function playNudgeEffect() {
    try {
      const ctx = new (window.AudioContext || window.webkitAudioContext)();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = "triangle";
      osc.frequency.setValueAtTime(300, ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(120, ctx.currentTime + 0.24);
      gain.gain.setValueAtTime(0.08, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.25);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + 0.25);
    } catch (_) {}
    const pane = document.getElementById("main-workspace");
    pane.style.transform = "translateX(6px)";
    setTimeout(() => { pane.style.transform = "translateX(-6px)"; }, 70);
    setTimeout(() => { pane.style.transform = "translateX(0px)"; }, 140);
  }

  document.getElementById("notif-toggle-btn").addEventListener("click", (e) => {
    e.stopPropagation();
    document.getElementById("active-popover").classList.add("hidden");
    document.getElementById("notif-popover").classList.toggle("hidden");
  });

  document.getElementById("top-active-btn").addEventListener("click", (e) => {
    e.stopPropagation();
    document.getElementById("notif-popover").classList.add("hidden");
    document.getElementById("active-popover").classList.toggle("hidden");
  });

  document.addEventListener("click", (e) => {
    const np = document.getElementById("notif-popover");
    const ap = document.getElementById("active-popover");
    if (!np.contains(e.target) && e.target.id !== "notif-toggle-btn") np.classList.add("hidden");
    if (!ap.contains(e.target) && e.target.id !== "top-active-btn") ap.classList.add("hidden");
  });

  window.toggleStickerTray = (trayId, context) => {
    const tray = document.getElementById(trayId);
    tray.classList.toggle("hidden");
    if (!tray.classList.contains("hidden")) {
      tray.innerHTML = STICKER_PACK.map((s) => `
        <div class="sticker-opt" onclick="pickSticker('${context}', '${s.id}', '${trayId}')">
          <img src="${s.fallback || s.url}" alt="${s.label}" />
          <div>${s.label}</div>
        </div>
      `).join("");
    }
  };

  window.pickSticker = async (context, stickerId, trayId) => {
    const st = STICKER_PACK.find((x) => x.id === stickerId);
    if (!st) return;
    const url = st.fallback || st.url;
    document.getElementById(trayId).classList.add("hidden");

    if (context === "home") {
      pendingHomeSticker = url;
      document.getElementById("home-post-file-lbl").innerText = `Sticker: ${st.label}`;
    } else if (context === "forum") {
      pendingForumSticker = url;
      document.getElementById("forum-sticker-lbl").innerText = `Sticker: ${st.label}`;
    } else if (context === "chat") {
      await sendChatSticker(url, st.label);
    } else if (context === "float") {
      await sendFloatWorldSticker(url, st.label);
    }
  };

  window.authSignUp = async () => {
    const username = document.getElementById("auth-username").value.trim();
    const email = document.getElementById("auth-email").value.trim();
    const password = document.getElementById("auth-password").value;
    if (!username) {
      document.getElementById("auth-err").innerText = "Please enter an account username.";
      return;
    }
    try {
      const cred = await createUserWithEmailAndPassword(auth, email, password);
      const today = new Date().toLocaleDateString("en-GB");
      await setDoc(doc(db, "users", cred.user.uid), {
        username,
        displayName: username,
        memberSince: today,
        pfp: `https://api.dicebear.com/9.x/identicon/svg?seed=${encodeURIComponent(username)}`,
        banner: "https://images.unsplash.com/photo-1506744038136-46273834b3fb?w=1200&q=80",
        profileBg: "",
        theme: "classic-blue",
        statusEmoji: "🐷",
        statusText: "Online",
        nowPlaying: "",
        bio: "",
        mediaGallery: [],
        wallNotes: [],
        glitterNotes: [],
        friends: [],
        incomingRequests: [],
        outgoingRequests: [],
        joinedForums: [],
        leftForumChats: [],
        hiddenDms: [],
        ownedForum: "",
        lastSeen: Date.now(),
        lastOnlineDate: today
      });
    } catch (err) {
      document.getElementById("auth-err").innerText = err.message;
    }
  };

  window.authSignIn = async () => {
    try {
      await signInWithEmailAndPassword(
        auth,
        document.getElementById("auth-email").value.trim(),
        document.getElementById("auth-password").value
      );
    } catch (err) {
      document.getElementById("auth-err").innerText = err.message;
    }
  };

  window.authSignOut = async () => {
    if (me) {
      await updateDoc(doc(db, "users", me.uid), {
        lastSeen: 0,
        lastOnlineDate: new Date().toLocaleDateString("en-GB")
      }).catch(() => {});
    }
    await signOut(auth);
  };

  function isUserOnlineNow(u) {
    return !!(u && u.lastSeen && (Date.now() - u.lastSeen) < 120000);
  }

  function startPresenceLoop() {
    if (!me) return;
    const beat = () => {
      if (!me) return;
      updateDoc(doc(db, "users", me.uid), {
        lastSeen: Date.now(),
        lastOnlineDate: new Date().toLocaleDateString("en-GB")
      }).catch(() => {});
    };
    beat();
    setInterval(beat, 30000);
    window.addEventListener("beforeunload", () => {
      if (me) updateDoc(doc(db, "users", me.uid), { lastSeen: 0 });
    });
  }

  onAuthStateChanged(auth, (user) => {
    if (user) {
      me = user;
      document.getElementById("auth-gate").classList.add("hidden");
      document.getElementById("floating-chat-launcher").classList.remove("hidden");
      startPresenceLoop();
      attachListeners();
      bindDrawingCanvas("glitter-draw-canvas");
      bindDrawingCanvas("chat-glitter-canvas");
    } else {
      me = null;
      document.getElementById("auth-gate").classList.remove("hidden");
      document.getElementById("floating-chat-launcher").classList.add("hidden");
      document.getElementById("floating-world-chat").classList.add("hidden");
    }
  });

  function attachListeners() {
    onSnapshot(collection(db, "users"), (snap) => {
      usersList = [];
      usersById = {};
      let onlineCnt = 0;

      snap.forEach((d) => {
        const u = { id: d.id, ...d.data() };
        usersList.push(u);
        usersById[d.id] = u;
        if (isUserOnlineNow(u)) onlineCnt++;

        if (d.id === me.uid) {
          meProfile = u;
          if (u.theme) applyPresetTheme(u.theme, false);
          document.getElementById("home-greeting").innerText = `Welcome, ${shownName(u)}!`;
          document.getElementById("dock-username").innerText = shownName(u);
          document.getElementById("dock-pfp").src = u.pfp;
          document.getElementById("dock-song").innerText = u.nowPlaying ? `♫ ${u.nowPlaying}` : "";
          document.getElementById("dock-status-live").innerText = `${u.statusEmoji || "🐷"} ${u.statusText || "Online"}`;

          const inc = u.incomingRequests || [];
          const sideBadge = document.getElementById("side-req-badge");
          sideBadge.innerText = inc.length;
          sideBadge.classList.toggle("hidden", inc.length === 0);

          if (u.ownedForum) {
            document.getElementById("forum-create-card").innerHTML = `
              <h3 style="font-size:15px; font-weight:800; color:var(--ok);">Your Group: ${u.ownedForum} (Owner / Moderator)</h3>
              <p style="font-size:12px; color:var(--text-secondary); margin-top:3px;">1 group per profile limit reached.</p>
            `;
          }
          renderMyProfileSettings();
        }
      });

      document.getElementById("top-active-btn").innerText = `${onlineCnt} users online`;
      renderActiveUsersPopover();
      renderSidebarJoinedForums();
      renderFriendsSection();
      renderChatsSection();
      if (viewedProfileId) renderViewedProfile(viewedProfileId);
    });

    onSnapshot(collection(db, "forums"), (snap) => {
      forumsList = [];
      snap.forEach((d) => forumsList.push({ id: d.id, ...d.data() }));
      renderSidebarJoinedForums();
      renderForumsDirectory();
      renderChatsSection();
      if (activeForumName) openSingleForum(activeForumName);
    });

    onSnapshot(collection(db, "posts"), (snap) => {
      postsList = [];
      snap.forEach((d) => postsList.push({ id: d.id, ...d.data() }));
      renderHomeFeed();
      if (activeForumName) renderForumPosts(activeForumName);
    });

    onSnapshot(collection(db, "videos"), (snap) => {
      videosList = [];
      snap.forEach((d) => videosList.push({ id: d.id, ...d.data() }));
      videosList.sort((a, b) => b.timestamp - a.timestamp);
      renderVideosList();
      if (viewedProfileId) renderViewedProfile(viewedProfileId);
    });

    onSnapshot(collection(db, "worldChat"), (snap) => {
      worldChatList = [];
      snap.forEach((d) => worldChatList.push({ id: d.id, ...d.data() }));
      worldChatList.sort((a, b) => a.timestamp - b.timestamp);
      worldChatList = worldChatList.slice(-30);
      renderFloatingWorldChat();
    });

    onSnapshot(collection(db, "groupChats"), (snap) => {
      groupChatsList = [];
      snap.forEach((d) => groupChatsList.push({ id: d.id, ...d.data() }));
      renderChatsSection();
    });

    onSnapshot(collection(db, "privateMessages"), (snap) => {
      const prevCount = privateMsgsList.length;
      privateMsgsList = [];
      snap.forEach((d) => privateMsgsList.push({ id: d.id, ...d.data() }));
      privateMsgsList.sort((a, b) => a.timestamp - b.timestamp);
      if (privateMsgsList.length > prevCount && privateMsgsList.length > 0) {
        const latest = privateMsgsList[privateMsgsList.length - 1];
        if (latest.isNudge && latest.senderId !== me.uid) {
          playNudgeEffect();
        }
      }
      renderActiveChatLog();
      renderSidebarRecentMessages();
    });

    onSnapshot(collection(db, "notifications"), (snap) => {
      notificationsList = [];
      snap.forEach((d) => {
        const n = { id: d.id, ...d.data() };
        if (n.toUserId === me.uid) notificationsList.push(n);
      });
      notificationsList.sort((a, b) => b.timestamp - a.timestamp);
      renderNotificationsPopover();
    });
  }

  async function pushNotification(toUserId, text) {
    if (!toUserId || !me || toUserId === me.uid) return;
    await addDoc(collection(db, "notifications"), {
      toUserId,
      fromName: shownName(meProfile),
      text,
      read: false,
      timestamp: Date.now(),
      timeStr: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
    }).catch(() => {});
  }

  window.markNotificationsRead = async () => {
    for (const n of notificationsList) {
      if (!n.read) {
        await updateDoc(doc(db, "notifications", n.id), { read: true }).catch(() => {});
      }
    }
  };

  function renderNotificationsPopover() {
    const unread = notificationsList.filter((n) => !n.read).length;
    const badge = document.getElementById("notif-badge");
    badge.innerText = unread;
    badge.classList.toggle("hidden", unread === 0);

    const listEl = document.getElementById("notif-list");
    listEl.innerHTML = notificationsList.length
      ? notificationsList.slice(0, 25).map((n) => `
          <div class="popover-item" style="${n.read ? 'opacity:0.72;' : 'font-weight:700; border-left:3px solid var(--accent);'}">
            <div>${n.text}</div>
            <div style="font-size:10.5px; color:var(--text-secondary); margin-top:2px;">${n.timeStr}</div>
          </div>
        `).join("")
      : `<div style="font-size:12px; color:var(--text-secondary);">No notifications yet.</div>`;
  }

  function renderActiveUsersPopover() {
    const online = usersList.filter((u) => isUserOnlineNow(u));
    const offline = usersList.filter((u) => !isUserOnlineNow(u));

    document.getElementById("pop-online-list").innerHTML = online.length
      ? online.map((u) => `
          <div class="popover-item" style="display:flex; justify-content:space-between; align-items:center;">
            <span class="user-link" onclick="viewUserProfile('${u.id}'); document.getElementById('active-popover').classList.add('hidden');">${shownName(u)}</span>
            <span style="font-size:11px;">${u.statusEmoji || "🐷"} ${u.statusText || "Online"}</span>
          </div>
        `).join("")
      : `<div style="font-size:11.5px; color:var(--text-secondary);">No users online.</div>`;

    document.getElementById("pop-offline-list").innerHTML = offline.length
      ? offline.map((u) => `
          <div class="popover-item" style="display:flex; justify-content:space-between; align-items:center;">
            <span class="user-link" onclick="viewUserProfile('${u.id}'); document.getElementById('active-popover').classList.add('hidden');">${shownName(u)}</span>
            <span style="font-size:10.5px; color:var(--text-secondary);">Last: ${u.lastOnlineDate || "unknown"}</span>
          </div>
        `).join("")
      : `<div style="font-size:11.5px; color:var(--text-secondary);">None offline.</div>`;
  }

  function renderSidebarRecentMessages() {
    if (!me || !meProfile) return;
    const myGroupIds = groupChatsList.filter((g) => (g.members || []).includes(me.uid)).map((g) => g.id);
    const joinedForums = (meProfile.joinedForums || []).filter((fn) => !(meProfile.leftForumChats || []).includes(fn));

    const relevant = privateMsgsList.filter((m) => {
      if (m.chatType === "dm") return m.senderId === me.uid || m.recipientId === me.uid;
      if (m.chatType === "group") return myGroupIds.includes(m.groupId);
      if (m.chatType === "forum") return joinedForums.includes(m.forumName);
      return false;
    }).slice(-4).reverse();

    const box = document.getElementById("sidebar-recent-messages");
    box.innerHTML = relevant.length
      ? relevant.map((m) => `
          <div class="recent-msg-item" onclick="openSection('chats', document.querySelectorAll('.menu-btn')[3])">
            <strong>${m.senderName}:</strong> ${m.glitterCard ? "[Glitter Card]" : (m.stickerUrl ? "[Sticker]" : m.text)}
            <div style="font-size:10px; color:var(--text-secondary);">${m.timeStr}</div>
          </div>
        `).join("")
      : `<div style="font-size:11.5px; color:var(--text-secondary);">No recent chat messages yet.</div>`;
  }

  window.sendDockStatus = async () => {
    const emoji = document.getElementById("dock-emoji").value;
    const txt = document.getElementById("dock-status-txt").value.trim();
    const err = document.getElementById("dock-status-err");
    if (!emoji) { err.innerText = "Emoji required."; return; }
    if (!txt) { err.innerText = "Enter status text."; return; }
    err.innerText = "";
    await updateDoc(doc(db, "users", me.uid), { statusEmoji: emoji, statusText: txt });
    document.getElementById("dock-status-txt").value = "";
  };

  window.toggleFloatingChat = () => {
    document.getElementById("floating-world-chat").classList.toggle("hidden");
  };

  window.appendFloatEmoji = (sel) => {
    if (!sel.value) return;
    document.getElementById("float-chat-in").value += sel.value;
    sel.value = "";
  };

  window.sendFloatWorldChat = async () => {
    const inp = document.getElementById("float-chat-in");
    const msg = inp.value.trim();
    const err = document.getElementById("float-chat-err");
    if (!msg) return;
    if (msg.length > 150) { err.innerText = "Max 150 characters."; return; }
    const now = Date.now();
    if (now - lastWorldChatAt < 3000) { err.innerText = "3s cooldown active."; return; }
    err.innerText = "";
    lastWorldChatAt = now;
    await addDoc(collection(db, "worldChat"), {
      senderName: shownName(meProfile),
      text: msg,
      stickerUrl: "",
      timestamp: now,
      timeStr: new Date(now).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
    });
    inp.value = "";
  };

  async function sendFloatWorldSticker(url, label) {
    const now = Date.now();
    if (now - lastWorldChatAt < 3000) return;
    lastWorldChatAt = now;
    await addDoc(collection(db, "worldChat"), {
      senderName: shownName(meProfile),
      text: label,
      stickerUrl: url,
      timestamp: now,
      timeStr: new Date(now).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
    });
  }

  function renderFloatingWorldChat() {
    const box = document.getElementById("float-chat-msgs");
    box.innerHTML = worldChatList.length
      ? worldChatList.map((m) => `
          <div class="chat-line">
            <strong>${m.senderName}:</strong> ${m.stickerUrl ? `<img class="sticker-inline" src="${m.stickerUrl}" alt="${m.text}" />` : m.text}
            <span style="font-size:10px; color:var(--text-secondary);">(${m.timeStr})</span>
          </div>
        `).join("")
      : `<div style="font-size:12px; color:var(--text-secondary);">No messages yet.</div>`;
    box.scrollTop = box.scrollHeight;
  }

  window.onHomePhotoSelected = async (inp) => {
    if (!inp.files || !inp.files[0]) return;
    document.getElementById("home-post-file-lbl").innerText = "Compressing...";
    pendingHomePhoto = await compressImage(inp.files[0], 720, 0.72);
    document.getElementById("home-post-file-lbl").innerText = inp.files[0].name;
  };

  window.publishHomePost = async () => {
    const title = document.getElementById("home-post-title").value.trim();
    const subtitle = document.getElementById("home-post-sub").value.trim();
    const body = document.getElementById("home-post-body").value.trim();
    if (!title) return;

    const now = new Date();
    await addDoc(collection(db, "posts"), {
      scope: "World",
      forumName: "World",
      authorId: me.uid,
      title,
      subtitle,
      body,
      image: pendingHomePhoto || "",
      stickerUrl: pendingHomeSticker || "",
      isRepost: false,
      repostedBy: "",
      likedBy: [],
      upvoters: [],
      downvoters: [],
      reactions: { "👍": [], "😂": [], "🔥": [], "❤️": [] },
      comments: [],
      timestamp: Date.now(),
      timeStr: now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }),
      dateStr: now.toLocaleDateString("en-GB")
    });

    document.getElementById("home-post-title").value = "";
    document.getElementById("home-post-sub").value = "";
    document.getElementById("home-post-body").value = "";
    document.getElementById("home-post-file").value = "";
    document.getElementById("home-post-file-lbl").innerText = "";
    pendingHomePhoto = "";
    pendingHomeSticker = "";
  };

  window.repostWorldPost = async (postId) => {
    const orig = postsList.find((p) => p.id === postId);
    if (!orig) return;
    const now = new Date();
    await addDoc(collection(db, "posts"), {
      scope: "World",
      forumName: "World",
      authorId: orig.authorId,
      title: orig.title,
      subtitle: orig.subtitle || "",
      body: orig.body || "",
      image: orig.image || "",
      stickerUrl: orig.stickerUrl || "",
      isRepost: true,
      repostedBy: shownName(meProfile),
      likedBy: [],
      upvoters: [],
      downvoters: [],
      reactions: { "👍": [], "😂": [], "🔥": [], "❤️": [] },
      comments: [],
      timestamp: Date.now(),
      timeStr: now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }),
      dateStr: now.toLocaleDateString("en-GB")
    });
    await pushNotification(orig.authorId, `${shownName(meProfile)} reposted "${orig.title}".`);
  };

  window.togglePostLike = async (postId) => {
    const p = postsList.find((x) => x.id === postId);
    if (!p) return;
    const liked = p.likedBy || [];
    const adding = !liked.includes(me.uid);
    await updateDoc(doc(db, "posts", postId), {
      likedBy: adding ? arrayUnion(me.uid) : arrayRemove(me.uid)
    });
    if (adding) await pushNotification(p.authorId, `${shownName(meProfile)} liked "${p.title}".`);
  };

  window.castVote = async (postId, dir) => {
    const p = postsList.find((x) => x.id === postId);
    if (!p) return;
    let ups = [...(p.upvoters || [])].filter((id) => id !== me.uid);
    let downs = [...(p.downvoters || [])].filter((id) => id !== me.uid);
    if (dir === "up" && !(p.upvoters || []).includes(me.uid)) ups.push(me.uid);
    if (dir === "down" && !(p.downvoters || []).includes(me.uid)) downs.push(me.uid);
    await updateDoc(doc(db, "posts", postId), { upvoters: ups, downvoters: downs });
  };

  window.toggleEmojiRxn = async (postId, emoji) => {
    const p = postsList.find((x) => x.id === postId);
    if (!p) return;
    const rxn = p.reactions || { "👍": [], "😂": [], "🔥": [], "❤️": [] };
    const arr = rxn[emoji] || [];
    const adding = !arr.includes(me.uid);
    const next = adding ? [...arr, me.uid] : arr.filter((id) => id !== me.uid);
    await updateDoc(doc(db, "posts", postId), { [`reactions.${emoji}`]: next });
    if (adding) await pushNotification(p.authorId, `${shownName(meProfile)} reacted ${emoji} to "${p.title}".`);
  };

  window.addThreadReply = async (postId) => {
    const subj = document.getElementById(`rsubj-${postId}`).value.trim();
    const body = document.getElementById(`rbody-${postId}`).value.trim();
    if (!body) return;
    const p = postsList.find((x) => x.id === postId);
    const comments = [...(p?.comments || [])];
    comments.push({
      id: "c_" + Date.now() + "_" + Math.random().toString(36).slice(2, 6),
      author: shownName(meProfile),
      subject: subj || "Re: thread",
      body,
      time: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }),
      subReplies: []
    });
    await updateDoc(doc(db, "posts", postId), { comments });
    await pushNotification(p.authorId, `${shownName(meProfile)} replied to "${p.title}".`);
    document.getElementById(`rsubj-${postId}`).value = "";
    document.getElementById(`rbody-${postId}`).value = "";
  };

  window.addNestedReply = async (postId, commentId) => {
    const inp = document.getElementById(`subin-${postId}-${commentId}`);
    const text = inp.value.trim();
    if (!text) return;
    const p = postsList.find((x) => x.id === postId);
    const comments = (p?.comments || []).map((c) => {
      if (c.id === commentId) {
        return {
          ...c,
          subReplies: [...(c.subReplies || []), {
            author: shownName(meProfile),
            text,
            time: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
          }]
        };
      }
      return c;
    });
    await updateDoc(doc(db, "posts", postId), { comments });
    inp.value = "";
  };

  window.deletePostItem = async (postId) => {
    await deleteDoc(doc(db, "posts", postId)).catch(() => {});
  };

  window.setHomeFilter = (f, btn) => {
    homeFilter = f;
    btn.parentElement.querySelectorAll(".tab-pill").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    renderHomeFeed();
  };

  window.setHomeAlgo = (algo, btn) => {
    homeAlgo = algo;
    btn.parentElement.querySelectorAll(".tab-pill").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    renderHomeFeed();
  };

  function renderPostElement(p, forumObj = null) {
    const author = usersById[p.authorId] || {
      id: p.authorId,
      username: "Member",
      memberSince: "--/--/----",
      pfp: "https://api.dicebear.com/9.x/identicon/svg?seed=member"
    };
    const likedBy = p.likedBy || [];
    const isLiked = likedBy.includes(me.uid);
    const ups = p.upvoters || [];
    const downs = p.downvoters || [];
    const score = ups.length - downs.length;
    const comments = p.comments || [];
    const rxn = p.reactions || {};
    const emojis = ["👍", "😂", "🔥", "❤️"];

    const canModerateForum = p.scope === "Forum" && isForumModerator(forumObj, meProfile);
    const canDelete = p.authorId === me.uid || isSiteOwner(meProfile) || canModerateForum;

    return `
      <div class="post-item">
        <div class="post-side">
          <img class="post-pic av-link" src="${author.pfp}" alt="pfp" onclick="viewUserProfile('${author.id}')" />
          <button class="read-btn" onclick="document.getElementById('tp-${p.id}').classList.toggle('open')">
            Read more (${comments.length})
          </button>
        </div>
        <div class="post-body-col">
          <div>
            ${p.repostedBy ? `<div class="meta-tag" style="margin-bottom:4px;">Reposted by ${p.repostedBy}</div>` : ""}
            <div class="post-head">
              <div>
                <span class="user-link" onclick="viewUserProfile('${author.id}')">${shownName(author)}</span>
                ${isSiteOwner(author) ? `<span class="owner-badge">Owner</span>` : ""}
                <div style="font-size:11px; color:var(--text-secondary); font-style:italic;">Member since: ${author.memberSince}</div>
              </div>
              <div class="post-dt">
                <div>${p.timeStr}</div>
                <div>${p.dateStr}</div>
              </div>
            </div>
            <div class="post-title">${p.title}</div>
            ${p.subtitle ? `<div class="post-sub">${p.subtitle}</div>` : ""}
            ${p.stickerUrl ? `<img class="sticker-inline" src="${p.stickerUrl}" alt="sticker" />` : ""}
          </div>

          <div>
            <div class="post-act-bar">
              <button class="act-chip ${isLiked ? "active" : ""}" onclick="togglePostLike('${p.id}')">
                ${isLiked ? "Liked" : "Like"} (${likedBy.length})
              </button>
              <button class="act-chip ${ups.includes(me.uid) ? "active" : ""}" onclick="castVote('${p.id}', 'up')">▲</button>
              <span class="meta-tag">${score}</span>
              <button class="act-chip ${downs.includes(me.uid) ? "active" : ""}" onclick="castVote('${p.id}', 'down')">▼</button>
              ${emojis.map((em) => {
                const cnt = (rxn[em] || []).length;
                const on = (rxn[em] || []).includes(me.uid);
                return `<button class="rxn-chip ${on ? "active" : ""}" onclick="toggleEmojiRxn('${p.id}', '${em}')">${em} ${cnt}</button>`;
              }).join("")}
              ${p.scope === "World" ? `<button class="act-chip" onclick="repostWorldPost('${p.id}')">Repost</button>` : ""}
              <span class="meta-tag">${p.forumName || "World"}</span>
              ${canDelete ? `<button class="btn-danger" style="padding:4px 8px; font-size:11px;" onclick="deletePostItem('${p.id}')">Remove</button>` : ""}
            </div>

            <div class="thread-panel" id="tp-${p.id}">
              <div class="thread-text">${p.body || "No additional text."}</div>
              ${p.image ? `<img class="thread-img" src="${p.image}" alt="attachment" />` : ""}

              <div style="font-size:12px; font-weight:800; margin-bottom:6px;">Replies</div>
              ${comments.map((c) => `
                <div class="comment-box">
                  <div style="display:flex; justify-content:space-between; font-size:11px; color:var(--text-secondary);">
                    <strong>${c.author}</strong>
                    <span>${c.time}</span>
                  </div>
                  <div style="font-size:12.5px; font-weight:800; margin:2px 0;">${c.subject}</div>
                  <div style="font-size:12px;">${c.body}</div>
                  <div class="sub-replies">
                    ${(c.subReplies || []).map((sr) => `<div class="sub-reply-box"><strong>${sr.author}:</strong> ${sr.text} <span style="color:var(--text-secondary);">(${sr.time})</span></div>`).join("")}
                    <div style="display:flex; gap:5px; margin-top:2px;">
                      <input type="text" id="subin-${p.id}-${c.id}" class="in-ctrl" style="padding:5px 8px; font-size:11.5px;" placeholder="Sub-reply..." />
                      <button class="tab-pill" onclick="addNestedReply('${p.id}', '${c.id}')">Reply</button>
                    </div>
                  </div>
                </div>
              `).join("")}

              <div class="comment-box" style="margin-top:8px;">
                <input type="text" id="rsubj-${p.id}" class="in-ctrl" maxlength="90" style="margin-bottom:6px; padding:7px 10px; font-size:12px;" placeholder="Reply subtitle..." />
                <div style="display:flex; gap:7px;">
                  <input type="text" id="rbody-${p.id}" class="in-ctrl" maxlength="600" style="padding:7px 10px; font-size:12px;" placeholder="Write a reply..." />
                  <button class="btn-primary" onclick="addThreadReply('${p.id}')">Reply</button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    `;
  }

  window.renderHomeFeed = () => {
    let list = postsList.filter((p) => {
      if (p.scope !== "World") return false;
      if (homeFilter === "photos") return !!p.image;
      if (homeFilter === "stickers") return !!p.stickerUrl;
      if (homeFilter === "reposts") return !!p.isRepost;
      return true;
    });

    if (homeAlgo === "newest") list.sort((a, b) => b.timestamp - a.timestamp);
    if (homeAlgo === "liked") list.sort((a, b) => (b.likedBy?.length || 0) - (a.likedBy?.length || 0));
    if (homeAlgo === "score") {
      list.sort((a, b) => ((b.upvoters?.length || 0) - (b.downvoters?.length || 0)) - ((a.upvoters?.length || 0) - (a.downvoters?.length || 0)));
    }
    if (homeAlgo === "random") list.sort(() => Math.random() - 0.5);

    document.getElementById("home-posts-list").innerHTML = list.length
      ? list.map((p) => renderPostElement(p, null)).join("")
      : `<div class="card-surface" style="text-align:center; color:var(--text-secondary);">No posts in World yet.</div>`;
  };

  window.createForumRoom = async () => {
    if (meProfile?.ownedForum) return;
    const name = document.getElementById("new-forum-title").value.trim().replace(/^f\//i, "");
    const shout = document.getElementById("new-forum-shout").value.trim();
    const desc = document.getElementById("new-forum-desc").value.trim();
    if (!name) return;

    await addDoc(collection(db, "forums"), {
      name,
      description: desc || "Community group & forum",
      shout: shout || "Welcome to the group!",
      creatorId: me.uid,
      creatorName: shownName(meProfile),
      moderators: [me.uid],
      allies: [],
      enemies: []
    });
    await updateDoc(doc(db, "users", me.uid), {
      ownedForum: name,
      joinedForums: arrayUnion(name),
      leftForumChats: arrayRemove(name)
    });
    document.getElementById("new-forum-title").value = "";
    document.getElementById("new-forum-shout").value = "";
    document.getElementById("new-forum-desc").value = "";
  };

  window.toggleJoinForum = async (name) => {
    const joined = meProfile?.joinedForums || [];
    const joining = !joined.includes(name);
    await updateDoc(doc(db, "users", me.uid), {
      joinedForums: joining ? arrayUnion(name) : arrayRemove(name),
      ...(joining ? { leftForumChats: arrayRemove(name) } : {})
    });
  };

  window.setForumViewStyle = (styleClass, btn) => {
    forumViewStyle = styleClass;
    ["vstyle-rows", "vstyle-boxed", "vstyle-compact"].forEach((id) => document.getElementById(id).classList.remove("active"));
    btn.classList.add("active");
    document.getElementById("forums-directory-list").className = `forums-dir ${forumViewStyle}`;
    document.getElementById("forum-threads-list").className = `posts-list ${forumViewStyle}`;
  };

  function renderSidebarJoinedForums() {
    const joined = meProfile?.joinedForums || [];
    const el = document.getElementById("sidebar-joined-list");
    if (!joined.length) {
      el.innerHTML = `<div style="font-size:12px; color:var(--text-secondary); padding:3px 2px;">No joined groups yet.</div>`;
      return;
    }
    el.innerHTML = joined.map((name) => `
      <button class="joined-sub-btn ${activeForumName === name ? "active" : ""}" onclick="jumpToForum('${name}')">
        <span>${name}</span>
        <span style="font-size:10px; opacity:0.8;">Group</span>
      </button>
    `).join("");
  }

  window.jumpToForum = (name) => {
    openSection("forums", document.querySelectorAll(".menu-btn")[1]);
    openSingleForum(name);
  };

  function renderForumsDirectory() {
    const joined = meProfile?.joinedForums || [];
    const grid = document.getElementById("forums-directory-list");
    grid.className = `forums-dir ${forumViewStyle}`;
    if (!forumsList.length) {
      grid.innerHTML = `<div class="card-surface" style="color:var(--text-secondary);">No groups created yet.</div>`;
      return;
    }
    grid.innerHTML = forumsList.map((f) => {
      const isJ = joined.includes(f.name);
      const memberCount = usersList.filter((u) => (u.joinedForums || []).includes(f.name)).length;
      const onlineInForum = usersList.filter((u) => isUserOnlineNow(u) && (u.joinedForums || []).includes(f.name)).length;
      const allies = f.allies || [];
      const enemies = f.enemies || [];
      return `
        <div class="card-surface" style="margin-bottom:0;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
            <div>
              <strong style="font-size:16px; color:var(--accent);">${f.name}</strong>
              <span class="meta-tag" style="margin-left:6px;">${memberCount} members</span>
              <span class="meta-tag" style="color:var(--ok); margin-left:4px;">${onlineInForum} online</span>
            </div>
            <div class="btn-cluster">
              ${allies.length ? `<span class="ally-badge">${allies.length} Allies</span>` : ""}
              ${enemies.length ? `<span class="enemy-badge">${enemies.length} Enemies</span>` : ""}
            </div>
          </div>
          ${f.shout ? `<div style="background:var(--accent-soft); color:var(--accent); font-size:12px; font-weight:700; padding:6px 9px; border-radius:5px; margin:7px 0;">Shout: "${f.shout}"</div>` : ""}
          <p style="font-size:12.5px; color:var(--text-secondary); margin:5px 0;">${f.description}</p>
          <div style="font-size:11.5px; color:var(--text-secondary); margin-bottom:9px;">Owner: <span class="user-link" onclick="viewUserProfile('${f.creatorId}')">${f.creatorName}</span></div>
          <div class="btn-cluster">
            <button class="${isJ ? "tab-pill" : "btn-success"}" onclick="toggleJoinForum('${f.name}')">${isJ ? "Leave Group" : "Join Group"}</button>
            ${isJ ? `<button class="btn-primary" onclick="openSingleForum('${f.name}')">Open Group Wall</button>` : ""}
          </div>
        </div>
      `;
    }).join("");
  }

  window.setGroupRelation = async (forumId, relType) => {
    const sel = document.getElementById("diplomacy-target-sel");
    const targetName = sel ? sel.value : "";
    if (!targetName) return;
    const field = relType === "ally" ? "allies" : "enemies";
    const oppField = relType === "ally" ? "enemies" : "allies";
    await updateDoc(doc(db, "forums", forumId), {
      [field]: arrayUnion(targetName),
      [oppField]: arrayRemove(targetName)
    });
  };

  window.removeGroupRelation = async (forumId, field, targetName) => {
    await updateDoc(db, "forums", forumId), {
      [field]: arrayRemove(targetName)
    });
  };

  window.updateGroupShout = async (forumId) => {
    const val = document.getElementById("group-shout-in").value.trim();
    if (!val) return;
    await updateDoc(doc(db, "forums", forumId), { shout: val });
  };

  window.openSingleForum = (name) => {
    activeForumName = name;
    renderSidebarJoinedForums();
    const board = document.getElementById("forum-board-view");
    const dir = document.getElementById("forums-directory-list");
    const titleEl = document.getElementById("forums-title");
    const backBtn = document.getElementById("forum-dir-back");

    if (!name) {
      board.classList.add("hidden");
      dir.classList.remove("hidden");
      backBtn.classList.add("hidden");
      titleEl.innerText = "Groups & Forums";
      return;
    }

    const fObj = forumsList.find((x) => x.name === name);
    const groupMembers = usersList.filter((u) => (u.joinedForums || []).includes(name));
    const activeMembers = groupMembers.filter((u) => isUserOnlineNow(u));
    const isMod = isForumModerator(fObj, meProfile);
    titleEl.innerText = name;
    dir.classList.add("hidden");
    board.classList.remove("hidden");
    backBtn.classList.remove("hidden");

    document.getElementById("forum-active-meta").innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:8px;">
        <div>
          <strong>Group Owner:</strong> ${fObj?.creatorName || "Creator"}
          <span class="mod-badge">Mod</span>
          <span class="meta-tag" style="margin-left:6px;">${groupMembers.length} Members</span>
        </div>
        <div style="font-size:12px; color:var(--ok); font-weight:700;">
          Online (${activeMembers.length}): ${activeMembers.map((m) => shownName(m)).join(", ") || "None"}
        </div>
      </div>
      <div style="background:var(--accent-soft); color:var(--accent); padding:8px 11px; border-radius:6px; font-size:12.5px; font-weight:700;">
        Group Shout: "${fObj?.shout || "Welcome!"}"
      </div>
      ${isMod ? `
        <div class="row-flex" style="margin-top:8px; margin-bottom:0;">
          <input type="text" id="group-shout-in" class="in-ctrl" maxlength="100" placeholder="Update group shout..." />
          <button class="btn-primary" onclick="updateGroupShout('${fObj.id}')">Shout</button>
        </div>
      ` : ""}
    `;

    const allies = fObj?.allies || [];
    const enemies = fObj?.enemies || [];
    const otherGroups = forumsList.filter((x) => x.name !== name);

    document.getElementById("forum-diplomacy-panel").innerHTML = `
      <div style="font-size:14px; font-weight:800; margin-bottom:8px;">Group Relations (Allies &amp; Enemies)</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-bottom:8px;">
        <div>
          <div style="font-size:11.5px; font-weight:800; color:var(--ok); margin-bottom:4px;">Allies (${allies.length})</div>
          <div class="btn-cluster">
            ${allies.length
              ? allies.map((a) => `<span class="ally-badge">${a} ${isMod ? `<span style="cursor:pointer;" onclick="removeGroupRelation('${fObj.id}','allies','${a}')">×</span>` : ""}</span>`).join("")
              : `<span style="font-size:11.5px; color:var(--text-secondary);">No allies yet.</span>`
            }
          </div>
        </div>
        <div>
          <div style="font-size:11.5px; font-weight:800; color:var(--danger); margin-bottom:4px;">Enemies (${enemies.length})</div>
          <div class="btn-cluster">
            ${enemies.length
              ? enemies.map((e) => `<span class="enemy-badge">${e} ${isMod ? `<span style="cursor:pointer;" onclick="removeGroupRelation('${fObj.id}','enemies','${e}')">×</span>` : ""}</span>`).join("")
              : `<span style="font-size:11.5px; color:var(--text-secondary);">No enemies declared.</span>`
            }
          </div>
        </div>
      </div>
      ${isMod && otherGroups.length ? `
        <div class="row-flex" style="margin-bottom:0;">
          <select id="diplomacy-target-sel" class="sel-ctrl" style="max-width:230px;">
            ${otherGroups.map((g) => `<option value="${g.name}">${g.name}</option>`).join("")}
          </select>
          <button class="btn-success" onclick="setGroupRelation('${fObj.id}', 'ally')">Declare Ally</button>
          <button class="btn-danger" onclick="setGroupRelation('${fObj.id}', 'enemy')">Declare Enemy</button>
        </div>
      ` : ""}
    `;

    document.getElementById("f-thread-post-btn").onclick = async () => {
      const t = document.getElementById("f-thread-title").value.trim();
      const s = document.getElementById("f-thread-sub").value.trim();
      const b = document.getElementById("f-thread-body").value.trim();
      if (!t) return;
      const now = new Date();
      await addDoc(collection(db, "posts"), {
        scope: "Forum",
        forumName: name,
        authorId: me.uid,
        title: t,
        subtitle: s,
        body: b,
        image: "",
        stickerUrl: pendingForumSticker || "",
        isRepost: false,
        repostedBy: "",
        likedBy: [],
        upvoters: [],
        downvoters: [],
        reactions: { "👍": [], "😂": [], "🔥": [], "❤️": [] },
        comments: [],
        timestamp: Date.now(),
        timeStr: now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }),
        dateStr: now.toLocaleDateString("en-GB")
      });
      document.getElementById("f-thread-title").value = "";
      document.getElementById("f-thread-sub").value = "";
      document.getElementById("f-thread-body").value = "";
      document.getElementById("forum-sticker-lbl").innerText = "";
      pendingForumSticker = "";
    };

    renderForumPosts(name);
  };

  function renderForumPosts(name) {
    const fObj = forumsList.find((x) => x.name === name);
    const list = postsList.filter((p) => p.scope === "Forum" && p.forumName === name).sort((a, b) => b.timestamp - a.timestamp);
    const container = document.getElementById("forum-threads-list");
    container.className = `posts-list ${forumViewStyle}`;
    container.innerHTML = list.length
      ? list.map((p) => renderPostElement(p, fObj)).join("")
      : `<div class="card-surface" style="color:var(--text-secondary);">No wall posts in ${name} yet.</div>`;
  }

  window.onPqcMediaSelected = async (inp) => {
    const err = document.getElementById("pqcmedia-err");
    const lbl = document.getElementById("pqcmedia-file-lbl");
    err.innerText = "";
    if (!inp.files || !inp.files[0]) return;
    const file = inp.files[0];

    if (file.type.startsWith("image/")) {
      lbl.innerText = "Preparing image...";
      pendingPqcMediaData = await compressImage(file, 780, 0.74);
      pendingPqcMediaType = "image";
      lbl.innerText = file.name;
    } else if (file.type.startsWith("video/")) {
      if (file.size > 900 * 1024) {
        err.innerText = "Video file must be under 900 KB for direct browser upload.";
        inp.value = "";
        return;
      }
      lbl.innerText = "Reading video...";
      const reader = new FileReader();
      reader.onload = (ev) => {
        pendingPqcMediaData = ev.target.result;
        pendingPqcMediaType = "video";
        lbl.innerText = file.name;
      };
      reader.readAsDataURL(file);
    } else {
      err.innerText = "Please select a video or image file from your device.";
    }
  };

  window.publishPqcMedia = async () => {
    const title = document.getElementById("vid-title").value.trim();
    const desc = document.getElementById("vid-desc").value.trim();
    const err = document.getElementById("pqcmedia-err");
    if (!title || !pendingPqcMediaData) {
      err.innerText = "Please provide a title and select your own media file.";
      return;
    }
    err.innerText = "";
    await addDoc(collection(db, "videos"), {
      creatorId: me.uid,
      creatorName: shownName(meProfile),
      channelName: `${shownName(meProfile)}'s Channel`,
      title,
      mediaData: pendingPqcMediaData,
      mediaType: pendingPqcMediaType,
      desc,
      likes: [],
      subscribers: [],
      comments: [],
      timestamp: Date.now()
    });
    document.getElementById("vid-title").value = "";
    document.getElementById("vid-desc").value = "";
    document.getElementById("pqcmedia-file-in").value = "";
    document.getElementById("pqcmedia-file-lbl").innerText = "";
    pendingPqcMediaData = "";
    pendingPqcMediaType = "";
  };

  window.toggleVideoLike = async (vidId) => {
    const v = videosList.find((x) => x.id === vidId);
    if (!v) return;
    const arr = v.likes || [];
    const liking = !arr.includes(me.uid);
    await updateDoc(doc(db, "videos", vidId), { likes: liking ? arrayUnion(me.uid) : arrayRemove(me.uid) });
    if (liking) await pushNotification(v.creatorId, `${shownName(meProfile)} liked "${v.title}" on PQCmedia.`);
  };

  window.toggleChannelSubscribe = async (vidId) => {
    const v = videosList.find((x) => x.id === vidId);
    if (!v) return;
    const arr = v.subscribers || [];
    const subbing = !arr.includes(me.uid);
    await updateDoc(doc(db, "videos", vidId), { subscribers: subbing ? arrayUnion(me.uid) : arrayRemove(me.uid) });
    if (subbing) await pushNotification(v.creatorId, `${shownName(meProfile)} subscribed to your PQCmedia channel.`);
  };

  window.addMediaComment = async (vidId) => {
    const inp = document.getElementById(`mcomm-${vidId}`);
    const text = inp.value.trim();
    if (!text) return;
    const v = videosList.find((x) => x.id === vidId);
    await updateDoc(doc(db, "videos", vidId), {
      comments: arrayUnion({
        author: shownName(meProfile),
        text,
        time: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
      })
    });
    await pushNotification(v.creatorId, `${shownName(meProfile)} commented on "${v.title}".`);
    inp.value = "";
  };

  function renderVideosList() {
    const grid = document.getElementById("videos-feed-grid");
    grid.innerHTML = videosList.length
      ? videosList.map((v) => {
          const likes = v.likes || [];
          const subs = v.subscribers || [];
          const comms = v.comments || [];
          return `
            <div class="card-surface" style="margin-bottom:0;">
              ${v.mediaType === "video"
                ? `<video class="pqcmedia-player" controls src="${v.mediaData}"></video>`
                : `<img class="pqcmedia-player" style="object-fit:cover;" src="${v.mediaData}" alt="${v.title}" />`
              }
              <div style="font-weight:800; font-size:15.5px;">${v.title}</div>
              <div style="font-size:12px; color:var(--accent); font-weight:700; margin:3px 0;">
                Channel: <span class="user-link" onclick="viewUserProfile('${v.creatorId}')">${shownName(usersById[v.creatorId]) || v.creatorName}</span>
              </div>
              <p style="font-size:12px; color:var(--text-secondary); margin-bottom:9px;">${v.desc || ""}</p>
              <div class="btn-cluster" style="margin-bottom:9px;">
                <button class="act-chip ${likes.includes(me.uid) ? "active" : ""}" onclick="toggleVideoLike('${v.id}')">Like (${likes.length})</button>
                <button class="tab-pill ${subs.includes(me.uid) ? "active" : ""}" onclick="toggleChannelSubscribe('${v.id}')">${subs.includes(me.uid) ? "Subscribed" : "Subscribe"} (${subs.length})</button>
              </div>
              <div style="border-top:1px solid var(--border-soft); padding-top:8px;">
                <div style="font-size:11.5px; font-weight:800; margin-bottom:5px;">Comments (${comms.length})</div>
                <div style="max-height:110px; overflow-y:auto; margin-bottom:6px;">
                  ${comms.map((c) => `<div style="font-size:11.5px; background:var(--surface-alt); padding:4px 7px; border-radius:4px; margin-bottom:4px;"><strong>${c.author}:</strong> ${c.text}</div>`).join("")}
                </div>
                <div class="row-flex" style="margin-bottom:0;">
                  <input type="text" id="mcomm-${v.id}" class="in-ctrl" style="padding:6px 9px; font-size:12px;" placeholder="Add comment..." />
                  <button class="btn-primary" style="padding:6px 11px; font-size:12px;" onclick="addMediaComment('${v.id}')">Post</button>
                </div>
              </div>
            </div>
          `;
        }).join("")
      : `<div class="card-surface" style="grid-column:1/-1; color:var(--text-secondary);">No PQCmedia uploads yet.</div>`;
  }

  window.toggleGroupCreator = () => {
    const card = document.getElementById("group-creator-card");
    card.classList.toggle("hidden");
    const friendIds = meProfile?.friends || [];
    document.getElementById("grp-friend-checkboxes").innerHTML = friendIds.length
      ? friendIds.map((fid) => {
          const u = usersById[fid];
          if (!u) return "";
          return `<label style="font-size:12px; font-weight:700; background:var(--surface-sunken); padding:5px 9px; border-radius:5px;"><input type="checkbox" class="grp-member-chk" value="${fid}" /> ${shownName(u)}</label>`;
        }).join("")
      : `<div style="font-size:12px; color:var(--text-secondary);">Add friends first to invite them to a group.</div>`;
  };

  window.createPrivateGroup = async () => {
    const name = document.getElementById("grp-name-in").value.trim();
    if (!name) return;
    const chosen = [...document.querySelectorAll(".grp-member-chk:checked")].map((el) => el.value);
    const members = Array.from(new Set([me.uid, ...chosen]));
    const docRef = await addDoc(collection(db, "groupChats"), {
      name,
      creatorId: me.uid,
      members,
      createdAt: Date.now()
    });
    document.getElementById("grp-name-in").value = "";
    document.getElementById("group-creator-card").classList.add("hidden");
    activeChatTarget = { kind: "group", id: docRef.id };
    renderChatsSection();
  };

  window.leaveCurrentChat = async () => {
    if (!activeChatTarget) return;
    if (activeChatTarget.kind === "group") {
      await updateDoc(doc(db, "groupChats", activeChatTarget.id), { members: arrayRemove(me.uid) });
    } else if (activeChatTarget.kind === "forum") {
      await updateDoc(doc(db, "users", me.uid), { leftForumChats: arrayUnion(activeChatTarget.id) });
    } else if (activeChatTarget.kind === "dm") {
      await updateDoc(doc(db, "users", me.uid), { hiddenDms: arrayUnion(activeChatTarget.id) });
    }
    activeChatTarget = null;
    document.getElementById("active-chat-title").innerText = "Select a chat";
    document.getElementById("chat-leave-btn").classList.add("hidden");
    document.getElementById("chat-nudge-btn").classList.add("hidden");
    document.getElementById("chat-glitter-toggle-btn").classList.add("hidden");
    document.getElementById("chat-glitter-drawer").classList.add("hidden");
    renderChatsSection();
  };

  window.toggleChatGlitterDrawer = () => {
    document.getElementById("chat-glitter-drawer").classList.toggle("hidden");
  };

  window.clearChatGlitterCanvas = () => {
    const c = document.getElementById("chat-glitter-canvas");
    c.getContext("2d").clearRect(0, 0, c.width, c.height);
  };

  window.sendChatGlitterCard = async () => {
    if (!activeChatTarget) return;
    const c = document.getElementById("chat-glitter-canvas");
    const txt = document.getElementById("chat-glitter-txt").value.trim();
    const drawing = c.toDataURL("image/png");

    const payload = {
      chatType: activeChatTarget.kind,
      senderId: me.uid,
      senderName: shownName(meProfile),
      text: txt,
      stickerUrl: "",
      glitterCard: true,
      glitterDrawing: drawing,
      isNudge: false,
      timestamp: Date.now(),
      timeStr: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
    };
    if (activeChatTarget.kind === "dm") payload.recipientId = activeChatTarget.id;
    if (activeChatTarget.kind === "group") payload.groupId = activeChatTarget.id;
    if (activeChatTarget.kind === "forum") payload.forumName = activeChatTarget.id;

    await addDoc(collection(db, "privateMessages"), payload);
    document.getElementById("chat-glitter-txt").value = "";
    clearChatGlitterCanvas();
    document.getElementById("chat-glitter-drawer").classList.add("hidden");
  };

  function renderChatsSection() {
    if (!meProfile) return;
    const friendIds = (meProfile.friends || []).filter((fid) => !(meProfile.hiddenDms || []).includes(fid));
    const myGroups = groupChatsList.filter((g) => (g.members || []).includes(me.uid));
    const forumRooms = (meProfile.joinedForums || []).filter((fn) => !(meProfile.leftForumChats || []).includes(fn));
    const listEl = document.getElementById("all-chats-list");

    let html = `<div style="font-size:11px; font-weight:800; color:var(--text-secondary); margin-bottom:5px;">Group Forum Chats</div>`;
    html += forumRooms.length
      ? forumRooms.map((fn) => {
          const act = activeChatTarget?.kind === "forum" && activeChatTarget.id === fn;
          return `<button class="chat-thread-btn ${act ? "active" : ""}" onclick="selectChatTarget('forum', '${fn}')"><span># ${fn}</span><span style="font-size:10px; opacity:0.8;">Group</span></button>`;
        }).join("")
      : `<div style="font-size:11.5px; color:var(--text-secondary); margin-bottom:8px;">Join a group to enter its default chat.</div>`;

    html += `<div style="font-size:11px; font-weight:800; color:var(--text-secondary); margin:8px 0 5px;">Private Group Chats</div>`;
    html += myGroups.length
      ? myGroups.map((g) => {
          const act = activeChatTarget?.kind === "group" && activeChatTarget.id === g.id;
          return `<button class="chat-thread-btn ${act ? "active" : ""}" onclick="selectChatTarget('group', '${g.id}')"><span>@ ${g.name}</span><span style="font-size:10px;">(${g.members.length})</span></button>`;
        }).join("")
      : `<div style="font-size:11.5px; color:var(--text-secondary); margin-bottom:8px;">No private groups yet.</div>`;

    html += `<div style="font-size:11px; font-weight:800; color:var(--text-secondary); margin:8px 0 5px;">Friend DMs</div>`;
    html += friendIds.length
      ? friendIds.map((fid) => {
          const u = usersById[fid];
          if (!u) return "";
          const act = activeChatTarget?.kind === "dm" && activeChatTarget.id === fid;
          return `<button class="chat-thread-btn ${act ? "active" : ""}" onclick="selectChatTarget('dm', '${fid}')"><span>${shownName(u)}</span></button>`;
        }).join("")
      : `<div style="font-size:11.5px; color:var(--text-secondary);">Add friends to DM them.</div>`;

    listEl.innerHTML = html;
    renderActiveChatLog();
  }

  window.selectChatTarget = (kind, id) => {
    activeChatTarget = { kind, id };
    const titleEl = document.getElementById("active-chat-title");
    const nudgeBtn = document.getElementById("chat-nudge-btn");
    const leaveBtn = document.getElementById("chat-leave-btn");
    const glitterBtn = document.getElementById("chat-glitter-toggle-btn");
    leaveBtn.classList.remove("hidden");
    glitterBtn.classList.remove("hidden");

    if (kind === "dm") {
      const u = usersById[id];
      titleEl.innerText = `Private Chat with ${u ? shownName(u) : "Friend"}`;
      nudgeBtn.classList.remove("hidden");
    } else if (kind === "group") {
      const g = groupChatsList.find((x) => x.id === id);
      titleEl.innerText = `Private Group: ${g ? g.name : "Group"}`;
      nudgeBtn.classList.add("hidden");
    } else {
      titleEl.innerText = `Group Forum Chat: #${id}`;
      nudgeBtn.classList.add("hidden");
    }
    renderChatsSection();
  };

  window.appendChatEmoji = (sel) => {
    if (!sel.value) return;
    document.getElementById("active-chat-input").value += sel.value;
    sel.value = "";
  };

  window.sendActiveChatMessage = async () => {
    if (!activeChatTarget) return;
    const inp = document.getElementById("active-chat-input");
    const text = inp.value.trim();
    if (!text) return;

    const payload = {
      chatType: activeChatTarget.kind,
      senderId: me.uid,
      senderName: shownName(meProfile),
      text,
      stickerUrl: "",
      glitterCard: false,
      isNudge: false,
      timestamp: Date.now(),
      timeStr: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
    };

    if (activeChatTarget.kind === "dm") payload.recipientId = activeChatTarget.id;
    if (activeChatTarget.kind === "group") payload.groupId = activeChatTarget.id;
    if (activeChatTarget.kind === "forum") payload.forumName = activeChatTarget.id;

    await addDoc(collection(db, "privateMessages"), payload);
    inp.value = "";
  };

  async function sendChatSticker(url, label) {
    if (!activeChatTarget) return;
    const payload = {
      chatType: activeChatTarget.kind,
      senderId: me.uid,
      senderName: shownName(meProfile),
      text: label,
      stickerUrl: url,
      glitterCard: false,
      isNudge: false,
      timestamp: Date.now(),
      timeStr: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
    };
    if (activeChatTarget.kind === "dm") payload.recipientId = activeChatTarget.id;
    if (activeChatTarget.kind === "group") payload.groupId = activeChatTarget.id;
    if (activeChatTarget.kind === "forum") payload.forumName = activeChatTarget.id;
    await addDoc(collection(db, "privateMessages"), payload);
  }

  window.sendChatNudge = async () => {
    if (!activeChatTarget || activeChatTarget.kind !== "dm") return;
    playNudgeEffect();
    await addDoc(collection(db, "privateMessages"), {
      chatType: "dm",
      senderId: me.uid,
      senderName: shownName(meProfile),
      recipientId: activeChatTarget.id,
      text: `⚡ ${shownName(meProfile)} sent a NUDGE! ⚡`,
      stickerUrl: "",
      glitterCard: false,
      isNudge: true,
      timestamp: Date.now(),
      timeStr: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
    });
  };

  function renderActiveChatLog() {
    const log = document.getElementById("active-chat-messages");
    if (!activeChatTarget) {
      log.innerHTML = `<div style="font-size:12px; color:var(--text-secondary);">Choose a group forum chat, private group, or friend DM on the left.</div>`;
      return;
    }

    let msgs = [];
    if (activeChatTarget.kind === "dm") {
      msgs = privateMsgsList.filter(
        (m) => m.chatType === "dm" &&
          ((m.senderId === me.uid && m.recipientId === activeChatTarget.id) ||
           (m.senderId === activeChatTarget.id && m.recipientId === me.uid))
      );
    } else if (activeChatTarget.kind === "group") {
      msgs = privateMsgsList.filter((m) => m.chatType === "group" && m.groupId === activeChatTarget.id);
    } else {
      msgs = privateMsgsList.filter((m) => m.chatType === "forum" && m.forumName === activeChatTarget.id);
    }

    const myFriends = meProfile?.friends || [];

    log.innerHTML = msgs.length
      ? msgs.map((m) => {
          if (m.glitterCard) {
            const canSee = m.senderId === me.uid || myFriends.includes(m.senderId);
            if (!canSee) {
              return `<div class="chat-line" style="font-size:11.5px; color:var(--text-secondary); font-style:italic;">[Friends-only Glitter Sticky Note from ${m.senderName}]</div>`;
            }
            return `
              <div class="glitter-postit" style="max-width:270px;">
                <div style="font-size:11px; font-weight:800;">Glitter Note from ${m.senderName} (${m.timeStr})</div>
                ${m.text ? `<div style="font-size:12.5px; margin-top:3px;">${m.text}</div>` : ""}
                ${m.glitterDrawing ? `<img src="${m.glitterDrawing}" alt="sketch" />` : ""}
              </div>
            `;
          }
          return `
            <div class="chat-line" style="${m.isNudge ? "background:#fef3c7; color:#78350f; font-weight:800;" : ""}">
              <strong>${m.senderName}:</strong> ${m.stickerUrl ? `<img class="sticker-inline" src="${m.stickerUrl}" alt="${m.text}" />` : m.text}
              <span style="font-size:10px; color:var(--text-secondary); margin-left:5px;">(${m.timeStr})</span>
            </div>
          `;
        }).join("")
      : `<div style="font-size:12px; color:var(--text-secondary);">No messages in this chat yet.</div>`;
    log.scrollTop = log.scrollHeight;
  }

  window.sendFriendReq = async (targetId) => {
    await updateDoc(doc(db, "users", targetId), { incomingRequests: arrayUnion(me.uid) });
    await updateDoc(doc(db, "users", me.uid), { outgoingRequests: arrayUnion(targetId) });
    await pushNotification(targetId, `${shownName(meProfile)} sent you a friend request.`);
  };

  window.acceptFriendReq = async (reqId) => {
    await updateDoc(doc(db, "users", me.uid), {
      incomingRequests: arrayRemove(reqId),
      friends: arrayUnion(reqId),
      hiddenDms: arrayRemove(reqId)
    });
    await updateDoc(doc(db, "users", reqId), {
      outgoingRequests: arrayRemove(me.uid),
      friends: arrayUnion(me.uid),
      hiddenDms: arrayRemove(me.uid)
    });
    await pushNotification(reqId, `${shownName(meProfile)} accepted your friend request.`);
  };

  window.declineFriendReq = async (reqId) => {
    await updateDoc(doc(db, "users", me.uid), { incomingRequests: arrayRemove(reqId) });
    await updateDoc(doc(db, "users", reqId), { outgoingRequests: arrayRemove(me.uid) });
  };

  function renderFriendsSection() {
    if (!meProfile) return;
    const fIds = meProfile.friends || [];
    const inc = meProfile.incomingRequests || [];
    const out = meProfile.outgoingRequests || [];

    document.getElementById("friend-requests-list").innerHTML = inc.length
      ? inc.map((id) => {
          const u = usersById[id];
          if (!u) return "";
          return `
            <div class="person-tile">
              <img class="av-link" src="${u.pfp}" alt="pfp" onclick="viewUserProfile('${u.id}')" />
              <div class="person-tile-body">
                <div class="user-link" onclick="viewUserProfile('${u.id}')">${shownName(u)}</div>
                <div style="font-size:11.5px; color:var(--text-secondary);">Incoming friend request</div>
                <div class="btn-cluster" style="margin-top:7px;">
                  <button class="btn-success" onclick="acceptFriendReq('${u.id}')">Accept</button>
                  <button class="btn-danger" onclick="declineFriendReq('${u.id}')">Decline</button>
                </div>
              </div>
            </div>
          `;
        }).join("")
      : `<div class="card-surface" style="grid-column:1/-1; font-size:12px; color:var(--text-secondary);">No pending friend requests.</div>`;

    const myFriends = usersList.filter((u) => fIds.includes(u.id));
    const friendsHtml = myFriends.length
      ? myFriends.map((u) => {
          const on = isUserOnlineNow(u);
          return `
            <div class="person-tile">
              <img class="av-link" src="${u.pfp}" alt="pfp" onclick="viewUserProfile('${u.id}')" />
              <div class="person-tile-body">
                ${on
                  ? `<div class="status-tag-bubble">${u.statusEmoji || "🐷"} ${u.statusText || "Online"}</div>`
                  : `<div class="offline-date-txt">Last online; ${u.lastOnlineDate || "recently"}</div>`
                }
                <div>
                  <span class="user-link" onclick="viewUserProfile('${u.id}')">${shownName(u)}</span>
                  ${isSiteOwner(u) ? `<span class="owner-badge">Owner</span>` : ""}
                </div>
                <div style="font-size:11.5px; font-weight:700; color:${on ? "var(--ok)" : "var(--text-secondary)"};">${on ? "online" : "offline"}</div>
                <div class="btn-cluster" style="margin-top:6px;">
                  <button class="tab-pill" onclick="viewUserProfile('${u.id}')">View Profile</button>
                  <button class="btn-success" onclick="openFriendDmFromProfile('${u.id}')">Chat</button>
                </div>
              </div>
            </div>
          `;
        }).join("")
      : `<div class="card-surface" style="grid-column:1/-1; font-size:12.5px; color:var(--text-secondary);">You have no accepted friends yet.</div>`;

    document.getElementById("accepted-friends-list").innerHTML = friendsHtml;
    document.getElementById("home-friends-activity").innerHTML = friendsHtml;

    const others = usersList.filter((u) => u.id !== me.uid && !fIds.includes(u.id) && !inc.includes(u.id));
    document.getElementById("all-members-list").innerHTML = others.length
      ? others.map((u) => {
          const sent = out.includes(u.id);
          return `
            <div class="person-tile">
              <img class="av-link" src="${u.pfp}" alt="pfp" onclick="viewUserProfile('${u.id}')" />
              <div class="person-tile-body">
                <div>
                  <span class="user-link" onclick="viewUserProfile('${u.id}')">${shownName(u)}</span>
                  ${isSiteOwner(u) ? `<span class="owner-badge">Owner</span>` : ""}
                </div>
                <div style="font-size:11.5px; color:var(--text-secondary);">Member since ${u.memberSince}</div>
                <div class="btn-cluster" style="margin-top:7px;">
                  <button class="${sent ? "tab-pill" : "btn-primary"}" ${sent ? "disabled" : ""} onclick="sendFriendReq('${u.id}')">${sent ? "Requested" : "Add Friend"}</button>
                  <button class="tab-pill" onclick="viewUserProfile('${u.id}')">Profile</button>
                </div>
              </div>
            </div>
          `;
        }).join("")
      : `<div class="card-surface" style="grid-column:1/-1; font-size:12px; color:var(--text-secondary);">No other members to add.</div>`;
  }

  window.applyPresetTheme = async (themeName, persist = true) => {
    document.documentElement.setAttribute("data-theme", themeName);
    const sel = document.getElementById("preset-theme-select");
    if (sel) sel.value = themeName;
    if (persist && me) {
      await updateDoc(doc(db, "users", me.uid), { theme: themeName }).catch(() => {});
    }
  };

  function renderMyProfileSettings() {
    if (!meProfile) return;
    const stage = document.getElementById("my-profile-stage");
    stage.style.backgroundImage = meProfile.profileBg ? `url('${meProfile.profileBg}')` : "none";

    document.getElementById("my-hero-banner").style.backgroundImage = `url('${meProfile.banner || ""}')`;
    document.getElementById("my-hero-pfp").src = meProfile.pfp;
    document.getElementById("my-hero-name").innerHTML = `${shownName(meProfile)} ${isSiteOwner(meProfile) ? `<span class="owner-badge">Owner</span>` : ""}`;
    document.getElementById("my-hero-handle").innerText = `@${meProfile.username}`;
    document.getElementById("my-hero-status").innerText = `${meProfile.statusEmoji || "🐷"} ${meProfile.statusText || "Online"}`;
    document.getElementById("my-hero-song").innerText = meProfile.nowPlaying ? `♫ ${meProfile.nowPlaying}` : "";
    document.getElementById("my-hero-bio").innerText = meProfile.bio || "";

    if (document.activeElement !== document.getElementById("prof-bio-in") &&
        document.activeElement !== document.getElementById("prof-display-in")) {
      document.getElementById("prof-display-in").value = meProfile.displayName || meProfile.username || "";
      document.getElementById("prof-song-in").value = meProfile.nowPlaying || "";
      document.getElementById("prof-bio-in").value = meProfile.bio || "";
    }

    const gal = meProfile.mediaGallery || [];
    document.getElementById("my-media-gallery").innerHTML = gal.length
      ? gal.map((imgUrl) => `<img src="${imgUrl}" alt="media" />`).join("")
      : `<div style="font-size:12px; color:var(--text-secondary);">No media uploaded yet.</div>`;
  }

  window.uploadProfileAsset = async (inp, fieldName) => {
    if (!inp.files || !inp.files[0]) return;
    const fb = document.getElementById("prof-save-feedback");
    fb.innerText = "Uploading...";
    const maxW = fieldName === "pfp" ? 260 : 980;
    const dataUrl = await compressImage(inp.files[0], maxW, 0.72);
    await updateDoc(doc(db, "users", me.uid), { [fieldName]: dataUrl });
    fb.innerText = "Updated!";
    inp.value = "";
  };

  window.clearProfileBg = async () => {
    await updateDoc(doc(db, "users", me.uid), { profileBg: "" });
    document.getElementById("prof-save-feedback").innerText = "Profile background cleared!";
  };

  window.saveProfileSettings = async () => {
    const dName = document.getElementById("prof-display-in").value.trim() || meProfile.username;
    await updateDoc(doc(db, "users", me.uid), {
      displayName: dName,
      theme: document.getElementById("preset-theme-select").value,
      nowPlaying: document.getElementById("prof-song-in").value.trim(),
      bio: document.getElementById("prof-bio-in").value.trim()
    });
    document.getElementById("prof-save-feedback").innerText = "Profile saved!";
  };

  window.addMediaToGallery = async (inp) => {
    if (!inp.files || !inp.files[0]) return;
    const fb = document.getElementById("prof-save-feedback");
    fb.innerText = "Adding photo...";
    const dataUrl = await compressImage(inp.files[0], 640, 0.72);
    await updateDoc(doc(db, "users", me.uid), { mediaGallery: arrayUnion(dataUrl) });
    fb.innerText = "Photo added!";
    inp.value = "";
  };

  function bindDrawingCanvas(canvasId) {
    const canvas = document.getElementById(canvasId);
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    ctx.lineWidth = 3;
    ctx.lineCap = "round";
    ctx.strokeStyle = "#db2777";
    let drawing = false;

    const getPos = (e) => {
      const rect = canvas.getBoundingClientRect();
      const clientX = e.touches ? e.touches[0].clientX : e.clientX;
      const clientY = e.touches ? e.touches[0].clientY : e.clientY;
      return { x: clientX - rect.left, y: clientY - rect.top };
    };

    const start = (e) => {
      drawing = true;
      const p = getPos(e);
      ctx.beginPath();
      ctx.moveTo(p.x, p.y);
    };
    const move = (e) => {
      if (!drawing) return;
      const p = getPos(e);
      ctx.lineTo(p.x, p.y);
      ctx.stroke();
    };
    const end = () => { drawing = false; };

    canvas.addEventListener("mousedown", start);
    canvas.addEventListener("mousemove", move);
    window.addEventListener("mouseup", end);
    canvas.addEventListener("touchstart", start, { passive: true });
    canvas.addEventListener("touchmove", move, { passive: true });
    window.addEventListener("touchend", end);
  }

  window.clearGlitterCanvas = () => {
    const canvas = document.getElementById("glitter-draw-canvas");
    canvas.getContext("2d").clearRect(0, 0, canvas.width, canvas.height);
  };

  window.viewUserProfile = (userId) => {
    if (!userId || !usersById[userId]) return;
    viewedProfileId = userId;
    openSection("profile-view", null);
    renderViewedProfile(userId);
  };

  function renderViewedProfile(userId) {
    const u = usersById[userId];
    if (!u) return;
    const isFriend = (meProfile?.friends || []).includes(userId);
    const isMe = me.uid === userId;

    document.getElementById("vp-title").innerText = `${shownName(u)}'s Profile`;
    const stage = document.getElementById("vp-stage");
    stage.style.backgroundImage = u.profileBg ? `url('${u.profileBg}')` : "none";

    document.getElementById("vp-banner").style.backgroundImage = `url('${u.banner || ""}')`;
    document.getElementById("vp-pfp").src = u.pfp;
    document.getElementById("vp-name").innerHTML = `${shownName(u)} ${isSiteOwner(u) ? `<span class="owner-badge">Owner</span>` : ""}`;
    document.getElementById("vp-handle").innerText = `@${u.username}`;
    document.getElementById("vp-status").innerText = `${u.statusEmoji || "🐷"} ${u.statusText || "Online"}`;
    document.getElementById("vp-song").innerText = u.nowPlaying ? `♫ ${u.nowPlaying}` : "";
    document.getElementById("vp-bio").innerText = u.bio || "";

    let actsHtml = "";
    if (isMe) {
      actsHtml = `<button class="btn-primary" onclick="openSection('account', document.querySelectorAll('.menu-btn')[5])">Edit My Profile</button>`;
    } else if (isFriend) {
      actsHtml = `<button class="btn-success" onclick="openFriendDmFromProfile('${u.id}')">Private Chat</button>`;
    } else {
      actsHtml = `<button class="btn-primary" onclick="sendFriendReq('${u.id}')">Add Friend</button>`;
    }
    document.getElementById("vp-actions").innerHTML = actsHtml;

    const composer = document.getElementById("vp-glitter-composer");
    composer.classList.toggle("hidden", !isFriend);

    const gNotes = u.glitterNotes || [];
    const visibleNotes = (isFriend || isMe) ? gNotes : [];
    document.getElementById("vp-glitter-notes-list").innerHTML = (isFriend || isMe)
      ? (visibleNotes.length
          ? visibleNotes.slice().reverse().map((gn) => `
              <div class="glitter-postit">
                <div style="font-size:11.5px; font-weight:800;">From ${gn.from} (${gn.time})</div>
                ${gn.text ? `<div style="font-size:13px; margin-top:4px;">${gn.text}</div>` : ""}
                ${gn.drawing ? `<img src="${gn.drawing}" alt="sketch" />` : ""}
              </div>
            `).join("")
          : `<div style="font-size:12px; color:var(--text-secondary);">No glitter sticky notes yet.</div>`)
      : `<div style="font-size:12px; color:var(--text-secondary);">Only accepted friends can view or stick glitter post-it notes here.</div>`;

    document.getElementById("vp-stick-glitter-btn").onclick = async () => {
      if (!isFriend) return;
      const canvas = document.getElementById("glitter-draw-canvas");
      const txt = document.getElementById("glitter-note-txt").value.trim();
      const drawing = canvas.toDataURL("image/png");
      await updateDoc(doc(db, "users", userId), {
        glitterNotes: arrayUnion({
          from: shownName(meProfile),
          text: txt,
          drawing,
          time: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
        })
      });
      await pushNotification(userId, `${shownName(meProfile)} stuck a glitter sticky note on your profile!`);
      document.getElementById("glitter-note-txt").value = "";
      clearGlitterCanvas();
    };

    const userVids = videosList.filter((v) => v.creatorId === userId);
    document.getElementById("vp-channel-videos").innerHTML = userVids.length
      ? userVids.map((v) => `
          <div class="card-surface" style="margin-bottom:0;">
            ${v.mediaType === "video"
              ? `<video class="pqcmedia-player" controls src="${v.mediaData}"></video>`
              : `<img class="pqcmedia-player" style="object-fit:cover;" src="${v.mediaData}" alt="${v.title}" />`
            }
            <strong>${v.title}</strong>
          </div>
        `).join("")
      : `<div style="font-size:12px; color:var(--text-secondary);">No PQCmedia uploads on this channel yet.</div>`;

    const gal = u.mediaGallery || [];
    document.getElementById("vp-gallery").innerHTML = gal.length
      ? gal.map((imgUrl) => `<img src="${imgUrl}" alt="media" />`).join("")
      : `<div style="font-size:12px; color:var(--text-secondary);">No public gallery photos uploaded.</div>`;

    const notes = u.wallNotes || [];
    document.getElementById("vp-wallnotes").innerHTML = notes.length
      ? notes.slice().reverse().map((k) => `<div class="comment-box"><strong>${k.from}:</strong> ${k.text} <span style="font-size:10.5px; color:var(--text-secondary);">(${k.time})</span></div>`).join("")
      : `<div style="font-size:12px; color:var(--text-secondary);">No profile wall notes yet.</div>`;

    document.getElementById("vp-wallnote-btn").onclick = async () => {
      const inp = document.getElementById("vp-wallnote-in");
      const err = document.getElementById("vp-wallnote-err");
      const txt = inp.value.trim();
      if (!txt) return;
      const now = Date.now();
      if (now - lastWallNoteAt < 10000) {
        err.innerText = "Please wait 10 seconds before posting another wall note.";
        return;
      }
      err.innerText = "";
      lastWallNoteAt = now;
      await updateDoc(doc(db, "users", userId), {
        wallNotes: arrayUnion({
          from: shownName(meProfile),
          text: txt,
          time: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
        })
      });
      await pushNotification(userId, `${shownName(meProfile)} posted a note on your profile wall.`);
      inp.value = "";
    };
  }

  window.openFriendDmFromProfile = async (friendId) => {
    await updateDoc(doc(db, "users", me.uid), { hiddenDms: arrayRemove(friendId) }).catch(() => {});
    openSection("chats", document.querySelectorAll(".menu-btn")[3]);
    selectChatTarget("dm", friendId);
  };

  window.runGlobalSearch = () => {
    const q = document.getElementById("global-search").value.trim().toLowerCase();
    if (!q) return;
    openSection("search", null);

    const mPosts = postsList.filter(
      (p) => p.title.toLowerCase().includes(q) ||
        (p.subtitle || "").toLowerCase().includes(q) ||
        (p.body || "").toLowerCase().includes(q)
    );
    document.getElementById("sr-posts").innerHTML = mPosts.length
      ? mPosts.map((p) => renderPostElement(p, null)).join("")
      : `<div class="card-surface" style="color:var(--text-secondary);">No matching posts.</div>`;

    const mVids = videosList.filter(
      (v) => v.title.toLowerCase().includes(q) || (v.desc || "").toLowerCase().includes(q)
    );
    document.getElementById("sr-videos").innerHTML = mVids.length
      ? mVids.map((v) => `<div class="card-surface" style="margin-bottom:0;"><strong>${v.title}</strong><div style="font-size:12px; color:var(--text-secondary);">By ${v.creatorName}</div></div>`).join("")
      : `<div class="card-surface" style="grid-column:1/-1; color:var(--text-secondary);">No matching PQCmedia uploads.</div>`;

    const mForums = forumsList.filter(
      (f) => f.name.toLowerCase().includes(q) || (f.description || "").toLowerCase().includes(q)
    );
    document.getElementById("sr-forums").innerHTML = mForums.length
      ? mForums.map((f) => `<div class="card-surface" style="margin-bottom:0;"><strong style="color:var(--accent);">${f.name}</strong><div style="font-size:12px; color:var(--text-secondary);">${f.description}</div></div>`).join("")
      : `<div class="card-surface" style="grid-column:1/-1; color:var(--text-secondary);">No matching groups.</div>`;

    const mUsers = usersList.filter(
      (u) => u.username.toLowerCase().includes(q) || (u.displayName || "").toLowerCase().includes(q)
    );
    document.getElementById("sr-members").innerHTML = mUsers.length
      ? mUsers.map((u) => `<div class="person-tile"><img class="av-link" src="${u.pfp}" alt="pfp" onclick="viewUserProfile('${u.id}')" /><div class="person-tile-body"><span class="user-link" onclick="viewUserProfile('${u.id}')">${shownName(u)}</span><div style="font-size:11.5px; color:var(--text-secondary);">@${u.username}</div></div></div>`).join("")
      : `<div class="card-surface" style="grid-column:1/-1; color:var(--text-secondary);">No matching members.</div>`;
  };

  window.openSection = (secName, btnEl) => {
    document.querySelectorAll(".menu-btn").forEach((b) => b.classList.remove("active"));
    if (btnEl) btnEl.classList.add("active");
    ["home", "forums", "videos", "chats", "friends", "account", "profile-view", "search"].forEach((s) => {
      document.getElementById(`sec-${s}`).classList.add("hidden");
    });
    document.getElementById(`sec-${secName}`).classList.remove("hidden");
  };
</script>
</body>
</html>
""")

with open("index.html", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")

print("Wrote index.html with", len(out), "lines.")
