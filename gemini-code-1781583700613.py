import os

html_code = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SmartRoster 智慧排班系統</title>
    <style>
        :root {
            --sidebar-bg: #1e222d;
            --sidebar-active: #2b313f;
            --bg-main: #f8fafc;
            --text-main: #1f2937;
            --text-muted: #6b7280;
            --border-color: #e5e7eb;
            --primary-purple: #6366f1;
            
            /* 職稱專屬色彩 tokens */
            --color-manager: #8B5CF6;
            --color-fulltime: #3B82F6;
            --color-parttime: #10B981;
            
            --danger-color: #EF4444;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
        }

        body {
            background-color: var(--bg-main);
            color: var(--text-main);
            display: flex;
            height: 100vh;
            overflow: hidden;
        }

        /* 左側導覽列 (100% 還原自截圖) */
        .sidebar {
            width: 240px;
            background-color: var(--sidebar-bg);
            color: #ffffff;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            flex-shrink: 0;
        }

        .sidebar-top {
            padding: 20px 16px;
        }

        .brand-zone {
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 24px;
        }

        .brand-logo {
            width: 28px;
            height: 28px;
            background: linear-gradient(135deg, #6366f1, #3b82f6);
            border-radius: 6px;
        }

        .brand-name {
            font-size: 16px;
            font-weight: 700;
            letter-spacing: 0.5px;
        }

        .company-card {
            background-color: rgba(255, 255, 255, 0.06);
            border-radius: 8px;
            padding: 12px;
            margin-bottom: 24px;
        }

        .company-card .label {
            font-size: 11px;
            color: #9ca3af;
        }

        .company-card .name {
            font-size: 14px;
            font-weight: 700;
            margin-top: 2px;
        }

        .company-card .status {
            font-size: 11px;
            color: #10b981;
            display: flex;
            align-items: center;
            gap: 4px;
            margin-top: 4px;
        }

        .nav-title {
            font-size: 11px;
            color: #6b7280;
            text-transform: uppercase;
            margin-bottom: 8px;
            padding-left: 8px;
        }

        .nav-item {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 10px 12px;
            font-size: 13px;
            color: #9ca3af;
            cursor: pointer;
            border-radius: 6px;
            margin-bottom: 4px;
            text-decoration: none;
        }

        .nav-item:hover, .nav-item.active {
            background-color: var(--sidebar-active);
            color: #ffffff;
        }

        .nav-badge {
            background-color: #ef4444;
            color: white;
            font-size: 11px;
            padding: 1px 6px;
            border-radius: 10px;
            margin-left: auto;
        }

        .sidebar-bottom {
            padding: 16px;
            border-top: 1px solid rgba(255, 255, 255, 0.08);
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .user-avatar {
            width: 32px;
            height: 32px;
            background-color: #8b5cf6;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 13px;
            font-weight: bold;
            color: white;
        }

        /* 右側主容器 */
        .main-container {
            flex: 1;
            display: flex;
            flex-direction: column;
            overflow: hidden;
            background-color: #ffffff;
        }

        /* 頂部控制列 */
        .top-header {
            height: 56px;
            border-bottom: 1px solid var(--border-color);
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 24px;
            flex-shrink: 0;
            background-color: #ffffff;
        }

        .top-header-left {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .sheet-title {
            font-size: 16px;
            font-weight: 700;
            color: #111827;
        }

        .sheet-status-tag {
            background-color: #fffbeb;
            color: #b45309;
            font-size: 11px;
            padding: 2px 6px;
            border-radius: 4px;
            font-weight: 600;
        }

        .top-header-right {
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .btn-header {
            padding: 6px 14px;
            font-size: 12px;
            font-weight: 600;
            border-radius: 6px;
            border: 1px solid var(--border-color);
            background-color: #ffffff;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 4px;
        }

        .btn-header-primary {
            background-color: #6366f1;
            color: #ffffff;
            border-color: #6366f1;
        }

        /* 視窗內容區塊：包含左邊功能頁與右邊 AI 顧問 */
        .workspace-wrapper {
            flex: 1;
            display: flex;
            overflow: hidden;
        }

        .content-view {
            flex: 1;
            overflow-y: auto;
            padding: 24px;
            background-color: #f9fafb;
        }

        .view-section {
            display: none;
        }

        .view-section.active {
            display: block;
        }

        /* ==================== 頁面樣式 1: 排班管理網格 ==================== */
        .filter-bar {
            padding: 0 0 16px 0;
            display: flex;
            align-items: center;
            justify-content: space-between;
            font-size: 12px;
        }

        .sys-select {
            padding: 4px 8px;
            border: 1px solid var(--border-color);
            border-radius: 4px;
            font-size: 12px;
            outline: none;
            background-color: white;
        }

        .legend-zone {
            display: flex;
            align-items: center;
            gap: 12px;
            color: var(--text-muted);
            margin-left: 12px;
        }

        .legend-item {
            display: flex;
            align-items: center;
            gap: 4px;
        }

        .legend-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
        }

        .grid-scroll-container {
            border: 1px solid var(--border-color);
            background-color: white;
            border-radius: 8px;
            overflow: auto;
            max-width: 100%;
        }

        table.roster-table {
            border-collapse: separate;
            border-spacing: 0;
            width: 100%;
        }

        table.roster-table th, table.roster-table td {
            border-bottom: 1px solid var(--border-color);
            border-right: 1px solid var(--border-color);
            padding: 6px 8px;
            text-align: center;
            min-width: 85px;
            font-size: 12px;
        }

        table.roster-table th {
            background-color: #f9fafb;
            color: var(--text-muted);
            font-weight: 600;
            position: sticky;
            top: 0;
            z-index: 10;
        }

        th.sticky-col-1, td.sticky-col-1 {
            position: sticky;
            left: 0;
            background-color: #ffffff;
            z-index: 15;
            min-width: 45px;
        }
        th.sticky-col-2, td.sticky-col-2 {
            position: sticky;
            left: 45px;
            background-color: #ffffff;
            z-index: 15;
            min-width: 140px;
            text-align: left;
        }
        th.sticky-col-1, th.sticky-col-2 { z-index: 20; }

        .cell-box {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 38px;
        }

        .cell-top { font-weight: 600; color: #2563eb; }
        .cell-top.shift-afternoon { color: #d97706; }
        .cell-top.shift-off { color: var(--text-muted); font-weight: normal; }
        .cell-bottom { font-size: 11px; color: var(--text-muted); margin-top: 2px; }

        .violation-cell {
            border: 1px solid var(--danger-color) !important;
            background-color: #fef2f2 !important;
            position: relative;
        }
        .violation-dot {
            position: absolute;
            top: 4px;
            right: 4px;
            width: 5px;
            height: 5px;
            background-color: var(--danger-color);
            border-radius: 50%;
        }

        .emp-name-pill { display: inline-flex; align-items: center; gap: 6px; }
        .role-pill { font-size: 10px; font-weight: 600; padding: 1px 6px; border-radius: 4px; }
        .pill-manager { background-color: rgba(139,92,246,0.15); color: var(--color-manager); }
        .pill-fulltime { background-color: rgba(59,130,246,0.15); color: var(--color-fulltime); }
        .pill-parttime { background-color: rgba(16,185,129,0.15); color: var(--color-parttime); }

        .closed-column-cell { background-color: #f3f4f6 !important; color: #9ca3af !important; font-size: 11px; }

        .meta-row { background-color: #f9fafb !important; }
        .meta-row td { text-align: left !important; color: var(--text-main); padding: 8px 12px; }
        .meta-title { font-weight: 700; color: var(--text-main); }
        .meta-input { width: 100%; border: 1px solid transparent; background: transparent; font-size: 12px; outline: none; }
        .meta-input:focus { background-color: #ffffff; border-color: var(--border-color); border-radius: 4px; }


        /* ==================== 頁面樣式 2: 數據看板 (100% 還原自截圖) ==================== */
        .dashboard-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 16px;
            margin-bottom: 16px;
        }

        .dashboard-card {
            background-color: #ffffff;
            border-radius: 12px;
            border: 1px solid var(--border-color);
            padding: 20px;
            position: relative;
            box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
        }

        .card-double-width {
            grid-column: span 2;
        }

        .card-header-zone {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 12px;
        }

        .card-title-eng { font-size: 11px; color: var(--text-muted); text-transform: uppercase; }
        .card-title-zh { font-size: 14px; font-weight: 600; color: var(--text-muted); margin-top: 1px; }

        .card-value {
            font-size: 32px;
            font-weight: 700;
            color: #0f172a;
            margin-bottom: 8px;
        }

        .card-subtext {
            font-size: 12px;
            color: var(--text-muted);
        }

        .trend-badge {
            font-size: 12px;
            font-weight: 600;
            display: inline-flex;
            align-items: center;
            gap: 2px;
        }
        .trend-up { color: #10b981; }
        .trend-down { color: #ef4444; }

        .card-icon-container {
            width: 36px;
            height: 36px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .cic-green { background-color: #ecfdf5; color: #10b981; }
        .cic-purple { background-color: #f5f3ff; color: #8b5cf6; }
        .cic-orange { background-color: #fff7ed; color: #f97316; }
        .cic-slate { background-color: #f1f5f9; color: #475569; }

        /* 數據看板專屬進度條 */
        .progress-lane {
            background-color: #e2e8f0;
            height: 8px;
            border-radius: 4px;
            width: 100%;
            margin: 12px 0;
            overflow: hidden;
        }
        .progress-fill {
            background-color: #f59e0b;
            height: 100%;
            border-radius: 4px;
        }


        /* ==================== 右側 AI 顧問邊欄 ==================== */
        .ai-consultant-sidebar {
            width: 320px;
            border-left: 1px solid var(--border-color);
            background-color: #ffffff;
            display: flex;
            flex-direction: column;
            flex-shrink: 0;
        }

        .ai-sidebar-header {
            padding: 16px;
            border-bottom: 1px solid var(--border-color);
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 14px;
            font-weight: 700;
        }

        .ai-sidebar-header .dot {
            width: 8px;
            height: 8px;
            background-color: #10b981;
            border-radius: 50%;
        }

        .ai-dialog-body {
            flex: 1;
            padding: 16px;
            background-color: #f9fafb;
            overflow-y: auto;
        }

        .ai-bubble {
            background-color: #ffffff;
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 12px;
            font-size: 12px;
            line-height: 1.6;
        }

        .ai-link {
            color: #2563eb;
            text-decoration: underline;
            cursor: pointer;
            font-weight: bold;
        }

        .ai-quick-actions {
            padding: 16px;
            border-top: 1px solid var(--border-color);
            display: flex;
            flex-direction: column;
            gap: 6px;
        }

        .quick-btn {
            background-color: #f3f4f6;
            border: 1px solid var(--border-color);
            padding: 8px 12px;
            border-radius: 6px;
            font-size: 11px;
            text-align: left;
            cursor: pointer;
            font-weight: 500;
            color: #374151;
        }
        .quick-btn:hover { background-color: #e5e7eb; }
    </style>
</head>
<body>

    <!-- 1. 左側導覽列 (完全還原自截圖) -->
    <div class="sidebar">
        <div class="sidebar-top">
            <div class="brand-zone">
                <div class="brand-logo"></div>
                <div class="brand-name">SmartRoster</div>
            </div>
            
            <div class="company-card">
                <div class="label">公司</div>
                <div class="name">台北市立圖書館</div>
                <div class="status"><span style="width:6px;height:6px;background:#10b981;border-radius:50%;"></span> 管理員 Admin</div>
            </div>

            <div class="nav-title">主功能</div>
            <div class="nav-item active" id="menu-roster" onclick="switchPage('roster')">
                <span>📅 排班管理</span>
                <span class="nav-badge">3</span>
            </div>
            <div class="nav-item" id="menu-dashboard" onclick="switchPage('dashboard')">
                <span>📊 數據看板</span>
            </div>
        </div>

        <div class="sidebar-bottom">
            <div class="user-avatar">林</div>
            <div>
                <div style="font-size:13px; font-weight:700;">林主任</div>
                <div style="font-size:11px; color:#9ca3af;">admin@library.gov.tw</div>
            </div>
        </div>
    </div>

    <!-- 右側核心主面板 -->
    <div class="main-container">
        
        <!-- 2. 頂部大按鈕與排班資訊列 -->
        <div class="top-header">
            <div class="top-header-left">
                <span class="sheet-title" id="page-title">2026年6月 班表</span>
                <span class="sheet-status-tag" id="page-tag">草稿</span>
                <span style="font-size:12px; color:var(--text-muted);">台北市立圖書館 · 8名員工 · 基準 168h (21工作天)</span>
            </div>
            <div class="top-header-right">
                <button class="btn-header" onclick="alert('規則異常篩查：陳志豪跨月上班天數超出限制。')">⚠️ 3 項違規</button>
                <button class="btn-header" onclick="switchPage('dashboard')">📊 看板</button>
                <button class="btn-header" onclick="alert('開啟排班核心參數設定後台')">⚙️ 設定</button>
                <button class="btn-header" style="color:#6366f1;" onclick="alert('AI 引擎已啟動優化排程！')">🪄 AI 自動排班</button>
                <button class="btn-header btn-header-primary" onclick="alert('日曆同步成功！已成功透過 Google Calendar API 同步並覆蓋 8 名同仁的個人日曆狀態。')">✓ 儲存設定</button>
            </div>
        </div>

        <!-- 3. 中央切換分頁區塊 -->
        <div class="workspace-wrapper">
            
            <div class="content-view">
                
                <!-- ==================== 分頁 [排班管理] ==================== -->
                <div id="section-roster" class="view-section active">
                    <div class="filter-bar">
                        <div class="filter-left">
                            <select class="sys-select"><option>2026 年</option></select>
                            <select class="sys-select"><option>6 月</option></select>
                            <div class="legend-zone">
                                <span>圖例：</span>
                                <div class="legend-item"><span class="legend-dot" style="background:#2563eb;"></span> 早班</div>
                                <div class="legend-item"><span class="legend-dot" style="background:#d97706;"></span> 午班</div>
                                <div class="legend-item"><span class="legend-dot" style="background:#6b7280;"></span> 休假</div>
                                <div class="legend-item"><span class="legend-dot" style="background:#ef4444;"></span> 違規</div>
                            </div>
                        </div>
                        <div style="color:var(--text-muted);">⏱ 2026年6月基準工時：168h (21工作天 × 8h)</div>
                    </div>

                    <div class="grid-scroll-container">
                        <table class="roster-table">
                            <thead>
                                <tr>
                                    <th class="sticky-col-1">#</th>
                                    <th class="sticky-col-2">員工</th>
                                    <th>1<br><span style="font-size:10px;font-weight:normal;">一</span></th>
                                    <th>2<br><span style="font-size:10px;font-weight:normal;">二</span></th>
                                    <th>3<br><span style="font-size:10px;font-weight:normal;">三</span></th>
                                    <th>4<br><span style="font-size:10px;font-weight:normal;">四</span></th>
                                    <th>5<br><span style="font-size:10px;font-weight:normal;">五</span></th>
                                    <th>6<br><span style="font-size:10px;font-weight:normal;">六</span></th>
                                    <th style="background-color:#fee2e2; color:#ef4444;">7<br><span style="font-size:10px;">日</span></th>
                                    <th>8<br><span style="font-size:10px;font-weight:normal;">一</span></th>
                                    <th>9<br><span style="font-size:10px;font-weight:normal;">二</span></th>
                                    <th>10<br><span style="font-size:10px;font-weight:normal;">三</span></th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr>
                                    <td class="sticky-col-1">1</td>
                                    <td class="sticky-col-2">
                                        <div class="emp-name-pill"><strong>林美玲</strong> <span class="role-pill pill-manager">主管</span></div>
                                    </td>
                                    <td><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">內勤</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">內勤</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top shift-afternoon">午班</span><span class="cell-bottom">內勤</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top shift-off">休</span><span class="cell-bottom">-</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">內勤</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top shift-afternoon">午班</span><span class="cell-bottom">內勤</span></div></td>
                                    <td class="closed-column-cell">選舉日<br>全館休館</td>
                                    <td><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">內勤</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">內勤</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top shift-afternoon">午班</span><span class="cell-bottom">內勤</span></div></td>
                                </tr>
                                <tr>
                                    <td class="sticky-col-1">2</td>
                                    <td class="sticky-col-2">
                                        <div class="emp-name-pill"><strong>陳志豪</strong> <span class="role-pill pill-fulltime">正職</span></div>
                                    </td>
                                    <td class="violation-cell"><div class="violation-dot"></div><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">櫃台</span></div></td>
                                    <td class="violation-cell"><div class="violation-dot"></div><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">櫃台</span></div></td>
                                    <td class="violation-cell"><div class="violation-dot"></div><div class="cell-box"><span class="cell-top shift-afternoon">午班</span><span class="cell-bottom">櫃台</span></div></td>
                                    <td class="violation-cell"><div class="violation-dot"></div><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">櫃台</span></div></td>
                                    <td class="violation-cell"><div class="violation-dot"></div><div class="cell-box"><span class="cell-top shift-afternoon">午班</span><span class="cell-bottom">櫃台</span></div></td>
                                    <td class="violation-cell"><div class="violation-dot"></div><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">櫃台</span></div></td>
                                    <td class="closed-column-cell">選舉日<br>全館休館</td>
                                    <td><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">櫃台</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top shift-afternoon">午班</span><span class="cell-bottom">外展</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">櫃台</span></div></td>
                                </tr>
                                <tr>
                                    <td class="sticky-col-1">3</td>
                                    <td class="sticky-col-2">
                                        <div class="emp-name-pill"><strong>王雅婷</strong> <span class="role-pill pill-fulltime">正職</span></div>
                                    </td>
                                    <td><div class="cell-box"><span class="cell-top shift-afternoon">午班</span><span class="cell-bottom">外展</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">櫃台</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top shift-off">休</span><span class="cell-bottom">-</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top shift-afternoon">午班</span><span class="cell-bottom">外展</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">櫃台</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">櫃台</span></div></td>
                                    <td class="closed-column-cell">選舉日<br>全館休館</td>
                                    <td><div class="cell-box"><span class="cell-top shift-off">休</span><span class="cell-bottom">-</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top shift-afternoon">午班</span><span class="cell-bottom">外展</span></div></td>
                                    <td><div class="cell-box"><span class="cell-top">早班</span><span class="cell-bottom">櫃台</span></div></td>
                                </tr>
                                <tr class="meta-row">
                                    <td class="sticky-col-1" style="background:#f3f4f6;">🎯</td>
                                    <td class="sticky-col-2" style="background:#f3f4f6;"><span class="meta-title">活動行</span></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value="讀書會"></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value="親子講座"></td>
                                    <td style="background-color:#e5e7eb;"></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value="書展開幕"></td>
                                </tr>
                                <tr class="meta-row">
                                    <td class="sticky-col-1" style="background:#f3f4f6;">🏛️</td>
                                    <td class="sticky-col-2" style="background:#f3f4f6;"><span class="meta-title">場租行</span></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value="場租-A廳"></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td style="background-color:#e5e7eb;"></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value="場租-B廳"></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                </tr>
                                <tr class="meta-row">
                                    <td class="sticky-col-1" style="background:#f3f4f6;">📝</td>
                                    <td class="sticky-col-2" style="background:#f3f4f6;"><span class="meta-title">備註行</span></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td style="background-color:#cbd5e1; font-weight:bold; text-align:center !important;">全館休館</td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                    <td><input type="text" class="meta-input" value=""></td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- ==================== 分頁 [數據看板] (100% 還原自截圖) ==================== -->
                <div id="section-dashboard" class="view-section">
                    <div class="dashboard-grid">
                        
                        <!-- 卡片 1: 法規合規率 (雙倍寬) -->
                        <div class="dashboard-card card-double-width">
                            <div class="card-header-zone">
                                <div>
                                    <div class="card-title-eng">Compliance Score</div>
                                    <div class="card-title-zh">法規合規率</div>
                                </div>
                                <div class="card-icon-container cic-green"><i class="material-icons">check_circle</i></div>
                            </div>
                            <div class="card-value">91.2%</div>
                            <div style="font-size:12px; margin-bottom:4px;">台灣勞動基準法合規指標 <span class="trend-badge trend-down">↘ -3.4% 較上月</span></div>
                            <div style="font-size:11px; color:var(--text-muted); margin-top:8px;">合規進度</div>
                            <div class="progress-lane"><div class="progress-fill" style="width: 91.2%;"></div></div>
                            <div class="card-subtext" style="color:#d97706;">3 項違規待處理 · 修正後可達 100%</div>
                        </div>

                        <!-- 卡片 2: 班表覆蓋率 -->
                        <div class="dashboard-card">
                            <div class="card-header-zone">
                                <div>
                                    <div class="card-title-eng">Coverage Rate</div>
                                    <div class="card-title-zh">班表覆蓋率</div>
                                </div>
                                <div class="card-icon-container cic-purple"><i class="material-icons">event_available</i></div>
                            </div>
                            <div class="card-value">96.7%</div>
                            <div class="card-subtext">必要班次已綁定比例 <span class="trend-badge trend-up">↑ +1.2% 較上月</span></div>
                        </div>

                        <!-- 卡片 3: 當前違規數 -->
                        <div class="dashboard-card">
                            <div class="card-header-zone">
                                <div>
                                    <div class="card-title-eng">Active Violations</div>
                                    <div class="card-title-zh">當前違規數</div>
                                </div>
                                <div class="card-icon-container cic-orange"><i class="material-icons">warning</i></div>
                            </div>
                            <div class="card-value" style="color:var(--danger-color);">3</div>
                            <div class="card-subtext">連班超限 × 1 · 疲勞班型 × 2 <span class="trend-badge trend-down" style="color:var(--danger-color);">+2 較上月</span></div>
                        </div>

                        <!-- 卡片 4: 本月總排班工時 -->
                        <div class="dashboard-card">
                            <div class="card-header-zone">
                                <div>
                                    <div class="card-title-eng">Total Scheduled Hours</div>
                                    <div class="card-title-zh">本月總排班工時</div>
                                </div>
                                <div class="card-icon-container cic-slate"><i class="material-icons">schedule</i></div>
                            </div>
                            <div class="card-value">1,248</div>
                            <div class="card-subtext">8 名員工合計 · 法定上限 1,344 小時 <span class="trend-badge trend-down">↓ -32 小時 較上月</span></div>
                        </div>

                        <!-- 卡片 5: 平均連班天數 -->
                        <div class="dashboard-card">
                            <div class="card-header-zone">
                                <div>
                                    <div class="card-title-eng">Avg Consecutive Days</div>
                                    <div class="card-title-zh">平均連班天數</div>
                                </div>
                                <div class="card-icon-container cic-slate"><i class="material-icons">sync</i></div>
                            </div>
                            <div class="card-value">3.2</div>
                            <div class="card-subtext">法定上限：連續 5 天 <span class="trend-badge trend-up">↑ +0.2天 較上月</span></div>
                        </div>

                        <!-- 卡片 6: 外展任務佔比 -->
                        <div class="dashboard-card">
                            <div class="card-header-zone">
                                <div>
                                    <div class="card-title-eng">Outreach Assignment Ratio</div>
                                    <div class="card-title-zh">外展任務佔比</div>
                                </div>
                                <div class="card-icon-container cic-green"><i class="material-icons">location_on</i></div>
                            </div>
                            <div class="card-value">38%</div>
                            <div class="card-subtext">外展 vs 櫃檯人力分工比例 <span class="trend-badge trend-down">↘ -2% 較上月</span></div>
                        </div>

                    </div>
                </div>

            </div>

            <!-- 4. 右側 AI 顧問邊欄 (數據/排班狀態即時聯動變更) -->
            <div class="ai-consultant-sidebar">
                <div class="ai-sidebar-header">
                    <span class="dot"></span>
                    <span id="ai-sidebar-title">AI 排班顧問</span>
                </div>
                <div class="ai-dialog-body">
                    <div class="ai-bubble" id="ai-bubble-content">
                        您好！我是 SmartRoster AI 排班顧問。我已分析 2026年6月 的班表，發現 <span style="color:red; font-weight:bold;">3 項法規違規</span>需要處理。您可以使用下方快捷按鈕，或直接輸入問題。
                    </div>
                </div>
                <div class="ai-quick-actions" id="ai-quick-area">
                    <div style="font-size:11px; color:var(--text-muted); margin-bottom:4px;">快捷提問</div>
                    <button class="quick-btn" onclick="triggerAiResponse('辛苦')">最辛苦的員工？</button>
                    <button class="quick-btn" onclick="triggerAiResponse('摘要')">本月法規違規摘要</button>
                    <button class="quick-btn" onclick="triggerAiResponse('建議')">AI 排班精準優化建議</button>
                </div>
            </div>

        </div>
    </div>

    <script>
        // 切換頁面邏輯 (排班管理 vs 數據看板)
        function switchPage(pageId) {
            document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
            document.querySelectorAll('.view-section').forEach(el => el.classList.remove('active'));
            
            if (pageId === 'roster') {
                document.getElementById('menu-roster').classList.add('active');
                document.getElementById('section-roster').classList.add('active');
                document.getElementById('page-title').textContent = "2026年6月 班表";
                document.getElementById('page-tag').textContent = "草稿";
                
                document.getElementById('ai-sidebar-title').textContent = "AI 排班顧問";
                document.getElementById('ai-bubble-content').innerHTML = `您好！我是 SmartRoster AI 排班顧問。我已分析 2026年6月 的班表，發現 <span style="color:red; font-weight:bold;">3 項法規違規</span>需要處理。您可以點擊同仁 <span class="ai-link" onclick="focusUserRow()">陳志豪</span> 的格子查看衝突詳情。`;
                
                document.getElementById('ai-quick-area').innerHTML = `
                    <div style="font-size:11px; color:var(--text-muted); margin-bottom:4px;">快捷提問</div>
                    <button class="quick-btn" onclick="triggerAiResponse('辛苦')">最辛苦的員工？</button>
                    <button class="quick-btn" onclick="triggerAiResponse('摘要')">本月班表合規摘要</button>
                    <button class="quick-btn" onclick="triggerAiResponse('建議')">AI 排班優化配置</button>
                `;
            } else {
                document.getElementById('menu-dashboard').classList.add('active');
                document.getElementById('section-dashboard').classList.add('active');
                document.getElementById('page-title').textContent = "數據看板";
                document.getElementById('page-tag').textContent = "即時資料";
                
                document.getElementById('ai-sidebar-title').textContent = "AI 數據顧問";
                document.getElementById('ai-bubble-content').innerHTML = `您好！我是 SmartRoster AI 數據分析顧問。我已分析 2026年6月 的人力成本與排班數據。本月預估總成本為 **NT$348,400**，合規率 91.2%，有 3 項違規需要處理。請問您想深入了解哪個面向？`;
                
                document.getElementById('ai-quick-area').innerHTML = `
                    <div style="font-size:11px; color:var(--text-muted); margin-bottom:4px;">快捷提問</div>
                    <button class="quick-btn" onclick="triggerAiResponse('成本')">本月成本結構摘要</button>
                    <button class="quick-btn" onclick="triggerAiResponse('高風險')">高風險疲勞員工分析</button>
                    <button class="quick-btn" onclick="triggerAiResponse('趨勢')">下季人力需求預測趨勢</button>
                `;
            }
        }

        // 模擬點擊 AI 對話框超連結聚焦至特定同仁格子
        function focusUserRow() {
            alert("已成功定位並將視窗焦點（Focus）聚焦至陳志豪同仁的跨月連續工作異常格子。");
        }

        // 模擬 AI 動態回覆
        function triggerAiResponse(type) {
            const bubble = document.getElementById('ai-bubble-content');
            if (type === '辛苦') {
                bubble.innerHTML = "📊 **分析報告**：本月最辛苦的員工為 **陳志豪**。排班總時數達 176 小時，且包含了 2 次連續跨月值班。建議安排額外補休。";
            } else if (type === '成本') {
                bubble.innerHTML = "💰 **成本摘要**：本月固定薪資佔比 72%，兼職與外展加班費用佔比 28%。目前的預算控制在安全範圍內，主要成本超支來自法規違規產生的潛在調度津貼。";
            } else if (type === '高風險') {
                bubble.innerHTML = "⚠️ **風險報告**：兼職人員 **王小明** 與正職 **陳志豪** 目前處於中高疲勞指數。主要是外展任務與櫃檯高密集輪轉所致，AI 建議微調 6/15 的班別。";
            } else {
                bubble.innerHTML = "🤖 **AI 建議**：系統建議一鍵啟動「自動排班最佳化」，自動排除現有的 3 項法規違規，並優化櫃檯 vs 外展的人力互斥配置。";
            }
        }
    </script>
</body>
</html>
"""

with open('smart_roster_complete_system.html', 'w', encoding='utf-8') as f:
    f.write(html_code)

print("File built successfully.")