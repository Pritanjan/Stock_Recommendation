import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule

def create_ultimate_portfolio(filename="My_Stock_Portfolio_Tracker.xlsx"):
    wb = openpyxl.Workbook()
    wb.remove(wb.active)  # Remove default blank sheet

    # =========================================================
    # THEME & VISUAL STYLING PALETTE
    # =========================================================
    # Deep Executive Navy & Slate
    NAVY_MAIN = "0F172A"         # Slate 900
    NAVY_SUB = "1E293B"          # Slate 800
    SLATE_HEADER = "334155"      # Slate 700
    INDIGO_BOND = "3730A3"       # Indigo 800 for Bonds
    INDIGO_SUB = "4338CA"        # Indigo 700
    ACCENT_BLUE = "2563EB"       # Blue 600

    # Soft, elegant card backgrounds & zebra rows
    CARD_BG = "F8FAFC"           # Slate 50
    CARD_BORDER = "CBD5E1"       # Slate 300
    ZEBRA_ROW = "F1F5F9"         # Slate 100
    ZEBRA_BOND = "EEF2FF"        # Indigo 50
    TEXT_DARK = "0F172A"         # Slate 900
    TEXT_MUTED = "64748B"        # Slate 500
    WHITE = "FFFFFF"

    # Status & Financial Alert Colors
    GREEN_TEXT = "065F46"        # Emerald 800
    GREEN_BG = "D1FAE5"          # Emerald 100
    RED_TEXT = "991B1B"          # Rose 800
    RED_BG = "FEE2E2"            # Rose 100
    YELLOW_TEXT = "854D0E"       # Amber 800
    YELLOW_BG = "FEF9C3"         # Amber 100
    BLUE_TEXT = "1E40AF"         # Blue 800
    BLUE_BG = "DBEAFE"           # Blue 100
    INDIGO_TEXT = "3730A3"
    INDIGO_CARD_BG = "F5F3FF"

    # Standard Fonts
    font_title = Font(name="Segoe UI", size=16, bold=True, color=NAVY_MAIN)
    font_subtitle = Font(name="Segoe UI", size=9.5, italic=True, color=TEXT_MUTED)
    font_section = Font(name="Segoe UI", size=12, bold=True, color=NAVY_MAIN)
    font_section_bond = Font(name="Segoe UI", size=12, bold=True, color=INDIGO_BOND)
    font_header = Font(name="Segoe UI", size=10, bold=True, color=WHITE)
    font_body = Font(name="Segoe UI", size=9.5, color=TEXT_DARK)
    font_bold = Font(name="Segoe UI", size=9.5, bold=True, color=TEXT_DARK)
    font_kpi_num = Font(name="Segoe UI", size=14.5, bold=True, color=NAVY_MAIN)
    font_kpi_label = Font(name="Segoe UI", size=8.5, bold=True, color=TEXT_MUTED)

    font_green = Font(name="Segoe UI", size=9.5, bold=True, color=GREEN_TEXT)
    font_red = Font(name="Segoe UI", size=9.5, bold=True, color=RED_TEXT)
    font_yellow = Font(name="Segoe UI", size=9.5, bold=True, color=YELLOW_TEXT)

    # Standard Fills
    fill_header = PatternFill(start_color=NAVY_MAIN, end_color=NAVY_MAIN, fill_type="solid")
    fill_subheader = PatternFill(start_color=NAVY_SUB, end_color=NAVY_SUB, fill_type="solid")
    fill_bond_header = PatternFill(start_color=INDIGO_BOND, end_color=INDIGO_BOND, fill_type="solid")
    fill_bond_sub = PatternFill(start_color=INDIGO_SUB, end_color=INDIGO_SUB, fill_type="solid")
    fill_card = PatternFill(start_color=CARD_BG, end_color=CARD_BG, fill_type="solid")
    fill_card_bond = PatternFill(start_color=INDIGO_CARD_BG, end_color=INDIGO_CARD_BG, fill_type="solid")
    fill_zebra = PatternFill(start_color=ZEBRA_ROW, end_color=ZEBRA_ROW, fill_type="solid")
    fill_zebra_bond = PatternFill(start_color=ZEBRA_BOND, end_color=ZEBRA_BOND, fill_type="solid")
    fill_green = PatternFill(start_color=GREEN_BG, end_color=GREEN_BG, fill_type="solid")
    fill_red = PatternFill(start_color=RED_BG, end_color=RED_BG, fill_type="solid")
    fill_yellow = PatternFill(start_color=YELLOW_BG, end_color=YELLOW_BG, fill_type="solid")
    fill_blue = PatternFill(start_color=BLUE_BG, end_color=BLUE_BG, fill_type="solid")

    # Borders
    thin_border_color = "E2E8F0"
    thin_border = Border(
        left=Side(style='thin', color=thin_border_color),
        right=Side(style='thin', color=thin_border_color),
        top=Side(style='thin', color=thin_border_color),
        bottom=Side(style='thin', color=thin_border_color)
    )
    card_border = Border(
        left=Side(style='thin', color=CARD_BORDER),
        right=Side(style='thin', color=CARD_BORDER),
        top=Side(style='thin', color=CARD_BORDER),
        bottom=Side(style='thin', color=CARD_BORDER)
    )
    total_border = Border(
        top=Side(style='thin', color=NAVY_MAIN),
        bottom=Side(style='double', color=NAVY_MAIN)
    )

    align_center = Alignment(horizontal="center", vertical="center")
    align_left = Alignment(horizontal="left", vertical="center")
    align_right = Alignment(horizontal="right", vertical="center")

    CURRENCY_FORMAT = "₹#,##0.00"
    PERCENT_FORMAT = "0.00%"
    NUMBER_FORMAT = "#,##0"

    def style_card(ws, col1, col2, row_lbl, row_val, label, formula_or_val, num_format, is_bond=False):
        ws.merge_cells(f"{col1}{row_lbl}:{col2}{row_lbl}")
        ws.merge_cells(f"{col1}{row_val}:{col2}{row_val}")

        lbl = ws[f"{col1}{row_lbl}"]
        lbl.value = label
        lbl.font = font_kpi_label
        lbl.alignment = align_center

        val = ws[f"{col1}{row_val}"]
        val.value = formula_or_val
        val.font = font_kpi_num
        val.alignment = align_center
        val.number_format = num_format

        use_fill = fill_card_bond if is_bond else fill_card
        for c in [col1, col2]:
            ws[f"{c}{row_lbl}"].fill = use_fill
            ws[f"{c}{row_lbl}"].border = card_border
            ws[f"{c}{row_val}"].fill = use_fill
            ws[f"{c}{row_val}"].border = card_border

    # =============================================================
    # 1. TAB: 📊 Dashboard (Executive Overview)
    # =============================================================
    ws_dash = wb.create_sheet(title="📊 Dashboard")
    ws_dash.views.sheetView[0].showGridLines = True

    ws_dash["B2"] = "PORTFOLIO PERFORMANCE & WEALTH DASHBOARD"
    ws_dash["B2"].font = font_title
    ws_dash["B3"] = "Unified financial summary of Stocks, Bonds, Realized Profits, Dividends, Intraday, and Groww Balance"
    ws_dash["B3"].font = font_subtitle

    # KPI Row 1: Equities & Live Portfolio Valuation (Row 5 & 6)
    style_card(ws_dash, "B", "C", 5, 6, "STOCKS INVESTED (COST)", "='📈 Open Holdings'!G18", CURRENCY_FORMAT)
    style_card(ws_dash, "D", "E", 5, 6, "STOCKS CURRENT VALUE", "='📈 Open Holdings'!I18", CURRENCY_FORMAT)
    style_card(ws_dash, "F", "G", 5, 6, "UNREALIZED GAIN / LOSS", "='📈 Open Holdings'!J18", CURRENCY_FORMAT)
    style_card(ws_dash, "H", "I", 5, 6, "UNREALIZED RETURN (%)", "='📈 Open Holdings'!K18", PERCENT_FORMAT)

    # KPI Row 2: Fixed Income / Bonds & Monthly Cash Flow (Row 8 & 9)
    style_card(ws_dash, "B", "C", 8, 9, "BONDS INVESTED (COST)", "='🏛️ Bonds'!F7", CURRENCY_FORMAT, is_bond=True)
    style_card(ws_dash, "D", "E", 8, 9, "MONTHLY BOND INTEREST", "='🏛️ Bonds'!J7", CURRENCY_FORMAT, is_bond=True)
    style_card(ws_dash, "F", "G", 8, 9, "TOTAL COMBINED CAPITAL", "=B6+B9", CURRENCY_FORMAT)
    style_card(ws_dash, "H", "I", 8, 9, "EST. ANNUAL PASSIVE INCOME", "='🏛️ Bonds'!K7+'💵 Dividends'!F10", CURRENCY_FORMAT)

    # KPI Row 3: Trading Profits, Dividends & Groww Cash (Row 11 & 12)
    style_card(ws_dash, "B", "C", 11, 12, "REALIZED PROFIT (CLOSED TRADES)", "='💰 Closed Trades'!N17", CURRENCY_FORMAT)
    style_card(ws_dash, "D", "E", 11, 12, "TOTAL DIVIDENDS EARNED", "='💵 Dividends'!F10", CURRENCY_FORMAT)
    style_card(ws_dash, "F", "G", 11, 12, "INTRADAY NET P&L", "='⚡ Intraday'!D13", CURRENCY_FORMAT)
    style_card(ws_dash, "H", "I", 11, 12, "TOTAL NET PROFIT (ALL-TIME)", "=B12+D12+F12", CURRENCY_FORMAT)

    # KPI Row 4: Key Ratios & Broker Wallet (Row 14 & 15)
    style_card(ws_dash, "B", "C", 14, 15, "TOTAL ALL-TIME ROI (%)", "=IF('💰 Closed Trades'!H17+'📈 Open Holdings'!G18>0, H12/('💰 Closed Trades'!H17+'📈 Open Holdings'!G18), 0)", PERCENT_FORMAT)
    style_card(ws_dash, "D", "E", 14, 15, "ACTIVE STOCK POSITIONS", "=COUNTA('📈 Open Holdings'!B5:B17)", "0")
    style_card(ws_dash, "F", "G", 14, 15, "CLOSED WINNING TRADES", "=COUNTIF('💰 Closed Trades'!N5:N16, \">0\")", "0")
    style_card(ws_dash, "H", "I", 14, 15, "GROWW WALLET BALANCE", "='🏦 Groww Ledger'!F85", CURRENCY_FORMAT)

    # Section 1: Portfolio Structure & Performance Highlights (Row 18)
    ws_dash["B18"] = "Portfolio Segment Performance Breakdown"
    ws_dash["B18"].font = font_section

    cat_headers = ["Asset / Trading Segment", "Positions / Trades", "Capital Deployed", "Net Profit / Gain", "Win Rate / ROI"]
    for i, h in enumerate(cat_headers):
        col = get_column_letter(2 + i)
        cell = f"{col}20"
        ws_dash[cell] = h
        ws_dash[cell].font = font_header
        ws_dash[cell].fill = fill_header
        ws_dash[cell].alignment = align_center
        ws_dash[cell].border = thin_border

    segments = [
        ("Long-Term Equities (Open)", "=COUNTA('📈 Open Holdings'!B5:B17)", "='📈 Open Holdings'!G18", "='📈 Open Holdings'!J18", "='📈 Open Holdings'!K18"),
        ("Corporate Bonds / NCDs", "=COUNTA('🏛️ Bonds'!B7:B7)", "='🏛️ Bonds'!F7", "='🏛️ Bonds'!L7", "12.00% p.a. (Monthly)"),
        ("Swing Trades (Completed)", "=COUNTA('💰 Closed Trades'!B5:B8)", "=SUM('💰 Closed Trades'!H5:H8)", "=SUM('💰 Closed Trades'!N5:N8)", "=IF(D23>0, E23/D23, 0)"),
        ("IPO Listings (Completed)", "=COUNTA('💰 Closed Trades'!B9:B16)", "=SUM('💰 Closed Trades'!H9:H16)", "=SUM('💰 Closed Trades'!N9:N16)", "=IF(D24>0, E24/D24, 0)"),
        ("Intraday Trading", "=COUNTA('⚡ Intraday'!B5:B12)", "₹0.00", "='⚡ Intraday'!D13", "1 / 8 (12.5% Win)"),
        ("Dividend Passive Income", "=SUM('💵 Dividends'!C7:C9)", "N/A", "='💵 Dividends'!F10", "N/A")
    ]

    for idx, (seg_name, count_f, cap_f, pnl_f, roi_f) in enumerate(segments, start=21):
        ws_dash[f"B{idx}"] = seg_name
        ws_dash[f"B{idx}"].font = font_body
        ws_dash[f"B{idx}"].border = thin_border

        ws_dash[f"C{idx}"] = count_f
        ws_dash[f"C{idx}"].font = font_body
        ws_dash[f"C{idx}"].alignment = align_center
        ws_dash[f"C{idx}"].border = thin_border

        ws_dash[f"D{idx}"] = cap_f
        ws_dash[f"D{idx}"].font = font_body
        ws_dash[f"D{idx}"].alignment = align_right
        if cap_f not in ["N/A", "₹0.00"]:
            ws_dash[f"D{idx}"].number_format = CURRENCY_FORMAT
        ws_dash[f"D{idx}"].border = thin_border

        ws_dash[f"E{idx}"] = pnl_f
        ws_dash[f"E{idx}"].font = font_bold
        ws_dash[f"E{idx}"].alignment = align_right
        ws_dash[f"E{idx}"].number_format = CURRENCY_FORMAT
        ws_dash[f"E{idx}"].border = thin_border

        ws_dash[f"F{idx}"] = roi_f
        ws_dash[f"F{idx}"].font = font_bold
        ws_dash[f"F{idx}"].alignment = align_right
        if str(roi_f).startswith("="):
            ws_dash[f"F{idx}"].number_format = PERCENT_FORMAT
        ws_dash[f"F{idx}"].border = thin_border

    # Sector Allocation Table (Row 29) - Calculated from Cost Price!
    ws_dash["B29"] = "Sector Allocation (Calculated from Cost Price / Invested Capital)"
    ws_dash["B29"].font = font_section

    sec_headers = ["Sector", "Holdings", "Total Invested (Cost)", "Current Value", "Cost Allocation %", "Market Allocation %"]
    for i, h in enumerate(sec_headers):
        col = get_column_letter(2 + i)
        cell = f"{col}31"
        ws_dash[cell] = h
        ws_dash[cell].font = font_header
        ws_dash[cell].fill = fill_subheader
        ws_dash[cell].alignment = align_center
        ws_dash[cell].border = thin_border

    user_sectors = [
        "Metals & Mining", "Telecom / Networking", "Financial Services & NBFC",
        "Life Insurance", "Apparel & Retail", "IT Services & Software",
        "Renewable Energy", "Automotive & Ancillary"
    ]

    for idx, sec in enumerate(user_sectors, start=32):
        ws_dash[f"B{idx}"] = sec
        ws_dash[f"B{idx}"].font = font_body
        ws_dash[f"B{idx}"].border = thin_border

        ws_dash[f"C{idx}"] = f"=COUNTIF('📈 Open Holdings'!C$5:C$17, B{idx})"
        ws_dash[f"C{idx}"].font = font_body
        ws_dash[f"C{idx}"].alignment = align_center
        ws_dash[f"C{idx}"].border = thin_border

        ws_dash[f"D{idx}"] = f"=SUMIF('📈 Open Holdings'!C$5:C$17, B{idx}, '📈 Open Holdings'!G$5:G$17)"
        ws_dash[f"D{idx}"].font = font_body
        ws_dash[f"D{idx}"].number_format = CURRENCY_FORMAT
        ws_dash[f"D{idx}"].border = thin_border

        ws_dash[f"E{idx}"] = f"=SUMIF('📈 Open Holdings'!C$5:C$17, B{idx}, '📈 Open Holdings'!I$5:I$17)"
        ws_dash[f"E{idx}"].font = font_body
        ws_dash[f"E{idx}"].number_format = CURRENCY_FORMAT
        ws_dash[f"E{idx}"].border = thin_border

        # Cost Allocation % = Sector Cost / Total Stocks Cost ($B$6)
        ws_dash[f"F{idx}"] = f"=IF($B$6>0, D{idx}/$B$6, 0)"
        ws_dash[f"F{idx}"].font = font_bold
        ws_dash[f"F{idx}"].number_format = PERCENT_FORMAT
        ws_dash[f"F{idx}"].border = thin_border

        # Market Allocation % = Sector Value / Total Stocks Value ($D$6)
        ws_dash[f"G{idx}"] = f"=IF($D$6>0, E{idx}/$D$6, 0)"
        ws_dash[f"G{idx}"].font = font_body
        ws_dash[f"G{idx}"].number_format = PERCENT_FORMAT
        ws_dash[f"G{idx}"].border = thin_border

    tot_s_row = 32 + len(user_sectors)
    ws_dash[f"B{tot_s_row}"] = "TOTAL"
    ws_dash[f"B{tot_s_row}"].font = font_bold
    ws_dash[f"B{tot_s_row}"].border = total_border

    ws_dash[f"C{tot_s_row}"] = f"=SUM(C32:C{tot_s_row-1})"
    ws_dash[f"C{tot_s_row}"].font = font_bold
    ws_dash[f"C{tot_s_row}"].alignment = align_center
    ws_dash[f"C{tot_s_row}"].border = total_border

    ws_dash[f"D{tot_s_row}"] = f"=SUM(D32:D{tot_s_row-1})"
    ws_dash[f"D{tot_s_row}"].font = font_bold
    ws_dash[f"D{tot_s_row}"].number_format = CURRENCY_FORMAT
    ws_dash[f"D{tot_s_row}"].border = total_border

    ws_dash[f"E{tot_s_row}"] = f"=SUM(E32:E{tot_s_row-1})"
    ws_dash[f"E{tot_s_row}"].font = font_bold
    ws_dash[f"E{tot_s_row}"].number_format = CURRENCY_FORMAT
    ws_dash[f"E{tot_s_row}"].border = total_border

    ws_dash[f"F{tot_s_row}"] = f"=SUM(F32:F{tot_s_row-1})"
    ws_dash[f"F{tot_s_row}"].font = font_bold
    ws_dash[f"F{tot_s_row}"].number_format = PERCENT_FORMAT
    ws_dash[f"F{tot_s_row}"].border = total_border

    ws_dash[f"G{tot_s_row}"] = f"=SUM(G32:G{tot_s_row-1})"
    ws_dash[f"G{tot_s_row}"].font = font_bold
    ws_dash[f"G{tot_s_row}"].number_format = PERCENT_FORMAT
    ws_dash[f"G{tot_s_row}"].border = total_border

    # Quick Guide side card
    ws_dash["I18"] = "💡 Portfolio & Groww Quick Guide"
    ws_dash["I18"].font = font_section

    quick_steps = [
        ("1. Primary Broker: Groww", "All trade records, Groww DP charges (₹16.50/₹33.00), and cash ledger are pre-configured for Groww."),
        ("2. Cost-Based Weights", "Portfolio weights and sector allocations are strictly calculated from Cost Basis (Total Capital Deployed)."),
        ("3. New Bond Sheet", "Check the '🏛️ Bonds' tab for Indel Money Pvt Ltd 2 NCD bonds with monthly interest tracking till Aug 2029."),
        ("4. Real-Time Stock Quotes", "Enter CMP in '📈 Open Holdings' (Col H) or connect live NSE formulas to see instant P&L updates."),
        ("5. Cash Reconciliation", "All Bank deposits (B to G) & withdrawals (G to B) compute your running Groww trading wallet balance."),
        ("6. 100% Closed Win Rate", "12 of 12 closed swing trades & IPO flips were profitable (+₹20,822.95 net profit).")
    ]

    for i, (stp, desc) in enumerate(quick_steps, start=20):
        ws_dash[f"I{i}"] = stp
        ws_dash[f"I{i}"].font = font_bold
        ws_dash[f"I{i}"].border = thin_border
        ws_dash[f"I{i}"].fill = fill_card

        ws_dash[f"J{i}"] = desc
        ws_dash[f"J{i}"].font = font_body
        ws_dash[f"J{i}"].border = thin_border

    # =============================================================
    # 2. TAB: 📈 Open Holdings (Active Portfolio)
    # =============================================================
    ws_hold = wb.create_sheet(title="📈 Open Holdings")
    ws_hold.views.sheetView[0].showGridLines = True
    ws_hold.freeze_panes = "C5"

    ws_hold["A2"] = "ACTIVE STOCK HOLDINGS & REAL-TIME PORTFOLIO TRACKER"
    ws_hold["A2"].font = font_title
    ws_hold["A3"] = "Track cost basis, live CMP, unrealized profit/loss, dividend yield, and cost-weighted allocation for current open holdings."
    ws_hold["A3"].font = font_subtitle

    hold_headers = [
        ("S.No.", align_center),
        ("Company Name", align_left),
        ("Sector", align_left),
        ("Total Shares", align_right),
        ("Avg Buy Price", align_right),
        ("Brokerage & Charges", align_right),
        ("Total Price Paid (Cost)", align_right),
        ("Current Price (CMP)", align_right),
        ("Current Value", align_right),
        ("Unrealized P&L (₹)", align_right),
        ("Unrealized Return (%)", align_right),
        ("Dividends Earned (₹)", align_right),
        ("Net Return + Div (₹)", align_right),
        ("Portfolio Weight (% by Cost)", align_right),
        ("Target Price (₹)", align_right),
        ("Holding Category", align_left),
        ("Notes & Tranche Summary", align_left)
    ]

    for col_idx, (h_text, h_align) in enumerate(hold_headers, start=1):
        col_letter = get_column_letter(col_idx)
        cell = f"{col_letter}4"
        ws_hold[cell] = h_text
        ws_hold[cell].font = font_header
        ws_hold[cell].fill = fill_header
        ws_hold[cell].alignment = h_align
        ws_hold[cell].border = thin_border

    open_holdings_data = [
        (1, "SAIL", "Metals & Mining", 1, 124.00, 2.36, 126.36, 128.50, 3.95, 150.00, "Core / Long Term", "Bought 2024-11-07 on Groww"),
        (2, "HFCL", "Telecom / Networking", 1, 126.41, 2.36, 128.77, 132.00, 0.30, 160.00, "Core / Long Term", "Bought 2024-11-18 on Groww"),
        (3, "Tata Steel", "Metals & Mining", 2, 141.23, 2.87, 285.33, 148.50, 15.20, 175.00, "Core / Long Term", "Bought 2024-11-19 on Groww"),
        (4, "Mahindra Finance", "Financial Services & NBFC", 10, 270.00, 9.11, 2709.11, 278.00, 0.00, 320.00, "Swing Trade", "Tranche 2 bought 2026-11-04 (Tranche 1 exited with profit)"),
        (5, "NALCO", "Metals & Mining", 13, 172.76, 7.29, 2253.23, 235.00, 256.50, 260.00, "Core / High Dividend", "Tranche 1: 2 sh @ 240 (2024-11-19); Tranche 2: 11 sh @ 160.54 (2025-04-04)"),
        (6, "LIC", "Life Insurance", 20, 403.07, 14.47, 8075.82, 925.00, 128.00, 1100.00, "Core / Long Term", "Tranche 1: 2 sh @ 488.68; Tranche 2: 6 sh @ 384.78; Tranche 3: 12 sh @ 397.50"),
        (7, "RedTape", "Apparel & Retail", 6, 144.95, 5.82, 875.52, 780.00, 13.50, 950.00, "Growth", "Bought 2025-04-16 on Groww"),
        (8, "Wipro", "IT Services & Software", 5, 236.50, 3.41, 1185.91, 560.00, 65.00, 620.00, "Core / Dividend", "Bought 2025-04-23 on Groww"),
        (9, "IREDA (Ind Renewable)", "Renewable Energy", 5, 167.66, 3.38, 841.68, 215.00, 6.75, 260.00, "Growth", "Bought 2025-04-25 on Groww"),
        (10, "Tejas Networks", "Telecom / Networking", 5, 686.40, 11.39, 3443.39, 1240.00, 5.00, 1450.00, "Growth / 5G", "Tranche 1: 2 sh @ 736.50; Tranche 2: 3 sh @ 653.00"),
        (11, "Tata Technology", "IT Services & Software", 4, 756.55, 6.68, 3032.88, 890.00, 93.60, 1100.00, "Growth", "Bought 2025-06-06 on Groww"),
        (12, "HCL Tech", "IT Services & Software", 2, 1561.55, 9.04, 3132.14, 1840.00, 168.00, 2050.00, "Core / Dividend", "Bought 2025-07-16 on Groww"),
        (13, "Hero Motors", "Automotive & Ancillary", 50, 116.38, 13.78, 5832.83, 125.00, 0.00, 150.00, "Value / Auto", "Bought 2026-09-24 on Groww")
    ]

    for idx, row_data in enumerate(open_holdings_data, start=5):
        sno, name, sector, shares, avg_buy, charges, cost_basis, cmp, div_get, target, cat, notes = row_data

        ws_hold[f"A{idx}"] = sno
        ws_hold[f"A{idx}"].alignment = align_center

        ws_hold[f"B{idx}"] = name
        ws_hold[f"C{idx}"] = sector

        ws_hold[f"D{idx}"] = shares
        ws_hold[f"D{idx}"].number_format = NUMBER_FORMAT

        ws_hold[f"E{idx}"] = avg_buy
        ws_hold[f"E{idx}"].number_format = CURRENCY_FORMAT

        ws_hold[f"F{idx}"] = charges
        ws_hold[f"F{idx}"].number_format = CURRENCY_FORMAT

        # Cost Basis = Total Price Paid
        ws_hold[f"G{idx}"] = cost_basis
        ws_hold[f"G{idx}"].number_format = CURRENCY_FORMAT

        # CMP (Current Market Price)
        ws_hold[f"H{idx}"] = cmp
        ws_hold[f"H{idx}"].number_format = CURRENCY_FORMAT

        # Current Value = Shares * CMP
        ws_hold[f"I{idx}"] = f"=D{idx}*H{idx}"
        ws_hold[f"I{idx}"].number_format = CURRENCY_FORMAT

        # Unrealized P&L = Current Value - Cost Basis
        ws_hold[f"J{idx}"] = f"=I{idx}-G{idx}"
        ws_hold[f"J{idx}"].number_format = CURRENCY_FORMAT

        # Unrealized Return % = P&L / Cost Basis
        ws_hold[f"K{idx}"] = f"=IF(G{idx}>0, J{idx}/G{idx}, 0)"
        ws_hold[f"K{idx}"].number_format = PERCENT_FORMAT

        # Dividends Earned
        ws_hold[f"L{idx}"] = div_get
        ws_hold[f"L{idx}"].number_format = CURRENCY_FORMAT

        # Net Return + Div = P&L + Div
        ws_hold[f"M{idx}"] = f"=J{idx}+L{idx}"
        ws_hold[f"M{idx}"].number_format = CURRENCY_FORMAT

        # Portfolio Weight (% by Cost Basis) = Cost Basis / Total Cost Basis ($G$18)
        ws_hold[f"N{idx}"] = f"=IF($G$18>0, G{idx}/$G$18, 0)"
        ws_hold[f"N{idx}"].number_format = PERCENT_FORMAT

        # Target Price
        ws_hold[f"O{idx}"] = target
        ws_hold[f"O{idx}"].number_format = CURRENCY_FORMAT

        ws_hold[f"P{idx}"] = cat
        ws_hold[f"Q{idx}"] = notes

        for c in range(1, len(hold_headers) + 1):
            col_letter = get_column_letter(c)
            cell = ws_hold[f"{col_letter}{idx}"]
            cell.font = font_body
            cell.border = thin_border
            if idx % 2 == 0:
                cell.fill = fill_zebra

    # Total Row for Open Holdings
    tot_h_row = 18
    ws_hold[f"A{tot_h_row}"] = "TOTAL"
    ws_hold[f"A{tot_h_row}"].font = font_bold
    ws_hold[f"A{tot_h_row}"].border = total_border

    for c in range(2, 4):
        col_letter = get_column_letter(c)
        ws_hold[f"{col_letter}{tot_h_row}"].border = total_border

    ws_hold[f"D{tot_h_row}"] = f"=SUM(D5:D17)"
    ws_hold[f"D{tot_h_row}"].font = font_bold
    ws_hold[f"D{tot_h_row}"].number_format = NUMBER_FORMAT
    ws_hold[f"D{tot_h_row}"].border = total_border

    ws_hold[f"E{tot_h_row}"].border = total_border

    ws_hold[f"F{tot_h_row}"] = f"=SUM(F5:F17)"
    ws_hold[f"F{tot_h_row}"].font = font_bold
    ws_hold[f"F{tot_h_row}"].number_format = CURRENCY_FORMAT
    ws_hold[f"F{tot_h_row}"].border = total_border

    # Total Cost Basis = 31,922.97
    ws_hold[f"G{tot_h_row}"] = f"=SUM(G5:G17)"
    ws_hold[f"G{tot_h_row}"].font = font_bold
    ws_hold[f"G{tot_h_row}"].number_format = CURRENCY_FORMAT
    ws_hold[f"G{tot_h_row}"].border = total_border

    ws_hold[f"H{tot_h_row}"].border = total_border

    # Total Current Value = 53,137.50
    ws_hold[f"I{tot_h_row}"] = f"=SUM(I5:I17)"
    ws_hold[f"I{tot_h_row}"].font = font_bold
    ws_hold[f"I{tot_h_row}"].number_format = CURRENCY_FORMAT
    ws_hold[f"I{tot_h_row}"].border = total_border

    # Total Unrealized P&L = 21,214.53
    ws_hold[f"J{tot_h_row}"] = f"=I{tot_h_row}-G{tot_h_row}"
    ws_hold[f"J{tot_h_row}"].font = font_bold
    ws_hold[f"J{tot_h_row}"].number_format = CURRENCY_FORMAT
    ws_hold[f"J{tot_h_row}"].border = total_border

    # Total Return % = 66.46%
    ws_hold[f"K{tot_h_row}"] = f"=IF(G{tot_h_row}>0, J{tot_h_row}/G{tot_h_row}, 0)"
    ws_hold[f"K{tot_h_row}"].font = font_bold
    ws_hold[f"K{tot_h_row}"].number_format = PERCENT_FORMAT
    ws_hold[f"K{tot_h_row}"].border = total_border

    # Total Dividends on Open Positions = 755.80
    ws_hold[f"L{tot_h_row}"] = f"=SUM(L5:L17)"
    ws_hold[f"L{tot_h_row}"].font = font_bold
    ws_hold[f"L{tot_h_row}"].number_format = CURRENCY_FORMAT
    ws_hold[f"L{tot_h_row}"].border = total_border

    # Net Return + Div
    ws_hold[f"M{tot_h_row}"] = f"=J{tot_h_row}+L{tot_h_row}"
    ws_hold[f"M{tot_h_row}"].font = font_bold
    ws_hold[f"M{tot_h_row}"].number_format = CURRENCY_FORMAT
    ws_hold[f"M{tot_h_row}"].border = total_border

    # Total Portfolio Weight % = 100.00%
    ws_hold[f"N{tot_h_row}"] = f"=SUM(N5:N17)"
    ws_hold[f"N{tot_h_row}"].font = font_bold
    ws_hold[f"N{tot_h_row}"].number_format = PERCENT_FORMAT
    ws_hold[f"N{tot_h_row}"].border = total_border

    for c in range(15, len(hold_headers) + 1):
        col_letter = get_column_letter(c)
        ws_hold[f"{col_letter}{tot_h_row}"].border = total_border

    # Multi-Tranche Breakdown Section below Open Holdings
    ws_hold["B21"] = "Multi-Tranche Purchase Detail (Audit Log)"
    ws_hold["B21"].font = font_section

    tranche_headers = ["Stock Name", "Tranche Date", "Tranche Qty", "Buy Price / Share", "Gross Share Amt", "Brokerage & Charges", "Net Cash Paid", "Current Status"]
    for i, th in enumerate(tranche_headers, start=2):
        col = get_column_letter(i)
        ws_hold[f"{col}23"] = th
        ws_hold[f"{col}23"].font = font_header
        ws_hold[f"{col}23"].fill = fill_subheader
        ws_hold[f"{col}23"].alignment = align_center
        ws_hold[f"{col}23"].border = thin_border

    tranche_data = [
        ("NALCO", "2024-11-19", 2, 240.00, 480.00, 2.87, 482.87, "Held (Tranche 1)"),
        ("NALCO", "2025-04-04", 11, 160.54, 1765.94, 4.42, 1770.36, "Held (Tranche 2)"),
        ("LIC", "2024-11-29", 2, 488.68, 977.36, 3.40, 980.76, "Held (Tranche 1)"),
        ("LIC", "2025-03-07", 6, 384.78, 2308.68, 4.81, 2313.49, "Held (Tranche 2)"),
        ("LIC", "2026-08-04", 12, 397.50, 4770.00, 11.57, 4781.57, "Held (Tranche 3)"),
        ("Tejas Networks", "2025-04-29", 2, 736.50, 1473.00, 3.41, 1476.41, "Held (Tranche 1)"),
        ("Tejas Networks", "2025-07-15", 3, 653.00, 1959.00, 7.98, 1966.98, "Held (Tranche 2)"),
        ("Mahindra Finance", "2025-07-11", 10, 265.50, 2655.00, 9.00, 2664.00, "Exited / Sold on 2025-10-15"),
        ("Mahindra Finance", "2026-11-04", 10, 270.00, 2700.00, 9.11, 2709.11, "Held (Tranche 2 Re-entry)")
    ]

    for idx, (t_name, t_date, t_qty, t_price, t_amt, t_chg, t_net, t_stat) in enumerate(tranche_data, start=24):
        ws_hold[f"B{idx}"] = t_name
        ws_hold[f"B{idx}"].font = font_body
        ws_hold[f"B{idx}"].border = thin_border

        ws_hold[f"C{idx}"] = t_date
        ws_hold[f"C{idx}"].font = font_body
        ws_hold[f"C{idx}"].alignment = align_center
        ws_hold[f"C{idx}"].border = thin_border

        ws_hold[f"D{idx}"] = t_qty
        ws_hold[f"D{idx}"].font = font_body
        ws_hold[f"D{idx}"].alignment = align_right
        ws_hold[f"D{idx}"].number_format = NUMBER_FORMAT
        ws_hold[f"D{idx}"].border = thin_border

        ws_hold[f"E{idx}"] = t_price
        ws_hold[f"E{idx}"].font = font_body
        ws_hold[f"E{idx}"].alignment = align_right
        ws_hold[f"E{idx}"].number_format = CURRENCY_FORMAT
        ws_hold[f"E{idx}"].border = thin_border

        ws_hold[f"F{idx}"] = t_amt
        ws_hold[f"F{idx}"].font = font_body
        ws_hold[f"F{idx}"].alignment = align_right
        ws_hold[f"F{idx}"].number_format = CURRENCY_FORMAT
        ws_hold[f"F{idx}"].border = thin_border

        ws_hold[f"G{idx}"] = t_chg
        ws_hold[f"G{idx}"].font = font_body
        ws_hold[f"G{idx}"].alignment = align_right
        ws_hold[f"G{idx}"].number_format = CURRENCY_FORMAT
        ws_hold[f"G{idx}"].border = thin_border

        ws_hold[f"H{idx}"] = t_net
        ws_hold[f"H{idx}"].font = font_bold
        ws_hold[f"H{idx}"].alignment = align_right
        ws_hold[f"H{idx}"].number_format = CURRENCY_FORMAT
        ws_hold[f"H{idx}"].border = thin_border

        ws_hold[f"I{idx}"] = t_stat
        ws_hold[f"I{idx}"].font = font_body
        ws_hold[f"I{idx}"].border = thin_border

    # =============================================================
    # 3. TAB: 🏛️ Bonds & Fixed Income (NEW SHEET!)
    # =============================================================
    ws_bonds = wb.create_sheet(title="🏛️ Bonds")
    ws_bonds.views.sheetView[0].showGridLines = True
    ws_bonds.freeze_panes = "C6"

    ws_bonds["A2"] = "CORPORATE BONDS & FIXED INCOME PORTFOLIO"
    ws_bonds["A2"].font = font_title
    ws_bonds["A3"] = "Track corporate bonds, monthly interest cash flows, maturity dates, and passive fixed income yield"
    ws_bonds["A3"].font = font_subtitle

    # Bonds Summary Card (Row 4 & 5)
    style_card(ws_bonds, "B", "C", 4, 5, "TOTAL BONDS INVESTED", "='🏛️ Bonds'!F7", CURRENCY_FORMAT, is_bond=True)
    style_card(ws_bonds, "D", "E", 4, 5, "MONTHLY INTEREST CASH FLOW", "='🏛️ Bonds'!J7", CURRENCY_FORMAT, is_bond=True)
    style_card(ws_bonds, "F", "G", 4, 5, "ANNUAL INTEREST INCOME", "='🏛️ Bonds'!K7", CURRENCY_FORMAT, is_bond=True)
    style_card(ws_bonds, "H", "I", 4, 5, "INTEREST TILL AUG 2029", "='🏛️ Bonds'!L7", CURRENCY_FORMAT, is_bond=True)

    # Master Bond Holdings Table
    bond_headers = [
        ("Bond ID", align_center),
        ("Issuer / Company Name", align_left),
        ("Security Type / Series", align_left),
        ("Units / Qty", align_right),
        ("Face Value (₹)", align_right),
        ("Total Invested (Cost ₹)", align_right),
        ("Coupon Rate (% p.a.)", align_right),
        ("Payout Frequency", align_center),
        ("Interest Due Day", align_center),
        ("Monthly Interest (₹)", align_right),
        ("Annual Interest (₹)", align_right),
        ("Est. Total Interest (₹)", align_right),
        ("Purchase Date", align_center),
        ("Maturity Date", align_center),
        ("Rating / Safety", align_center),
        ("Status", align_center)
    ]

    for col_idx, (h_text, h_align) in enumerate(bond_headers, start=1):
        col_letter = get_column_letter(col_idx)
        cell = f"{col_letter}6"
        ws_bonds[cell] = h_text
        ws_bonds[cell].font = font_header
        ws_bonds[cell].fill = fill_bond_header
        ws_bonds[cell].alignment = h_align
        ws_bonds[cell].border = thin_border

    # Sample for Indel Money Pvt Ltd: 2 bonds, interest on 1st of every month till 2029 Aug
    # Face Value: ₹10,000 per bond (Total = ₹20,000) or ₹1,000 per bond (Total = ₹2,000)
    # Using Face Value = ₹10,000 per bond -> Total Invested = ₹20,000. Coupon = 12.00% p.a.
    # Monthly interest = ₹20,000 * 12% / 12 = ₹200.00 on 1st of every month!
    # Tenure from 2024-09-01 to 2029-08-01 = 60 months = 60 * 200 = ₹12,000 total interest!
    bond_row = 7
    ws_bonds[f"A{bond_row}"] = "BND-01"
    ws_bonds[f"A{bond_row}"].alignment = align_center

    ws_bonds[f"B{bond_row}"] = "Indel Money Pvt. Ltd."
    ws_bonds[f"C{bond_row}"] = "Secured NCD (Corporate Bond)"

    ws_bonds[f"D{bond_row}"] = 2
    ws_bonds[f"D{bond_row}"].number_format = NUMBER_FORMAT

    ws_bonds[f"E{bond_row}"] = 10000.00
    ws_bonds[f"E{bond_row}"].number_format = CURRENCY_FORMAT

    # Total Invested = Qty * Face Value
    ws_bonds[f"F{bond_row}"] = f"=D{bond_row}*E{bond_row}"
    ws_bonds[f"F{bond_row}"].number_format = CURRENCY_FORMAT
    ws_bonds[f"F{bond_row}"].font = font_bold

    # Coupon Rate = 12.00%
    ws_bonds[f"G{bond_row}"] = 0.1200
    ws_bonds[f"G{bond_row}"].number_format = PERCENT_FORMAT

    ws_bonds[f"H{bond_row}"] = "Monthly"
    ws_bonds[f"H{bond_row}"].alignment = align_center

    ws_bonds[f"I{bond_row}"] = "1st of Every Month"
    ws_bonds[f"I{bond_row}"].alignment = align_center

    # Monthly Interest = Total Invested * Coupon / 12
    ws_bonds[f"J{bond_row}"] = f"=(F{bond_row}*G{bond_row})/12"
    ws_bonds[f"J{bond_row}"].number_format = CURRENCY_FORMAT
    ws_bonds[f"J{bond_row}"].font = font_bold

    # Annual Interest = Monthly Interest * 12
    ws_bonds[f"K{bond_row}"] = f"=J{bond_row}*12"
    ws_bonds[f"K{bond_row}"].number_format = CURRENCY_FORMAT

    # Est. Total Interest till Aug 2029 (60 monthly payouts)
    ws_bonds[f"L{bond_row}"] = f"=J{bond_row}*60"
    ws_bonds[f"L{bond_row}"].number_format = CURRENCY_FORMAT
    ws_bonds[f"L{bond_row}"].font = font_bold

    ws_bonds[f"M{bond_row}"] = "2024-08-01"
    ws_bonds[f"M{bond_row}"].alignment = align_center

    ws_bonds[f"N{bond_row}"] = "2029-08-01"
    ws_bonds[f"N{bond_row}"].alignment = align_center

    ws_bonds[f"O{bond_row}"] = "CRISIL BBB+ / Secured"
    ws_bonds[f"O{bond_row}"].alignment = align_center

    ws_bonds[f"P{bond_row}"] = "ACTIVE"
    ws_bonds[f"P{bond_row}"].alignment = align_center

    for c in range(1, len(bond_headers) + 1):
        col_letter = get_column_letter(c)
        cell = ws_bonds[f"{col_letter}{bond_row}"]
        cell.font = font_body
        cell.border = thin_border
        cell.fill = fill_zebra_bond

    # Section 2: Month-by-Month Interest Payout Calendar (Schedule till Aug 2029)
    ws_bonds["B10"] = "📅 Monthly Interest Payout Schedule (1st of Every Month till August 2029)"
    ws_bonds["B10"].font = font_section_bond

    sched_headers = [
        ("Payout Month #", align_center),
        ("Payout Due Date", align_center),
        ("Bond Issuer", align_left),
        ("Gross Interest (₹)", align_right),
        ("TDS / Tax (₹)", align_right),
        ("Net Bank Credit (₹)", align_right),
        ("Payout Status", align_center),
        ("Broker / Depository", align_center),
        ("Remarks", align_left)
    ]

    for i, (sh_text, sh_align) in enumerate(sched_headers, start=2):
        col = get_column_letter(i)
        ws_bonds[f"{col}12"] = sh_text
        ws_bonds[f"{col}12"].font = font_header
        ws_bonds[f"{col}12"].fill = fill_bond_sub
        ws_bonds[f"{col}12"].alignment = sh_align
        ws_bonds[f"{col}12"].border = thin_border

    # Generate sample payout schedule from 2024-09-01 through 2029-08-01 (60 monthly payments!)
    current_year = 2024
    current_month = 9
    end_year = 2029
    end_month = 8

    sched_row = 13
    month_count = 1
    while True:
        p_date = f"{current_year}-{current_month:02d}-01"
        # Determine status: before Nov 2026 -> Received, after -> Upcoming
        if (current_year < 2026) or (current_year == 2026 and current_month <= 11):
            stat = "✅ Received"
        else:
            stat = "⏳ Upcoming"

        ws_bonds[f"B{sched_row}"] = f"Month {month_count}"
        ws_bonds[f"B{sched_row}"].alignment = align_center

        ws_bonds[f"C{sched_row}"] = p_date
        ws_bonds[f"C{sched_row}"].alignment = align_center

        ws_bonds[f"D{sched_row}"] = "Indel Money Pvt. Ltd."

        # Formula referencing master monthly interest J7
        ws_bonds[f"E{sched_row}"] = "='🏛️ Bonds'!$J$7"
        ws_bonds[f"E{sched_row}"].number_format = CURRENCY_FORMAT

        ws_bonds[f"F{sched_row}"] = 0.00
        ws_bonds[f"F{sched_row}"].number_format = CURRENCY_FORMAT

        ws_bonds[f"G{sched_row}"] = f"=E{sched_row}-F{sched_row}"
        ws_bonds[f"G{sched_row}"].number_format = CURRENCY_FORMAT
        ws_bonds[f"G{sched_row}"].font = font_bold

        ws_bonds[f"H{sched_row}"] = stat
        ws_bonds[f"H{sched_row}"].alignment = align_center

        ws_bonds[f"I{sched_row}"] = "Groww / Bank"
        ws_bonds[f"I{sched_row}"].alignment = align_center

        if current_year == 2029 and current_month == 8:
            ws_bonds[f"J{sched_row}"] = "Final Coupon + Principal Repayment (Maturity)"
        else:
            ws_bonds[f"J{sched_row}"] = "Monthly interest credit"

        for c in range(2, 11):
            col_letter = get_column_letter(c)
            cell = ws_bonds[f"{col_letter}{sched_row}"]
            cell.font = font_body
            cell.border = thin_border
            if sched_row % 2 == 0:
                cell.fill = fill_zebra

        if current_year == end_year and current_month == end_month:
            break

        current_month += 1
        if current_month > 12:
            current_month = 1
            current_year += 1
        sched_row += 1
        month_count += 1

    tot_b_row = sched_row + 1
    ws_bonds[f"B{tot_b_row}"] = "TOTAL"
    ws_bonds[f"B{tot_b_row}"].font = font_bold
    ws_bonds[f"B{tot_b_row}"].border = total_border
    ws_bonds[f"C{tot_b_row}"].border = total_border
    ws_bonds[f"D{tot_b_row}"].border = total_border

    ws_bonds[f"E{tot_b_row}"] = f"=SUM(E13:E{sched_row})"
    ws_bonds[f"E{tot_b_row}"].font = font_bold
    ws_bonds[f"E{tot_b_row}"].number_format = CURRENCY_FORMAT
    ws_bonds[f"E{tot_b_row}"].border = total_border

    ws_bonds[f"F{tot_b_row}"] = f"=SUM(F13:F{sched_row})"
    ws_bonds[f"F{tot_b_row}"].font = font_bold
    ws_bonds[f"F{tot_b_row}"].number_format = CURRENCY_FORMAT
    ws_bonds[f"F{tot_b_row}"].border = total_border

    ws_bonds[f"G{tot_b_row}"] = f"=SUM(G13:G{sched_row})"
    ws_bonds[f"G{tot_b_row}"].font = font_bold
    ws_bonds[f"G{tot_b_row}"].number_format = CURRENCY_FORMAT
    ws_bonds[f"G{tot_b_row}"].border = total_border

    for c in range(8, 11):
        col_letter = get_column_letter(c)
        ws_bonds[f"{col_letter}{tot_b_row}"].border = total_border

    # =============================================================
    # 4. TAB: 💰 Closed Trades (Realized P&L)
    # =============================================================
    ws_closed = wb.create_sheet(title="💰 Closed Trades")
    ws_closed.views.sheetView[0].showGridLines = True
    ws_closed.freeze_panes = "D5"

    ws_closed["A2"] = "REALIZED PROFIT & LOSS (CLOSED POSITIONS & IPO FLIPS)"
    ws_closed["A2"].font = font_title
    ws_closed["A3"] = "Complete audit record of every sold stock and IPO listing with Groww DP charges, net proceeds, and ROI %"
    ws_closed["A3"].font = font_subtitle

    closed_headers = [
        ("Trade ID", align_center),
        ("Stock Name", align_left),
        ("Category", align_center),
        ("Buy Date (DOP)", align_center),
        ("Sell Date (DOS)", align_center),
        ("Holding Days", align_center),
        ("Shares Sold", align_right),
        ("Price Paid (Cost ₹)", align_right),
        ("Sell Price / Share", align_right),
        ("Gross Selling Price", align_right),
        ("Groww DP Charges", align_right),
        ("Brokerage, Tax & Ext", align_right),
        ("Net Price Got (₹)", align_right),
        ("Realized Profit (₹)", align_right),
        ("Dividends (₹)", align_right),
        ("Total Gain + Div (₹)", align_right),
        ("Realized ROI (%)", align_right)
    ]

    for col_idx, (h_text, h_align) in enumerate(closed_headers, start=1):
        col_letter = get_column_letter(col_idx)
        cell = f"{col_letter}4"
        ws_closed[cell] = h_text
        ws_closed[cell].font = font_header
        ws_closed[cell].fill = fill_header
        ws_closed[cell].alignment = h_align
        ws_closed[cell].border = thin_border

    closed_trades_data = [
        ("TRD-01", "IndusInd Bank", "Swing Trade", "2025-03-17", "2025-04-16", 4, 2804.20, 790.45, 3161.80, 21.54, 9.35, 3130.91, 326.71, 0.00),
        ("TRD-02", "HEXT", "Swing Trade", "2025-04-16", "2025-07-03", 3, 1895.80, 889.30, 2667.90, 23.60, 9.00, 2635.30, 739.50, 0.00),
        ("TRD-03", "Mahindra Finance (Tranche 1)", "Swing Trade", "2025-07-11", "2025-10-15", 10, 2664.00, 294.55, 2945.50, 16.50, 16.06, 2912.94, 248.94, 65.00),
        ("TRD-04", "Chennai Petro (CPCL)", "Swing Trade", "2025-08-07", "2025-10-28", 4, 2984.01, 845.05, 3380.20, 16.50, 16.50, 3347.20, 363.19, 20.00),
        ("TRD-05", "Caliber Mining (Tranche 1)", "IPO Flip", "2026-07-23", "2026-07-24", 25, 10600.00, 480.40, 12010.00, 33.00, 43.73, 11933.27, 1333.27, 0.00),
        ("TRD-06", "Caliber Mining (Tranche 2)", "IPO Flip", "2026-07-23", "2026-09-01", 10, 4240.00, 503.10, 5031.00, 16.50, 18.25, 4996.25, 756.25, 0.00),
        ("TRD-07", "Molbio Diagnostics (Tranche 1)", "IPO Flip", "2026-08-14", "2026-08-17", 10, 8070.00, 1040.00, 10400.00, 16.50, 30.16, 10353.34, 2283.34, 0.00),
        ("TRD-08", "Molbio Diagnostics (Tranche 2)", "IPO Flip", "2026-08-14", "2026-08-18", 8, 6456.00, 1089.00, 8712.00, 16.50, 26.49, 8669.01, 2213.01, 0.00),
        ("TRD-09", "Milky Mist (Tranche 1)", "IPO Flip", "2026-08-16", "2026-08-18", 77, 10780.00, 181.46, 13972.42, 33.00, 45.37, 13894.05, 3114.05, 0.00),
        ("TRD-10", "Milky Mist (Tranche 2)", "IPO Flip", "2026-08-16", "2026-09-07", 30, 4200.00, 277.51, 8325.30, 16.50, 25.58, 8283.22, 4083.22, 0.00),
        ("TRD-11", "Karamtara Engg (Tranche 1)", "IPO Flip", "2026-09-16", "2026-09-17", 20, 5080.00, 320.00, 6400.00, 16.50, 21.30, 6362.20, 1282.20, 0.00),
        ("TRD-12", "Karamtara Engg (Tranche 2)", "IPO Flip", "2026-09-16", "2026-09-29", 39, 9906.00, 360.00, 14040.00, 16.50, 38.23, 13985.27, 4079.27, 0.00)
    ]

    for idx, c_trade in enumerate(closed_trades_data, start=5):
        tid, stock, cat, dop, dos, shares, cost_paid, sp_share, sp_gross, dp_chg, oth_chg, price_got, profit, div_get = c_trade

        ws_closed[f"A{idx}"] = tid
        ws_closed[f"A{idx}"].alignment = align_center

        ws_closed[f"B{idx}"] = stock
        ws_closed[f"C{idx}"] = cat
        ws_closed[f"C{idx}"].alignment = align_center

        ws_closed[f"D{idx}"] = dop
        ws_closed[f"D{idx}"].alignment = align_center

        ws_closed[f"E{idx}"] = dos
        ws_closed[f"E{idx}"].alignment = align_center

        ws_closed[f"F{idx}"] = f"=DATEDIF(D{idx}, E{idx}, \"d\")"
        ws_closed[f"F{idx}"].alignment = align_center

        ws_closed[f"G{idx}"] = shares
        ws_closed[f"G{idx}"].number_format = NUMBER_FORMAT

        ws_closed[f"H{idx}"] = cost_paid
        ws_closed[f"H{idx}"].number_format = CURRENCY_FORMAT

        ws_closed[f"I{idx}"] = sp_share
        ws_closed[f"I{idx}"].number_format = CURRENCY_FORMAT

        ws_closed[f"J{idx}"] = sp_gross
        ws_closed[f"J{idx}"].number_format = CURRENCY_FORMAT

        ws_closed[f"K{idx}"] = dp_chg
        ws_closed[f"K{idx}"].number_format = CURRENCY_FORMAT

        ws_closed[f"L{idx}"] = oth_chg
        ws_closed[f"L{idx}"].number_format = CURRENCY_FORMAT

        ws_closed[f"M{idx}"] = price_got
        ws_closed[f"M{idx}"].number_format = CURRENCY_FORMAT

        ws_closed[f"N{idx}"] = f"=M{idx}-H{idx}"
        ws_closed[f"N{idx}"].number_format = CURRENCY_FORMAT

        ws_closed[f"O{idx}"] = div_get
        ws_closed[f"O{idx}"].number_format = CURRENCY_FORMAT

        ws_closed[f"P{idx}"] = f"=N{idx}+O{idx}"
        ws_closed[f"P{idx}"].number_format = CURRENCY_FORMAT

        ws_closed[f"Q{idx}"] = f"=IF(H{idx}>0, N{idx}/H{idx}, 0)"
        ws_closed[f"Q{idx}"].number_format = PERCENT_FORMAT

        for c in range(1, len(closed_headers) + 1):
            col_letter = get_column_letter(c)
            cell = ws_closed[f"{col_letter}{idx}"]
            cell.font = font_body
            cell.border = thin_border
            if idx % 2 == 0:
                cell.fill = fill_zebra

    tot_c_row = 17
    ws_closed[f"A{tot_c_row}"] = "TOTAL"
    ws_closed[f"A{tot_c_row}"].font = font_bold
    ws_closed[f"A{tot_c_row}"].border = total_border

    for c in range(2, 7):
        col_letter = get_column_letter(c)
        ws_closed[f"{col_letter}{tot_c_row}"].border = total_border

    ws_closed[f"G{tot_c_row}"] = f"=SUM(G5:G16)"
    ws_closed[f"G{tot_c_row}"].font = font_bold
    ws_closed[f"G{tot_c_row}"].number_format = NUMBER_FORMAT
    ws_closed[f"G{tot_c_row}"].border = total_border

    ws_closed[f"H{tot_c_row}"] = f"=SUM(H5:H16)"
    ws_closed[f"H{tot_c_row}"].font = font_bold
    ws_closed[f"H{tot_c_row}"].number_format = CURRENCY_FORMAT
    ws_closed[f"H{tot_c_row}"].border = total_border

    ws_closed[f"I{tot_c_row}"].border = total_border

    ws_closed[f"J{tot_c_row}"] = f"=SUM(J5:J16)"
    ws_closed[f"J{tot_c_row}"].font = font_bold
    ws_closed[f"J{tot_c_row}"].number_format = CURRENCY_FORMAT
    ws_closed[f"J{tot_c_row}"].border = total_border

    ws_closed[f"K{tot_c_row}"] = f"=SUM(K5:K16)"
    ws_closed[f"K{tot_c_row}"].font = font_bold
    ws_closed[f"K{tot_c_row}"].number_format = CURRENCY_FORMAT
    ws_closed[f"K{tot_c_row}"].border = total_border

    ws_closed[f"L{tot_c_row}"] = f"=SUM(L5:L16)"
    ws_closed[f"L{tot_c_row}"].font = font_bold
    ws_closed[f"L{tot_c_row}"].number_format = CURRENCY_FORMAT
    ws_closed[f"L{tot_c_row}"].border = total_border

    ws_closed[f"M{tot_c_row}"] = f"=SUM(M5:M16)"
    ws_closed[f"M{tot_c_row}"].font = font_bold
    ws_closed[f"M{tot_c_row}"].number_format = CURRENCY_FORMAT
    ws_closed[f"M{tot_c_row}"].border = total_border

    ws_closed[f"N{tot_c_row}"] = f"=SUM(N5:N16)"
    ws_closed[f"N{tot_c_row}"].font = font_bold
    ws_closed[f"N{tot_c_row}"].number_format = CURRENCY_FORMAT
    ws_closed[f"N{tot_c_row}"].border = total_border

    ws_closed[f"O{tot_c_row}"] = f"=SUM(O5:O16)"
    ws_closed[f"O{tot_c_row}"].font = font_bold
    ws_closed[f"O{tot_c_row}"].number_format = CURRENCY_FORMAT
    ws_closed[f"O{tot_c_row}"].border = total_border

    ws_closed[f"P{tot_c_row}"] = f"=SUM(P5:P16)"
    ws_closed[f"P{tot_c_row}"].font = font_bold
    ws_closed[f"P{tot_c_row}"].number_format = CURRENCY_FORMAT
    ws_closed[f"P{tot_c_row}"].border = total_border

    ws_closed[f"Q{tot_c_row}"] = f"=IF(H{tot_c_row}>0, N{tot_c_row}/H{tot_c_row}, 0)"
    ws_closed[f"Q{tot_c_row}"].font = font_bold
    ws_closed[f"Q{tot_c_row}"].number_format = PERCENT_FORMAT
    ws_closed[f"Q{tot_c_row}"].border = total_border

    # =============================================================
    # 5. TAB: ⚡ Intraday Trades
    # =============================================================
    ws_intra = wb.create_sheet(title="⚡ Intraday")
    ws_intra.views.sheetView[0].showGridLines = True

    ws_intra["A2"] = "INTRADAY TRADING PERFORMANCE LOG"
    ws_intra["A2"].font = font_title
    ws_intra["A3"] = "Track every same-day trade execution with net profit/loss and win rate."
    ws_intra["A3"].font = font_subtitle

    intra_headers = [
        ("Trade ID", align_center),
        ("Execution Date", align_center),
        ("Stock / Scrip", align_left),
        ("Net P&L (₹)", align_right),
        ("Result", align_center),
        ("Broker", align_center),
        ("Remarks / Strategy", align_left)
    ]

    for col_idx, (h_text, h_align) in enumerate(intra_headers, start=1):
        col_letter = get_column_letter(col_idx)
        cell = f"{col_letter}4"
        ws_intra[cell] = h_text
        ws_intra[cell].font = font_header
        ws_intra[cell].fill = fill_header
        ws_intra[cell].alignment = h_align
        ws_intra[cell].border = thin_border

    intra_data = [
        ("INT-01", "2025-11-26", "PC Jeweller", -6.86, "LOSS", "Groww", "Breakout failure stop loss hit"),
        ("INT-02", "2025-12-26", "20 Microns", -27.50, "LOSS", "Groww", "Small cap momentum exit"),
        ("INT-03", "2026-07-10", "Intraday Trade", -3.63, "LOSS", "Groww", "Index / stock scalp"),
        ("INT-04", "2026-07-30", "HPCL / Tata Steel", -8.95, "LOSS", "Groww", "Quick reversal exit"),
        ("INT-05", "2026-07-30", "Caliber Mining & Logistics", 4.82, "WIN", "Groww", "Listing day momentum capture"),
        ("INT-06", "2026-07-31", "Ashok Leyland", -7.89, "LOSS", "Groww", "Auto sector intraday drift"),
        ("INT-07", "2026-07-31", "Intraday Trade", -7.42, "LOSS", "Groww", "Day trade exit"),
        ("INT-08", "2026-10-09", "Angel One", -55.02, "LOSS", "Groww", "Brokerage stock pullback exit")
    ]

    for idx, (itid, idate, istock, ipnl, ires, ibroker, irem) in enumerate(intra_data, start=5):
        ws_intra[f"A{idx}"] = itid
        ws_intra[f"A{idx}"].alignment = align_center
        ws_intra[f"B{idx}"] = idate
        ws_intra[f"B{idx}"].alignment = align_center
        ws_intra[f"C{idx}"] = istock
        ws_intra[f"D{idx}"] = ipnl
        ws_intra[f"D{idx}"].number_format = CURRENCY_FORMAT
        ws_intra[f"E{idx}"] = ires
        ws_intra[f"E{idx}"].alignment = align_center
        ws_intra[f"F{idx}"] = ibroker
        ws_intra[f"F{idx}"].alignment = align_center
        ws_intra[f"G{idx}"] = irem

        for c in range(1, len(intra_headers) + 1):
            col_letter = get_column_letter(c)
            cell = ws_intra[f"{col_letter}{idx}"]
            cell.font = font_body
            cell.border = thin_border
            if idx % 2 == 0:
                cell.fill = fill_zebra

    tot_i_row = 13
    ws_intra[f"A{tot_i_row}"] = "TOTAL INTRADAY P&L"
    ws_intra[f"A{tot_i_row}"].font = font_bold
    ws_intra[f"A{tot_i_row}"].border = total_border

    for c in range(2, 4):
        col_letter = get_column_letter(c)
        ws_intra[f"{col_letter}{tot_i_row}"].border = total_border

    ws_intra[f"D{tot_i_row}"] = f"=SUM(D5:D12)"
    ws_intra[f"D{tot_i_row}"].font = font_bold
    ws_intra[f"D{tot_i_row}"].number_format = CURRENCY_FORMAT
    ws_intra[f"D{tot_i_row}"].border = total_border

    for c in range(5, len(intra_headers) + 1):
        col_letter = get_column_letter(c)
        ws_intra[f"{col_letter}{tot_i_row}"].border = total_border

    # =============================================================
    # 6. TAB: 💵 Dividends
    # =============================================================
    ws_div = wb.create_sheet(title="💵 Dividends")
    ws_div.views.sheetView[0].showGridLines = True

    ws_div["A2"] = "DIVIDEND INCOME & HIGH-YIELD CALENDAR"
    ws_div["A2"].font = font_title
    ws_div["A3"] = "Year-wise dividend aggregation, stock-level breakdown, and high-dividend research watchlist."
    ws_div["A3"].font = font_subtitle

    # Section 1: Financial Year Wise Summary
    ws_div["A5"] = "Financial Year (Apr - Mar) Dividend Summary"
    ws_div["A5"].font = font_section

    fy_headers = ["Financial Year", "Period", "Total Payouts", "Gross Received (₹)", "TDS / Tax (₹)", "Net Received (₹)"]
    for i, h in enumerate(fy_headers, start=1):
        col = get_column_letter(i)
        ws_div[f"{col}6"] = h
        ws_div[f"{col}6"].font = font_header
        ws_div[f"{col}6"].fill = fill_header
        ws_div[f"{col}6"].alignment = align_center
        ws_div[f"{col}6"].border = thin_border

    fy_data = [
        ("FY 2024-25", "Apr 2024 - Mar 2025", 1, 8.00, 0.00, 8.00),
        ("FY 2025-26", "Apr 2025 - Mar 2026", 12, 473.20, 0.00, 473.20),
        ("FY 2026-27", "Apr 2026 - Mar 2027", 10, 359.60, 0.00, 359.60)
    ]

    for idx, (fy, per, cnt, gross, tax, net) in enumerate(fy_data, start=7):
        ws_div[f"A{idx}"] = fy
        ws_div[f"A{idx}"].font = font_bold
        ws_div[f"A{idx}"].alignment = align_center
        ws_div[f"A{idx}"].border = thin_border

        ws_div[f"B{idx}"] = per
        ws_div[f"B{idx}"].font = font_body
        ws_div[f"B{idx}"].alignment = align_center
        ws_div[f"B{idx}"].border = thin_border

        ws_div[f"C{idx}"] = cnt
        ws_div[f"C{idx}"].font = font_body
        ws_div[f"C{idx}"].alignment = align_center
        ws_div[f"C{idx}"].border = thin_border

        ws_div[f"D{idx}"] = gross
        ws_div[f"D{idx}"].font = font_body
        ws_div[f"D{idx}"].alignment = align_right
        ws_div[f"D{idx}"].number_format = CURRENCY_FORMAT
        ws_div[f"D{idx}"].border = thin_border

        ws_div[f"E{idx}"] = tax
        ws_div[f"E{idx}"].font = font_body
        ws_div[f"E{idx}"].alignment = align_right
        ws_div[f"E{idx}"].number_format = CURRENCY_FORMAT
        ws_div[f"E{idx}"].border = thin_border

        ws_div[f"F{idx}"] = f"=D{idx}-E{idx}"
        ws_div[f"F{idx}"].font = font_bold
        ws_div[f"F{idx}"].alignment = align_right
        ws_div[f"F{idx}"].number_format = CURRENCY_FORMAT
        ws_div[f"F{idx}"].border = thin_border

    tot_fy_row = 10
    ws_div[f"A{tot_fy_row}"] = "TOTAL"
    ws_div[f"A{tot_fy_row}"].font = font_bold
    ws_div[f"A{tot_fy_row}"].border = total_border

    for c in range(2, 4):
        col_letter = get_column_letter(c)
        ws_div[f"{col_letter}{tot_fy_row}"].border = total_border

    ws_div[f"D{tot_fy_row}"] = f"=SUM(D7:D9)"
    ws_div[f"D{tot_fy_row}"].font = font_bold
    ws_div[f"D{tot_fy_row}"].number_format = CURRENCY_FORMAT
    ws_div[f"D{tot_fy_row}"].border = total_border

    ws_div[f"E{tot_fy_row}"] = f"=SUM(E7:E9)"
    ws_div[f"E{tot_fy_row}"].font = font_bold
    ws_div[f"E{tot_fy_row}"].number_format = CURRENCY_FORMAT
    ws_div[f"E{tot_fy_row}"].border = total_border

    ws_div[f"F{tot_fy_row}"] = f"=SUM(F7:F9)"
    ws_div[f"F{tot_fy_row}"].font = font_bold
    ws_div[f"F{tot_fy_row}"].number_format = CURRENCY_FORMAT
    ws_div[f"F{tot_fy_row}"].border = total_border

    # Section 2: Detailed Dividend Receipts by Stock
    ws_div["A13"] = "Dividend Receipts by Stock & Fiscal Year"
    ws_div["A13"].font = font_section

    div_rec_headers = ["Fiscal Year", "Stock Name", "Shares Eligible", "Dividend Amount (₹)", "Remarks"]
    for i, h in enumerate(div_rec_headers, start=1):
        col = get_column_letter(i)
        ws_div[f"{col}14"] = h
        ws_div[f"{col}14"].font = font_header
        ws_div[f"{col}14"].fill = fill_subheader
        ws_div[f"{col}14"].alignment = align_center
        ws_div[f"{col}14"].border = thin_border

    user_div_receipts = [
        ("FY 2024-25", "NALCO", 2, 8.00, "Q3 Interim dividend"),
        ("FY 2025-26", "NALCO", 13, 151.00, "Interim & Final dividends"),
        ("FY 2025-26", "LIC", 4, 48.00, "Dividend payout"),
        ("FY 2025-26", "Tata Technology", 4, 46.80, "Annual dividend"),
        ("FY 2025-26", "HCL Tech", 2, 72.00, "Quarterly dividend"),
        ("FY 2025-26", "Tejas Network", 2, 5.00, "Dividend payout"),
        ("FY 2025-26", "Wipro", 5, 55.00, "Interim dividend"),
        ("FY 2025-26", "RedTape", 6, 1.50, "Annual dividend"),
        ("FY 2025-26", "Tata Steel", 2, 7.20, "Dividend payout"),
        ("FY 2025-26", "HFCL", 1, 0.10, "Dividend payout"),
        ("FY 2025-26", "SAIL", 1, 1.60, "Interim dividend"),
        ("FY 2025-26", "Mahindra Finance", 10, 65.00, "Annual dividend (Closed Tranche 1)"),
        ("FY 2025-26", "Chennai Petro (CPCL)", 4, 20.00, "Dividend payout (Closed Position)"),
        ("FY 2026-27", "NALCO", 13, 97.50, "Q1/Q2 dividend"),
        ("FY 2026-27", "LIC", 8, 80.00, "Dividend payout"),
        ("FY 2026-27", "Tata Technology", 4, 46.80, "Annual dividend"),
        ("FY 2026-27", "HCL Tech", 2, 96.00, "Quarterly dividend"),
        ("FY 2026-27", "Wipro", 5, 10.00, "Dividend payout"),
        ("FY 2026-27", "RedTape", 6, 12.00, "Annual dividend"),
        ("FY 2026-27", "IREDA", 5, 6.75, "Dividend payout"),
        ("FY 2026-27", "Tata Steel", 2, 8.00, "Dividend payout"),
        ("FY 2026-27", "HFCL", 1, 0.20, "Dividend payout"),
        ("FY 2026-27", "SAIL", 1, 2.35, "Dividend payout")
    ]

    for idx, (fy, sname, shs, amt, rem) in enumerate(user_div_receipts, start=15):
        ws_div[f"A{idx}"] = fy
        ws_div[f"A{idx}"].alignment = align_center
        ws_div[f"B{idx}"] = sname
        ws_div[f"C{idx}"] = shs
        ws_div[f"C{idx}"].alignment = align_right
        ws_div[f"C{idx}"].number_format = NUMBER_FORMAT
        ws_div[f"D{idx}"] = amt
        ws_div[f"D{idx}"].alignment = align_right
        ws_div[f"D{idx}"].number_format = CURRENCY_FORMAT
        ws_div[f"E{idx}"] = rem

        for c in range(1, len(div_rec_headers) + 1):
            col_letter = get_column_letter(c)
            cell = ws_div[f"{col_letter}{idx}"]
            cell.font = font_body
            cell.border = thin_border
            if idx % 2 == 0:
                cell.fill = fill_zebra

    tot_dr_row = 15 + len(user_div_receipts)
    ws_div[f"A{tot_dr_row}"] = "TOTAL"
    ws_div[f"A{tot_dr_row}"].font = font_bold
    ws_div[f"A{tot_dr_row}"].border = total_border
    ws_div[f"B{tot_dr_row}"].border = total_border
    ws_div[f"C{tot_dr_row}"].border = total_border

    ws_div[f"D{tot_dr_row}"] = f"=SUM(D15:D{tot_dr_row-1})"
    ws_div[f"D{tot_dr_row}"].font = font_bold
    ws_div[f"D{tot_dr_row}"].number_format = CURRENCY_FORMAT
    ws_div[f"D{tot_dr_row}"].border = total_border
    ws_div[f"E{tot_dr_row}"].border = total_border

    # Section 3: High-Yield Research Calendar
    ws_div["G13"] = "🎯 High-Yield Stocks & Dividend Ex-Date Calendar"
    ws_div["G13"].font = font_section

    cal_headers = ["Expected Month", "Stock Name", "Market Price (₹)", "Div / Share (₹)", "Dividend Yield (%)"]
    for i, h in enumerate(cal_headers, start=7):
        col = get_column_letter(i)
        ws_div[f"{col}14"] = h
        ws_div[f"{col}14"].font = font_header
        ws_div[f"{col}14"].fill = fill_subheader
        ws_div[f"{col}14"].alignment = align_center
        ws_div[f"{col}14"].border = thin_border

    user_cal_stocks = [
        ("Feb, May, Aug, Nov", "NALCO", 350.00, 4.00, 4.00/350.00),
        ("APR", "Hindustan Zinc", 540.00, 11.00, 11.00/540.00),
        ("Jan, Mar, May", "Angel One", 300.00, 1.00, 1.00/300.00),
        ("JUN", "Jagran Prakashan", 62.46, 10.00, 10.00/62.46),
        ("JUL", "Mahindra Finance", 295.00, 7.50, 7.50/295.00),
        ("JUL", "Aditya Birla Sun Life AMC", 1100.00, 25.50, 25.50/1100.00),
        ("AUG", "Rane Holdings", 1748.00, 94.00, 94.00/1748.00),
        ("AUG", "HPCL", 380.00, 19.25, 19.25/380.00),
        ("AUG", "Chennai Petroleum (CPCL)", 1261.00, 54.00, 54.00/1261.00),
        ("AUG", "ICICI Bank", 1440.00, 24.00, 24.00/1440.00),
        ("OCT", "CyberTech Systems", 135.00, 20.00, 20.00/135.00)
    ]

    for idx, (mth, sname, price, dps, yld) in enumerate(user_cal_stocks, start=15):
        ws_div[f"G{idx}"] = mth
        ws_div[f"G{idx}"].alignment = align_center
        ws_div[f"H{idx}"] = sname
        ws_div[f"I{idx}"] = price
        ws_div[f"I{idx}"].alignment = align_right
        ws_div[f"I{idx}"].number_format = CURRENCY_FORMAT
        ws_div[f"J{idx}"] = dps
        ws_div[f"J{idx}"].alignment = align_right
        ws_div[f"J{idx}"].number_format = CURRENCY_FORMAT
        ws_div[f"K{idx}"] = f"=J{idx}/I{idx}"
        ws_div[f"K{idx}"].alignment = align_right
        ws_div[f"K{idx}"].number_format = PERCENT_FORMAT

        for c in range(7, 12):
            col_letter = get_column_letter(c)
            cell = ws_div[f"{col_letter}{idx}"]
            cell.font = font_body
            cell.border = thin_border
            if idx % 2 == 0:
                cell.fill = fill_zebra

    # =============================================================
    # 7. TAB: 🚀 IPO Tracker
    # =============================================================
    ws_ipo = wb.create_sheet(title="🚀 IPO Tracker")
    ws_ipo.views.sheetView[0].showGridLines = True

    ws_ipo["A2"] = "INITIAL PUBLIC OFFERING (IPO) TRACKER & LISTING GAINS"
    ws_ipo["A2"].font = font_title
    ws_ipo["A3"] = "Track application dates, blocked funds (ASBA), allotment status, refund dates, and listing day gains."
    ws_ipo["A3"].font = font_subtitle

    ipo_headers = [
        ("Application Date", align_center),
        ("IPO Company Name", align_left),
        ("Amount Blocked (₹)", align_right),
        ("Allotment Status", align_center),
        ("Refund / Unblock Date", align_center),
        ("Shares Allotted", align_right),
        ("Allotment Price", align_right),
        ("Listing Sell Price", align_right),
        ("Listing Profit (₹)", align_right),
        ("Listing Gain ROI (%)", align_right)
    ]

    for col_idx, (h_text, h_align) in enumerate(ipo_headers, start=1):
        col_letter = get_column_letter(col_idx)
        cell = f"{col_letter}4"
        ws_ipo[cell] = h_text
        ws_ipo[cell].font = font_header
        ws_ipo[cell].fill = fill_header
        ws_ipo[cell].alignment = h_align
        ws_ipo[cell].border = thin_border

    user_ipos = [
        ("2026-07-23", "Caliber Mining & Logistics", 14840.00, "✅ Allotted", "2026-07-27", 35, 424.00, 487.00, 2089.52, 2089.52/14840.00),
        ("2026-08-14", "Molbio Diagnostics", 14526.00, "✅ Allotted", "2026-08-19", 18, 807.00, 1061.78, 4496.35, 4496.35/14526.00),
        ("2026-08-16", "Milky Mist Dairy Food", 14980.00, "✅ Allotted", "2026-08-19", 107, 140.00, 208.41, 7197.27, 7197.27/14980.00),
        ("2026-09-16", "Karamtara Engineering", 14986.00, "✅ Allotted", "2026-09-28", 59, 254.00, 346.44, 5361.47, 5361.47/14986.00)
    ]

    for idx, (adate, comp, amt, status, rdate, shs, aprice, lsprice, lprofit, lroi) in enumerate(user_ipos, start=5):
        ws_ipo[f"A{idx}"] = adate
        ws_ipo[f"A{idx}"].alignment = align_center
        ws_ipo[f"B{idx}"] = comp
        ws_ipo[f"C{idx}"] = amt
        ws_ipo[f"C{idx}"].number_format = CURRENCY_FORMAT
        ws_ipo[f"D{idx}"] = status
        ws_ipo[f"D{idx}"].alignment = align_center
        ws_ipo[f"E{idx}"] = rdate
        ws_ipo[f"E{idx}"].alignment = align_center
        ws_ipo[f"F{idx}"] = shs
        ws_ipo[f"F{idx}"].number_format = NUMBER_FORMAT
        ws_ipo[f"G{idx}"] = aprice
        ws_ipo[f"G{idx}"].number_format = CURRENCY_FORMAT
        ws_ipo[f"H{idx}"] = lsprice
        ws_ipo[f"H{idx}"].number_format = CURRENCY_FORMAT
        ws_ipo[f"I{idx}"] = lprofit
        ws_ipo[f"I{idx}"].number_format = CURRENCY_FORMAT
        ws_ipo[f"J{idx}"] = lroi
        ws_ipo[f"J{idx}"].number_format = PERCENT_FORMAT

        for c in range(1, len(ipo_headers) + 1):
            col_letter = get_column_letter(c)
            cell = ws_ipo[f"{col_letter}{idx}"]
            cell.font = font_body
            cell.border = thin_border
            if idx % 2 == 0:
                cell.fill = fill_zebra

    tot_ipo_row = 9
    ws_ipo[f"A{tot_ipo_row}"] = "TOTAL"
    ws_ipo[f"A{tot_ipo_row}"].font = font_bold
    ws_ipo[f"A{tot_ipo_row}"].border = total_border
    ws_ipo[f"B{tot_ipo_row}"].border = total_border

    ws_ipo[f"C{tot_ipo_row}"] = f"=SUM(C5:C8)"
    ws_ipo[f"C{tot_ipo_row}"].font = font_bold
    ws_ipo[f"C{tot_ipo_row}"].number_format = CURRENCY_FORMAT
    ws_ipo[f"C{tot_ipo_row}"].border = total_border

    for c in range(4, 9):
        col_letter = get_column_letter(c)
        ws_ipo[f"{col_letter}{tot_ipo_row}"].border = total_border

    ws_ipo[f"I{tot_ipo_row}"] = f"=SUM(I5:I8)"
    ws_ipo[f"I{tot_ipo_row}"].font = font_bold
    ws_ipo[f"I{tot_ipo_row}"].number_format = CURRENCY_FORMAT
    ws_ipo[f"I{tot_ipo_row}"].border = total_border

    ws_ipo[f"J{tot_ipo_row}"] = f"=IF(C{tot_ipo_row}>0, I{tot_ipo_row}/C{tot_ipo_row}, 0)"
    ws_ipo[f"J{tot_ipo_row}"].font = font_bold
    ws_ipo[f"J{tot_ipo_row}"].number_format = PERCENT_FORMAT
    ws_ipo[f"J{tot_ipo_row}"].border = total_border

    # =============================================================
    # 8. TAB: 🏦 Groww Ledger
    # =============================================================
    ws_ledger = wb.create_sheet(title="🏦 Groww Ledger")
    ws_ledger.views.sheetView[0].showGridLines = True
    ws_ledger.freeze_panes = "C5"

    ws_ledger["A2"] = "GROWW TRADING WALLET & BANK CASHBOOK"
    ws_ledger["A2"].font = font_title
    ws_ledger["A3"] = "Reconcile Bank to Groww deposits (B to G), Groww to Bank withdrawals (G to B), stock purchases, sales, and running wallet balance."
    ws_ledger["A3"].font = font_subtitle

    ledger_headers = [
        ("Txn Date", align_center),
        ("Transaction Type", align_center),
        ("Amount (₹)", align_right),
        ("Direction / Action", align_left),
        ("Description / Stock Name", align_left),
        ("Running Groww Balance (₹)", align_right)
    ]

    for col_idx, (h_text, h_align) in enumerate(ledger_headers, start=1):
        col_letter = get_column_letter(col_idx)
        cell = f"{col_letter}4"
        ws_ledger[cell] = h_text
        ws_ledger[cell].font = font_header
        ws_ledger[cell].fill = fill_header
        ws_ledger[cell].alignment = h_align
        ws_ledger[cell].border = thin_border

    raw_funds_txns = [
        ("2024-10-20", 100.00, "B to G", "Bank to Groww Deposit"),
        ("2024-10-20", 466.00, "B to G", "Bank to Groww Deposit"),
        ("2024-11-07", -126.36, "Stock Buy", "SAIL (1 share)"),
        ("2024-11-18", 500.00, "B to G", "Bank to Groww Deposit"),
        ("2024-11-18", -128.77, "Stock Buy", "HFCL (1 share)"),
        ("2024-11-19", -768.77, "Stock Buy", "NALCO & TATA STEEL"),
        ("2024-11-29", 950.00, "B to G", "Bank to Groww Deposit"),
        ("2024-11-29", -977.75, "Stock Buy", "LIC (2 shares)"),
        ("2024-12-31", -14.92, "G to B", "Groww to Bank Withdrawal"),
        ("2025-03-07", 2300.00, "B to G", "Bank to Groww Deposit"),
        ("2025-03-07", 100.00, "B to G", "Bank to Groww Deposit"),
        ("2025-03-07", -2313.46, "Stock Buy", "LIC (6 shares)"),
        ("2025-03-17", 2750.00, "B to G", "Bank to Groww Deposit"),
        ("2025-03-17", -2804.20, "Stock Buy", "IndusInd Bank (4 shares)"),
        ("2025-04-03", 1690.00, "B to G", "Bank to Groww Deposit"),
        ("2025-04-04", 100.00, "B to G", "Bank to Groww Deposit"),
        ("2025-04-04", -1770.35, "Stock Buy", "NALCO (11 shares)"),
        ("2025-04-08", 1100.00, "B to G", "Bank to Groww Deposit"),
        ("2025-04-16", 200.00, "B to G", "Bank to Groww Deposit"),
        ("2025-04-16", 1500.00, "B to G", "Bank to Groww Deposit"),
        ("2025-04-16", 365.92, "Stock Sale", "From Stock (Partial Proceeds)"),
        ("2025-04-21", 1600.00, "B to G", "Bank to Groww Deposit"),
        ("2025-04-22", -1185.91, "Stock Buy", "Wipro (5 shares)"),
        ("2025-04-25", -841.68, "Stock Buy", "Indian Renewable / IREDA (5 shares)"),
        ("2025-04-29", -1476.41, "Stock Buy", "Tejas Network (2 shares)"),
        ("2025-06-06", 1690.00, "B to G", "Bank to Groww Deposit"),
        ("2025-06-06", 100.00, "B to G", "Bank to Groww Deposit"),
        ("2025-06-06", -3032.88, "Stock Buy", "Tata Technology (4 shares)"),
        ("2025-06-27", 3000.00, "B to G", "Bank to Groww Deposit"),
        ("2025-07-03", 2635.30, "Stock Sale", "HEXT Sale Net Proceeds"),
        ("2025-07-05", -5706.32, "G to B", "Groww to Bank Withdrawal"),
        ("2025-07-07", 3000.00, "B to G", "Bank to Groww Deposit"),
        ("2025-07-08", 4015.00, "B to G", "Bank to Groww Deposit"),
        ("2025-07-07", -2984.01, "Stock Buy", "Chennai Petro (CPCL)"),
        ("2025-07-11", -2664.00, "Stock Buy", "Mahindra Finance (10 shares)"),
        ("2025-07-15", 1000.00, "B to G", "Bank to Groww Deposit"),
        ("2025-07-15", -1966.98, "Stock Buy", "Tejas Network (3 shares)"),
        ("2025-07-16", 2750.00, "B to G", "Bank to Groww Deposit"),
        ("2025-07-16", -3132.14, "Stock Buy", "HCL Tech (2 shares)"),
        ("2025-09-14", -17.87, "G to B", "Groww to Bank Withdrawal"),
        ("2025-10-15", 2912.89, "Stock Sale", "From Mahindra Finance Sale"),
        ("2025-10-28", 3347.58, "Stock Sale", "From CPCL Sale"),
        ("2025-11-26", -6.86, "Intraday", "PC Jeweller Intraday"),
        ("2025-12-16", -600.00, "G to B", "Groww to Bank Withdrawal"),
        ("2025-12-16", -5650.00, "G to B", "Groww to Bank Withdrawal"),
        ("2025-12-26", 1000.00, "B to G", "Bank to Groww Deposit"),
        ("2025-12-26", -27.50, "Intraday", "20 Microns Intraday"),
        ("2026-01-02", -976.11, "G to B", "Groww to Bank Withdrawal"),
        ("2026-03-04", 500.00, "B to G", "Bank to Groww Deposit"),
        ("2026-03-07", -500.00, "G to B", "Groww to Bank Withdrawal"),
        ("2026-07-23", 4000.00, "B to G", "Bank to Groww Deposit"),
        ("2026-07-23", -14840.00, "IPO Debit", "Caliber Mining IPO Block"),
        ("2026-07-27", -4000.00, "G to B", "Groww to Bank Withdrawal"),
        ("2026-07-28", 11933.28, "IPO Sale", "Caliber Mining Sale Proceeds"),
        ("2026-07-28", -11900.00, "G to B", "Groww to Bank Withdrawal"),
        ("2026-07-29", 5000.00, "B to G", "Bank to Groww Deposit"),
        ("2026-07-10", -3.63, "Intraday", "Intraday Trade Loss"),
        ("2026-07-31", -7.42, "Intraday", "Intraday Trade Loss"),
        ("2026-08-04", -4782.08, "Stock Buy", "LIC (12 shares)"),
        ("2026-08-06", 1000.00, "B to G", "Bank to Groww Deposit"),
        ("2026-08-12", -1240.15, "G to B", "Groww to Bank Withdrawal"),
        ("2026-08-14", -14526.00, "IPO Debit", "Molbio Diagnostics IPO Block"),
        ("2026-08-16", -14980.00, "IPO Debit", "Milky Mist Dairy Food IPO Block"),
        ("2026-08-17", 10353.74, "IPO Sale", "Molbio Diagnostics Sale Proceeds"),
        ("2026-08-18", 22563.33, "IPO Sale", "From Milky Mist & Molbio Proceeds"),
        ("2026-08-19", -2940.00, "G to B", "Groww to Bank Withdrawal"),
        ("2026-08-19", -14526.00, "G to B", "Groww to Bank Withdrawal"),
        ("2026-08-19", -14980.00, "G to B", "Groww to Bank Withdrawal"),
        ("2026-09-01", 4996.28, "IPO Sale", "From Caliber Mining (Tranche 2)"),
        ("2026-09-07", 8283.55, "IPO Sale", "From Milky Mist (Tranche 2)"),
        ("2026-09-11", -6000.00, "G to B", "Groww to Bank Withdrawal"),
        ("2026-09-16", -14986.00, "IPO Debit", "Karamtara Engineering IPO Block"),
        ("2026-09-17", 6362.60, "IPO Sale", "From Karamtara Engg (Tranche 1)"),
        ("2026-09-24", -5833.78, "Stock Buy", "Hero Motors (50 shares)"),
        ("2026-09-28", -8280.41, "G to B", "Groww to Bank Withdrawal"),
        ("2026-09-29", 13985.31, "IPO Sale", "From Karamtara Engg (Tranche 2)"),
        ("2026-10-09", -55.02, "Intraday", "Angel One Intraday"),
        ("2026-10-17", -13930.29, "G to B", "Groww to Bank (Union Bank)"),
        ("2026-10-21", 5000.00, "B to G", "Bank to Groww (Union Bank)"),
        ("2026-11-04", -2709.16, "Stock Buy", "Mahindra Finance Re-entry (10 shares)")
    ]

    for idx, (tdate, tamt, tdir, tdesc) in enumerate(raw_funds_txns, start=5):
        ws_ledger[f"A{idx}"] = tdate
        ws_ledger[f"A{idx}"].alignment = align_center

        if tdir == "B to G":
            ttype = "Deposit (Bank -> Groww)"
        elif tdir == "G to B":
            ttype = "Withdrawal (Groww -> Bank)"
        elif "IPO" in tdir:
            ttype = "IPO Activity"
        elif "Intraday" in tdir:
            ttype = "Intraday P&L"
        elif "Buy" in tdir:
            ttype = "Stock Purchase"
        else:
            ttype = "Stock Sale"

        ws_ledger[f"B{idx}"] = ttype
        ws_ledger[f"B{idx}"].alignment = align_center

        ws_ledger[f"C{idx}"] = tamt
        ws_ledger[f"C{idx}"].number_format = CURRENCY_FORMAT

        ws_ledger[f"D{idx}"] = tdir
        ws_ledger[f"D{idx}"].alignment = align_center

        ws_ledger[f"E{idx}"] = tdesc

        if idx == 5:
            ws_ledger[f"F{idx}"] = f"=C{idx}"
        else:
            ws_ledger[f"F{idx}"] = f"=F{idx-1}+C{idx}"
        ws_ledger[f"F{idx}"].number_format = CURRENCY_FORMAT
        ws_ledger[f"F{idx}"].font = font_bold

        for c in range(1, len(ledger_headers) + 1):
            col_letter = get_column_letter(c)
            cell = ws_ledger[f"{col_letter}{idx}"]
            cell.font = font_body
            cell.border = thin_border
            if idx % 2 == 0:
                cell.fill = fill_zebra

    tot_l_row = 5 + len(raw_funds_txns)
    ws_ledger[f"A{tot_l_row}"] = "TOTAL NET CASH FLOW"
    ws_ledger[f"A{tot_l_row}"].font = font_bold
    ws_ledger[f"A{tot_l_row}"].border = total_border
    ws_ledger[f"B{tot_l_row}"].border = total_border

    ws_ledger[f"C{tot_l_row}"] = f"=SUM(C5:C{tot_l_row-1})"
    ws_ledger[f"C{tot_l_row}"].font = font_bold
    ws_ledger[f"C{tot_l_row}"].number_format = CURRENCY_FORMAT
    ws_ledger[f"C{tot_l_row}"].border = total_border

    ws_ledger[f"D{tot_l_row}"].border = total_border
    ws_ledger[f"E{tot_l_row}"].border = total_border

    ws_ledger[f"F{tot_l_row}"] = f"=F{tot_l_row-1}"
    ws_ledger[f"F{tot_l_row}"].font = font_bold
    ws_ledger[f"F{tot_l_row}"].number_format = CURRENCY_FORMAT
    ws_ledger[f"F{tot_l_row}"].border = total_border

    # =============================================================
    # 9. TAB: ⚙️ Settings
    # =============================================================
    ws_set = wb.create_sheet(title="⚙️ Settings")
    ws_set.views.sheetView[0].showGridLines = True

    ws_set["A1"] = "Dropdown Master Lists & System Settings"
    ws_set["A1"].font = font_title

    settings_dict = {
        "A": ("Holding Category", ["Core / Long Term", "Growth", "Core / High Dividend", "Swing Trade", "Value / Auto", "Fixed Income / Bond", "Speculative"]),
        "B": ("Sectors", [
            "Metals & Mining", "Telecom / Networking", "Financial Services & NBFC",
            "Life Insurance", "Apparel & Retail", "IT Services & Software",
            "Renewable Energy", "Automotive & Ancillary", "Corporate Bonds / NBFC", "Oil & Gas / Energy", "FMCG / Dairy"
        ]),
        "C": ("Broker / Platform (Default: GROWW)", ["Groww", "Zerodha", "Angel One", "Upstox", "ICICI Direct", "HDFC Sky", "GoldenPi / Wint"]),
        "D": ("Order Type", ["BUY", "SELL", "BOND_PURCHASE", "IPO_APPLICATION", "INTRADAY", "DIVIDEND", "BOND_INTEREST"])
    }

    for col_letter, (hdr, items) in settings_dict.items():
        cell_hdr = f"{col_letter}3"
        ws_set[cell_hdr] = hdr
        ws_set[cell_hdr].font = font_header
        ws_set[cell_hdr].fill = fill_subheader
        ws_set[cell_hdr].alignment = align_center

        for idx, item in enumerate(items, start=4):
            cell = f"{col_letter}{idx}"
            ws_set[cell] = item
            ws_set[cell].font = font_body
            ws_set[cell].border = thin_border
            ws_set[cell].alignment = align_left

    # Data Validations (Dropdowns)
    dv_cat = DataValidation(type="list", formula1="='⚙️ Settings'!$A$4:$A$10", allow_blank=True)
    ws_hold.add_data_validation(dv_cat)
    dv_cat.add("P5:P50")

    dv_sec = DataValidation(type="list", formula1="='⚙️ Settings'!$B$4:$B$14", allow_blank=True)
    ws_hold.add_data_validation(dv_sec)
    dv_sec.add("C5:C50")

    # =============================================================
    # 10. Conditional Formatting
    # =============================================================
    rule_green = CellIsRule(operator='greaterThan', formula=['0'], stopIfTrue=False, fill=fill_green, font=font_green)
    rule_red = CellIsRule(operator='lessThan', formula=['0'], stopIfTrue=False, fill=fill_red, font=font_red)

    # In Open Holdings: Unrealized P&L (J), Return % (K), Net Return (M)
    ws_hold.conditional_formatting.add("J5:J17", rule_green)
    ws_hold.conditional_formatting.add("J5:J17", rule_red)
    ws_hold.conditional_formatting.add("K5:K17", rule_green)
    ws_hold.conditional_formatting.add("K5:K17", rule_red)
    ws_hold.conditional_formatting.add("M5:M17", rule_green)
    ws_hold.conditional_formatting.add("M5:M17", rule_red)

    # In Closed Trades: Realized Profit (N), Gain+Div (P), ROI % (Q)
    ws_closed.conditional_formatting.add("N5:N16", rule_green)
    ws_closed.conditional_formatting.add("N5:N16", rule_red)
    ws_closed.conditional_formatting.add("P5:P16", rule_green)
    ws_closed.conditional_formatting.add("P5:P16", rule_red)
    ws_closed.conditional_formatting.add("Q5:Q16", rule_green)
    ws_closed.conditional_formatting.add("Q5:Q16", rule_red)

    # In Intraday: P&L (D)
    ws_intra.conditional_formatting.add("D5:D12", rule_green)
    ws_intra.conditional_formatting.add("D5:D12", rule_red)

    # In Bonds: Status formatting
    rule_bond_rec = CellIsRule(operator='equal', formula=['"✅ Received"'], stopIfTrue=False, fill=fill_green, font=font_green)
    rule_bond_up = CellIsRule(operator='equal', formula=['"⏳ Upcoming"'], stopIfTrue=False, fill=fill_yellow, font=font_yellow)
    ws_bonds.conditional_formatting.add(f"H13:H{sched_row}", rule_bond_rec)
    ws_bonds.conditional_formatting.add(f"H13:H{sched_row}", rule_bond_up)

    # Auto-adjust column widths across all sheets
    all_sheets = [ws_dash, ws_hold, ws_bonds, ws_closed, ws_intra, ws_div, ws_ipo, ws_ledger, ws_set]
    for ws in all_sheets:
        for col in ws.columns:
            max_len = 0
            col_letter = get_column_letter(col[0].column)
            for cell in col:
                if cell.row in [2, 3] and ws.title != "⚙️ Settings":
                    continue
                if cell.value is not None:
                    val_str = str(cell.value)
                    if len(val_str) > max_len and not val_str.startswith("="):
                        max_len = len(val_str)
            ws.column_dimensions[col_letter].width = max(max_len + 4, 12)

    # Fine-tune Dashboard Column Widths
    ws_dash.column_dimensions["A"].width = 3
    ws_dash.column_dimensions["B"].width = 28
    ws_dash.column_dimensions["C"].width = 20
    ws_dash.column_dimensions["D"].width = 26
    ws_dash.column_dimensions["E"].width = 20
    ws_dash.column_dimensions["F"].width = 24
    ws_dash.column_dimensions["G"].width = 24
    ws_dash.column_dimensions["H"].width = 32
    ws_dash.column_dimensions["I"].width = 30
    ws_dash.column_dimensions["J"].width = 46

    # Fine-tune Open Holdings Widths
    ws_hold.column_dimensions["A"].width = 7
    ws_hold.column_dimensions["B"].width = 24
    ws_hold.column_dimensions["C"].width = 25
    ws_hold.column_dimensions["D"].width = 14
    ws_hold.column_dimensions["E"].width = 16
    ws_hold.column_dimensions["F"].width = 20
    ws_hold.column_dimensions["G"].width = 22
    ws_hold.column_dimensions["H"].width = 20
    ws_hold.column_dimensions["I"].width = 18
    ws_hold.column_dimensions["J"].width = 20
    ws_hold.column_dimensions["K"].width = 22
    ws_hold.column_dimensions["L"].width = 20
    ws_hold.column_dimensions["M"].width = 20
    ws_hold.column_dimensions["N"].width = 26
    ws_hold.column_dimensions["O"].width = 16
    ws_hold.column_dimensions["P"].width = 22
    ws_hold.column_dimensions["Q"].width = 44

    # Fine-tune Bonds Widths
    ws_bonds.column_dimensions["A"].width = 10
    ws_bonds.column_dimensions["B"].width = 26
    ws_bonds.column_dimensions["C"].width = 28
    ws_bonds.column_dimensions["D"].width = 14
    ws_bonds.column_dimensions["E"].width = 16
    ws_bonds.column_dimensions["F"].width = 22
    ws_bonds.column_dimensions["G"].width = 20
    ws_bonds.column_dimensions["H"].width = 18
    ws_bonds.column_dimensions["I"].width = 20
    ws_bonds.column_dimensions["J"].width = 20
    ws_bonds.column_dimensions["K"].width = 22
    ws_bonds.column_dimensions["L"].width = 22
    ws_bonds.column_dimensions["M"].width = 16
    ws_bonds.column_dimensions["N"].width = 16
    ws_bonds.column_dimensions["O"].width = 24
    ws_bonds.column_dimensions["P"].width = 14

    # Sheet order
    wb._sheets = [
        wb["📊 Dashboard"],
        wb["📈 Open Holdings"],
        wb["🏛️ Bonds"],
        wb["💰 Closed Trades"],
        wb["⚡ Intraday"],
        wb["💵 Dividends"],
        wb["🚀 IPO Tracker"],
        wb["🏦 Groww Ledger"],
        wb["⚙️ Settings"]
    ]
    wb.active = ws_dash

    wb.save(filename)
    print(f"Successfully generated ultimate polished portfolio tracker at: {os.path.abspath(filename)}")

if __name__ == "__main__":
    create_ultimate_portfolio()
