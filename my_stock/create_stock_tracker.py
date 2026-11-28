import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule

def create_stock_portfolio_workbook(filename="Stock_Portfolio_Tracker.xlsx"):
    wb = openpyxl.Workbook()
    # Remove default sheet
    default_sheet = wb.active
    wb.remove(default_sheet)

    # Professional Financial Color Palette (Slate & Modern Navy)
    NAVY_HEADER = "0F172A"       # Slate 900
    SUBHEADER_BG = "1E293B"      # Slate 800
    ACCENT_BLUE = "2563EB"       # Blue 600
    CARD_BG = "F8FAFC"           # Slate 50
    CARD_BORDER = "CBD5E1"       # Slate 300
    ZEBRA_ROW = "F1F5F9"         # Slate 100
    TEXT_DARK = "0F172A"         # Slate 900
    TEXT_MUTED = "64748B"        # Slate 500
    WHITE = "FFFFFF"
    
    # Financial KPI Alert Colors
    GREEN_TEXT = "065F46"
    GREEN_BG = "D1FAE5"
    RED_TEXT = "991B1B"
    RED_BG = "FEE2E2"
    YELLOW_TEXT = "854D0E"
    YELLOW_BG = "FEF9C3"

    font_title = Font(name="Segoe UI", size=16, bold=True, color=NAVY_HEADER)
    font_subtitle = Font(name="Segoe UI", size=10, italic=True, color=TEXT_MUTED)
    font_section = Font(name="Segoe UI", size=12, bold=True, color=NAVY_HEADER)
    font_header = Font(name="Segoe UI", size=10, bold=True, color=WHITE)
    font_body = Font(name="Segoe UI", size=10, color=TEXT_DARK)
    font_bold = Font(name="Segoe UI", size=10, bold=True, color=TEXT_DARK)
    font_kpi_num = Font(name="Segoe UI", size=15, bold=True, color=NAVY_HEADER)
    font_kpi_label = Font(name="Segoe UI", size=9, bold=True, color=TEXT_MUTED)

    fill_header = PatternFill(start_color=NAVY_HEADER, end_color=NAVY_HEADER, fill_type="solid")
    fill_subheader = PatternFill(start_color=SUBHEADER_BG, end_color=SUBHEADER_BG, fill_type="solid")
    fill_accent = PatternFill(start_color=ACCENT_BLUE, end_color=ACCENT_BLUE, fill_type="solid")
    fill_card = PatternFill(start_color=CARD_BG, end_color=CARD_BG, fill_type="solid")
    fill_zebra = PatternFill(start_color=ZEBRA_ROW, end_color=ZEBRA_ROW, fill_type="solid")
    
    fill_green = PatternFill(start_color=GREEN_BG, end_color=GREEN_BG, fill_type="solid")
    fill_red = PatternFill(start_color=RED_BG, end_color=RED_BG, fill_type="solid")
    fill_yellow = PatternFill(start_color=YELLOW_BG, end_color=YELLOW_BG, fill_type="solid")

    font_green = Font(name="Segoe UI", size=10, bold=True, color=GREEN_TEXT)
    font_red = Font(name="Segoe UI", size=10, bold=True, color=RED_TEXT)
    font_yellow = Font(name="Segoe UI", size=10, bold=True, color=YELLOW_TEXT)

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
        top=Side(style='thin', color=NAVY_HEADER),
        bottom=Side(style='double', color=NAVY_HEADER)
    )

    align_center = Alignment(horizontal="center", vertical="center")
    align_left = Alignment(horizontal="left", vertical="center")
    align_right = Alignment(horizontal="right", vertical="center")

    # Helper function to style merged card
    def style_merged_card(ws, top_col1, top_col2, row_lbl, row_val, label, formula, num_format):
        cell_lbl_range = f"{top_col1}{row_lbl}:{top_col2}{row_lbl}"
        cell_val_range = f"{top_col1}{row_val}:{top_col2}{row_val}"
        
        ws.merge_cells(cell_lbl_range)
        ws.merge_cells(cell_val_range)

        lbl_cell = ws[f"{top_col1}{row_lbl}"]
        lbl_cell.value = label
        lbl_cell.font = font_kpi_label
        lbl_cell.alignment = align_center

        val_cell = ws[f"{top_col1}{row_val}"]
        val_cell.value = formula
        val_cell.font = font_kpi_num
        val_cell.alignment = align_center
        val_cell.number_format = num_format

        # Apply borders and backgrounds to all 4 constituent cells
        for c in [top_col1, top_col2]:
            c_lbl = ws[f"{c}{row_lbl}"]
            c_lbl.fill = fill_card
            c_lbl.border = card_border

            c_val = ws[f"{c}{row_val}"]
            c_val.fill = fill_card
            c_val.border = card_border

    # -------------------------------------------------------------
    # 1. TAB: ⚙️ Settings & Dropdowns (Lookup lists)
    # -------------------------------------------------------------
    ws_settings = wb.create_sheet(title="⚙️ Settings")
    ws_settings.views.sheetView[0].showGridLines = True

    ws_settings["A1"] = "Dropdown Lists & Lookup Values"
    ws_settings["A1"].font = font_title
    
    settings_data = {
        "A": ("Transaction Type", ["BUY", "SELL", "DIVIDEND"]),
        "B": ("Sector", [
            "Technology", "Financial Services", "Healthcare", "Consumer Cyclical",
            "Communication Services", "Consumer Defensive", "Energy", "Industrials",
            "Real Estate", "Utilities", "Basic Materials", "Index / ETF"
        ]),
        "C": ("Strategy / Category", ["Core / Long Term", "Growth", "Dividend Income", "Value", "Speculative / Swing"]),
        "D": ("Broker / Platform", ["Zerodha", "Groww", "Interactive Brokers", "Robinhood", "Charles Schwab", "Fidelity", "HDFC Sky", "Angel One"]),
        "E": ("Currency", ["USD ($)", "INR (₹)", "EUR (€)", "GBP (£)"])
    }

    for col_letter, (header_text, items) in settings_data.items():
        cell_hdr = f"{col_letter}3"
        ws_settings[cell_hdr] = header_text
        ws_settings[cell_hdr].font = font_header
        ws_settings[cell_hdr].fill = fill_subheader
        ws_settings[cell_hdr].alignment = align_center

        for idx, item in enumerate(items, start=4):
            cell = f"{col_letter}{idx}"
            ws_settings[cell] = item
            ws_settings[cell].font = font_body
            ws_settings[cell].border = thin_border
            ws_settings[cell].alignment = align_left

    # -------------------------------------------------------------
    # 2. TAB: 📊 Dashboard (Overview & KPIs)
    # -------------------------------------------------------------
    ws_dash = wb.create_sheet(title="📊 Dashboard")
    ws_dash.views.sheetView[0].showGridLines = True

    # Title Banner
    ws_dash["B2"] = "PORTFOLIO EXECUTIVE DASHBOARD"
    ws_dash["B2"].font = font_title
    ws_dash["B3"] = "Real-time summary of portfolio valuation, performance metrics, and asset allocation"
    ws_dash["B3"].font = font_subtitle

    # Top Row Cards (Row 5: Label, Row 6: Value)
    style_merged_card(ws_dash, "B", "C", 5, 6, "TOTAL PORTFOLIO VALUE", "='📈 Holdings'!J15", "$#,##0.00")
    style_merged_card(ws_dash, "D", "E", 5, 6, "TOTAL CAPITAL INVESTED", "='📈 Holdings'!H15", "$#,##0.00")
    style_merged_card(ws_dash, "F", "G", 5, 6, "UNREALIZED GAIN / LOSS", "='📈 Holdings'!K15", "$#,##0.00")
    style_merged_card(ws_dash, "H", "I", 5, 6, "TOTAL UNREALIZED RETURN", "=IF(D6>0, F6/D6, 0)", "0.00%")

    # Second Row Cards (Row 8: Label, Row 9: Value)
    style_merged_card(ws_dash, "B", "C", 8, 9, "TOTAL DIVIDENDS EARNED", "=SUM('💵 Dividends'!H5:H50)", "$#,##0.00")
    style_merged_card(ws_dash, "D", "E", 8, 9, "REALIZED GAIN (CLOSED TRADES)", "=SUM('📝 Trade Log'!J5:J100)", "$#,##0.00")
    style_merged_card(ws_dash, "F", "G", 8, 9, "TOTAL NET PROFIT (ALL TIME)", "=F6+B9+D9", "$#,##0.00")
    style_merged_card(ws_dash, "H", "I", 8, 9, "ACTIVE STOCK POSITIONS", "=COUNTA('📈 Holdings'!A5:A14)", "0")

    # Sector Allocation Summary Table
    ws_dash["B12"] = "Sector Allocation Breakdown"
    ws_dash["B12"].font = font_section

    sector_headers = ["Sector", "Holdings Count", "Current Value ($)", "Allocation %"]
    for i, h in enumerate(sector_headers):
        col = get_column_letter(2 + i)
        cell = f"{col}14"
        ws_dash[cell] = h
        ws_dash[cell].font = font_header
        ws_dash[cell].fill = fill_header
        ws_dash[cell].alignment = align_center
        ws_dash[cell].border = thin_border

    sectors_list = [
        "Technology", "Financial Services", "Healthcare", "Consumer Cyclical",
        "Communication Services", "Energy", "Index / ETF"
    ]
    for idx, sec in enumerate(sectors_list, start=15):
        ws_dash[f"B{idx}"] = sec
        ws_dash[f"B{idx}"].font = font_body
        ws_dash[f"B{idx}"].border = thin_border

        ws_dash[f"C{idx}"] = f"=COUNTIF('📈 Holdings'!D$5:D$14, B{idx})"
        ws_dash[f"C{idx}"].font = font_body
        ws_dash[f"C{idx}"].alignment = align_center
        ws_dash[f"C{idx}"].border = thin_border

        ws_dash[f"D{idx}"] = f"=SUMIF('📈 Holdings'!D$5:D$14, B{idx}, '📈 Holdings'!J$5:J$14)"
        ws_dash[f"D{idx}"].font = font_body
        ws_dash[f"D{idx}"].number_format = "$#,##0.00"
        ws_dash[f"D{idx}"].border = thin_border

        ws_dash[f"E{idx}"] = f"=IF($B$6>0, D{idx}/$B$6, 0)"
        ws_dash[f"E{idx}"].font = font_body
        ws_dash[f"E{idx}"].number_format = "0.00%"
        ws_dash[f"E{idx}"].border = thin_border

    # Total Sector Row
    tot_row = 15 + len(sectors_list)
    ws_dash[f"B{tot_row}"] = "TOTAL"
    ws_dash[f"B{tot_row}"].font = font_bold
    ws_dash[f"B{tot_row}"].border = total_border

    ws_dash[f"C{tot_row}"] = f"=SUM(C15:C{tot_row-1})"
    ws_dash[f"C{tot_row}"].font = font_bold
    ws_dash[f"C{tot_row}"].alignment = align_center
    ws_dash[f"C{tot_row}"].border = total_border

    ws_dash[f"D{tot_row}"] = f"=SUM(D15:D{tot_row-1})"
    ws_dash[f"D{tot_row}"].font = font_bold
    ws_dash[f"D{tot_row}"].number_format = "$#,##0.00"
    ws_dash[f"D{tot_row}"].border = total_border

    ws_dash[f"E{tot_row}"] = f"=SUM(E15:E{tot_row-1})"
    ws_dash[f"E{tot_row}"].font = font_bold
    ws_dash[f"E{tot_row}"].number_format = "0.00%"
    ws_dash[f"E{tot_row}"].border = total_border

    # Quick Instructions Card
    ws_dash["G12"] = "💡 Portfolio Management Quick Guide"
    ws_dash["G12"].font = font_section

    guide_steps = [
        ("1. Buy / Sell Trades", "Log every transaction in the '📝 Trade Log' tab to maintain an audit trail."),
        ("2. Active Holdings", "Stocks in '📈 Holdings' calculate your Cost Basis, CMP, P&L, and Portfolio Weights."),
        ("3. Current Prices", "Update Column I ('Current Price') manually or use Excel's built-in Stocks data type."),
        ("4. Dividend Income", "Track cash payouts and DRIP reinvestments in the '💵 Dividends' tab."),
        ("5. Targets & Stop Loss", "Monitor profit targets and stop losses in Columns O & P to manage risk."),
        ("6. Live Excel Quotes", "In Excel 365: Select Ticker column > click Data tab > click 'Stocks' for live quotes.")
    ]

    for i, (stp, desc) in enumerate(guide_steps, start=14):
        ws_dash[f"G{i}"] = stp
        ws_dash[f"G{i}"].font = font_bold
        ws_dash[f"G{i}"].border = thin_border
        ws_dash[f"G{i}"].fill = fill_card

        ws_dash[f"H{i}"] = desc
        ws_dash[f"H{i}"].font = font_body
        ws_dash[f"H{i}"].border = thin_border

    # -------------------------------------------------------------
    # 3. TAB: 📈 Holdings (Active Portfolio)
    # -------------------------------------------------------------
    ws_holdings = wb.create_sheet(title="📈 Holdings")
    ws_holdings.views.sheetView[0].showGridLines = True
    ws_holdings.freeze_panes = "C5"

    ws_holdings["A2"] = "ACTIVE STOCK HOLDINGS & PORTFOLIO VALUATION"
    ws_holdings["A2"].font = font_title
    ws_holdings["A3"] = "Track real-time valuation, cost basis, unrealized profit/loss, portfolio weight, and targets."
    ws_holdings["A3"].font = font_subtitle

    holdings_headers = [
        ("Ticker", align_center),
        ("Company Name", align_left),
        ("Exchange", align_center),
        ("Sector", align_left),
        ("Quantity", align_right),
        ("Avg Buy Price", align_right),
        ("Prev Close", align_right),
        ("Total Cost Basis", align_right),
        ("Current Price (CMP)", align_right),
        ("Current Value", align_right),
        ("Unrealized P&L ($)", align_right),
        ("Return (%)", align_right),
        ("Day P&L ($)", align_right),
        ("Weight (%)", align_right),
        ("Target Price", align_right),
        ("Stop Loss", align_right),
        ("Distance to Target", align_right),
        ("Strategy", align_left),
        ("Investment Thesis / Notes", align_left)
    ]

    for col_idx, (h_text, h_align) in enumerate(holdings_headers, start=1):
        col_letter = get_column_letter(col_idx)
        cell = f"{col_letter}4"
        ws_holdings[cell] = h_text
        ws_holdings[cell].font = font_header
        ws_holdings[cell].fill = fill_header
        ws_holdings[cell].alignment = h_align
        ws_holdings[cell].border = thin_border

    sample_stocks = [
        ("AAPL", "Apple Inc.", "NASDAQ", "Technology", 45, 175.50, 222.00, 224.23, 250.00, 200.00, "Core / Long Term", "Ecosystem lock-in, AI Apple Intelligence upgrade cycle"),
        ("MSFT", "Microsoft Corporation", "NASDAQ", "Technology", 30, 380.00, 415.50, 422.50, 480.00, 390.00, "Core / Long Term", "Dominant cloud (Azure) & enterprise Copilot monetization"),
        ("NVDA", "NVIDIA Corporation", "NASDAQ", "Technology", 50, 110.20, 138.00, 141.50, 175.00, 120.00, "Growth", "Data center AI compute dominance & Blackwell GPUs"),
        ("GOOGL", "Alphabet Inc.", "NASDAQ", "Communication Services", 35, 155.00, 172.00, 176.80, 200.00, 150.00, "Core / Long Term", "Search moat, YouTube ads, Google Cloud profitability"),
        ("AMZN", "Amazon.com Inc.", "NASDAQ", "Consumer Cyclical", 40, 168.00, 185.00, 189.40, 220.00, 165.00, "Growth", "AWS acceleration, high-margin retail advertising"),
        ("JPM", "JPMorgan Chase & Co.", "NYSE", "Financial Services", 25, 190.00, 218.00, 221.50, 245.00, 195.00, "Value", "Fortress balance sheet, net interest income strength"),
        ("V", "Visa Inc.", "NYSE", "Financial Services", 20, 260.00, 280.00, 284.10, 310.00, 255.00, "Core / Long Term", "Global payment rails duopoly, steady tollbooth model"),
        ("LLY", "Eli Lilly and Co.", "NYSE", "Healthcare", 12, 720.00, 830.00, 842.00, 950.00, 750.00, "Growth", "GLP-1 obesity and diabetes drug franchise"),
        ("XOM", "Exxon Mobil Corp.", "NYSE", "Energy", 30, 115.00, 118.00, 116.50, 135.00, 105.00, "Dividend Income", "Strong cash flow, dividend yield, upstream efficiency"),
        ("VOO", "Vanguard S&P 500 ETF", "NYSE", "Index / ETF", 50, 460.00, 528.00, 532.10, 580.00, 480.00, "Core / Long Term", "Broad market anchor, low expense ratio")
    ]

    for idx, stock in enumerate(sample_stocks, start=5):
        ticker, name, exch, sector, qty, avg_buy, prev_close, cmp, target, stop_loss, strat, notes = stock
        
        ws_holdings[f"A{idx}"] = ticker
        ws_holdings[f"A{idx}"].alignment = align_center
        ws_holdings[f"B{idx}"] = name
        ws_holdings[f"C{idx}"] = exch
        ws_holdings[f"C{idx}"].alignment = align_center
        ws_holdings[f"D{idx}"] = sector
        ws_holdings[f"E{idx}"] = qty
        ws_holdings[f"E{idx}"].number_format = "#,##0"
        ws_holdings[f"F{idx}"] = avg_buy
        ws_holdings[f"F{idx}"].number_format = "$#,##0.00"
        ws_holdings[f"G{idx}"] = prev_close
        ws_holdings[f"G{idx}"].number_format = "$#,##0.00"

        # Total Cost Basis = Qty * Avg Buy Price
        ws_holdings[f"H{idx}"] = f"=E{idx}*F{idx}"
        ws_holdings[f"H{idx}"].number_format = "$#,##0.00"

        # Current Price (CMP)
        ws_holdings[f"I{idx}"] = cmp
        ws_holdings[f"I{idx}"].number_format = "$#,##0.00"

        # Current Value = Qty * CMP
        ws_holdings[f"J{idx}"] = f"=E{idx}*I{idx}"
        ws_holdings[f"J{idx}"].number_format = "$#,##0.00"

        # Unrealized P&L ($) = Current Value - Cost Basis
        ws_holdings[f"K{idx}"] = f"=J{idx}-H{idx}"
        ws_holdings[f"K{idx}"].number_format = "$#,##0.00"

        # Return (%) = P&L / Cost Basis
        ws_holdings[f"L{idx}"] = f"=IF(H{idx}>0, K{idx}/H{idx}, 0)"
        ws_holdings[f"L{idx}"].number_format = "0.00%"

        # Day P&L ($) = (CMP - Prev Close) * Qty
        ws_holdings[f"M{idx}"] = f"=(I{idx}-G{idx})*E{idx}"
        ws_holdings[f"M{idx}"].number_format = "$#,##0.00"

        # Portfolio Weight (%) = Current Value / Total Portfolio Value (J15)
        ws_holdings[f"N{idx}"] = f"=IF($J$15>0, J{idx}/$J$15, 0)"
        ws_holdings[f"N{idx}"].number_format = "0.00%"

        # Target Price & Stop Loss
        ws_holdings[f"O{idx}"] = target
        ws_holdings[f"O{idx}"].number_format = "$#,##0.00"
        ws_holdings[f"P{idx}"] = stop_loss
        ws_holdings[f"P{idx}"].number_format = "$#,##0.00"

        # Distance to Target = (Target - CMP) / CMP
        ws_holdings[f"Q{idx}"] = f"=IF(I{idx}>0, (O{idx}-I{idx})/I{idx}, 0)"
        ws_holdings[f"Q{idx}"].number_format = "0.00%"

        # Strategy & Notes
        ws_holdings[f"R{idx}"] = strat
        ws_holdings[f"S{idx}"] = notes

        # Borders and zebra background
        for c in range(1, len(holdings_headers) + 1):
            col_letter = get_column_letter(c)
            cell = ws_holdings[f"{col_letter}{idx}"]
            cell.font = font_body
            cell.border = thin_border
            if idx % 2 == 0:
                cell.fill = fill_zebra

    # Total Row for Holdings
    tot_h_row = 15
    ws_holdings[f"A{tot_h_row}"] = "TOTAL PORTFOLIO"
    ws_holdings[f"A{tot_h_row}"].font = font_bold
    ws_holdings[f"A{tot_h_row}"].border = total_border

    for c in range(2, 8):
        col_letter = get_column_letter(c)
        ws_holdings[f"{col_letter}{tot_h_row}"].border = total_border

    # Sum of Cost Basis
    ws_holdings[f"H{tot_h_row}"] = f"=SUM(H5:H14)"
    ws_holdings[f"H{tot_h_row}"].font = font_bold
    ws_holdings[f"H{tot_h_row}"].number_format = "$#,##0.00"
    ws_holdings[f"H{tot_h_row}"].border = total_border

    ws_holdings[f"I{tot_h_row}"].border = total_border

    # Sum of Current Value
    ws_holdings[f"J{tot_h_row}"] = f"=SUM(J5:J14)"
    ws_holdings[f"J{tot_h_row}"].font = font_bold
    ws_holdings[f"J{tot_h_row}"].number_format = "$#,##0.00"
    ws_holdings[f"J{tot_h_row}"].border = total_border

    # Total Unrealized P&L
    ws_holdings[f"K{tot_h_row}"] = f"=J{tot_h_row}-H{tot_h_row}"
    ws_holdings[f"K{tot_h_row}"].font = font_bold
    ws_holdings[f"K{tot_h_row}"].number_format = "$#,##0.00"
    ws_holdings[f"K{tot_h_row}"].border = total_border

    # Overall Return %
    ws_holdings[f"L{tot_h_row}"] = f"=IF(H{tot_h_row}>0, K{tot_h_row}/H{tot_h_row}, 0)"
    ws_holdings[f"L{tot_h_row}"].font = font_bold
    ws_holdings[f"L{tot_h_row}"].number_format = "0.00%"
    ws_holdings[f"L{tot_h_row}"].border = total_border

    # Total Day P&L
    ws_holdings[f"M{tot_h_row}"] = f"=SUM(M5:M14)"
    ws_holdings[f"M{tot_h_row}"].font = font_bold
    ws_holdings[f"M{tot_h_row}"].number_format = "$#,##0.00"
    ws_holdings[f"M{tot_h_row}"].border = total_border

    # Total Weight %
    ws_holdings[f"N{tot_h_row}"] = f"=SUM(N5:N14)"
    ws_holdings[f"N{tot_h_row}"].font = font_bold
    ws_holdings[f"N{tot_h_row}"].number_format = "0.00%"
    ws_holdings[f"N{tot_h_row}"].border = total_border

    for c in range(15, len(holdings_headers) + 1):
        col_letter = get_column_letter(c)
        ws_holdings[f"{col_letter}{tot_h_row}"].border = total_border

    # -------------------------------------------------------------
    # 4. TAB: 📝 Trade Log (Transactions)
    # -------------------------------------------------------------
    ws_trades = wb.create_sheet(title="📝 Trade Log")
    ws_trades.views.sheetView[0].showGridLines = True
    ws_trades.freeze_panes = "C5"

    ws_trades["A2"] = "TRADE EXECUTION LOG"
    ws_trades["A2"].font = font_title
    ws_trades["A3"] = "Record every BUY and SELL trade with fees, net capital deployed, and realized profit/loss."
    ws_trades["A3"].font = font_subtitle

    trade_headers = [
        ("Trade ID", align_center),
        ("Date", align_center),
        ("Type", align_center),
        ("Ticker", align_center),
        ("Company Name", align_left),
        ("Shares", align_right),
        ("Price / Share", align_right),
        ("Commission & Fees", align_right),
        ("Net Amount ($)", align_right),
        ("Realized P&L ($)", align_right),
        ("Broker / Account", align_left),
        ("Execution Notes", align_left)
    ]

    for col_idx, (h_text, h_align) in enumerate(trade_headers, start=1):
        col_letter = get_column_letter(col_idx)
        cell = f"{col_letter}4"
        ws_trades[cell] = h_text
        ws_trades[cell].font = font_header
        ws_trades[cell].fill = fill_header
        ws_trades[cell].alignment = h_align
        ws_trades[cell].border = thin_border

    sample_trades = [
        ("TXN-101", "2024-01-15", "BUY", "AAPL", "Apple Inc.", 25, 172.00, 1.00, "Zerodha", "Initial tranche purchase"),
        ("TXN-102", "2024-02-10", "BUY", "MSFT", "Microsoft Corp.", 30, 380.00, 1.50, "Interactive Brokers", "Q2 AI momentum entry"),
        ("TXN-103", "2024-03-05", "BUY", "NVDA", "NVIDIA Corp.", 50, 110.20, 1.00, "Robinhood", "Post-split accumulation"),
        ("TXN-104", "2024-04-12", "BUY", "AAPL", "Apple Inc.", 20, 179.88, 1.00, "Zerodha", "Averaged up before WWDC"),
        ("TXN-105", "2024-05-20", "BUY", "GOOGL", "Alphabet Inc.", 35, 155.00, 1.25, "Interactive Brokers", "Google I/O dip buying"),
        ("TXN-106", "2024-06-18", "BUY", "AMZN", "Amazon.com Inc.", 40, 168.00, 1.00, "Interactive Brokers", "E-commerce & AWS strength"),
        ("TXN-107", "2024-07-22", "BUY", "VOO", "Vanguard S&P 500 ETF", 50, 460.00, 0.00, "Fidelity", "Automated index SIP"),
        ("TXN-108", "2024-08-14", "SELL", "TSLA", "Tesla Inc.", 15, 230.00, 1.50, "Robinhood", "Partial profit taking on swing (Bought at $180)"),
        ("TXN-109", "2024-09-02", "BUY", "LLY", "Eli Lilly and Co.", 12, 720.00, 1.00, "Charles Schwab", "Pharma GLP-1 expansion"),
        ("TXN-110", "2024-10-10", "BUY", "JPM", "JPMorgan Chase", 25, 190.00, 1.00, "Interactive Brokers", "Banking sector hedge")
    ]

    for idx, trade in enumerate(sample_trades, start=5):
        tid, dt, ttype, ticker, cname, shares, price, fees, broker, notes = trade
        ws_trades[f"A{idx}"] = tid
        ws_trades[f"A{idx}"].alignment = align_center
        ws_trades[f"B{idx}"] = dt
        ws_trades[f"B{idx}"].alignment = align_center
        ws_trades[f"C{idx}"] = ttype
        ws_trades[f"C{idx}"].alignment = align_center
        ws_trades[f"D{idx}"] = ticker
        ws_trades[f"D{idx}"].alignment = align_center
        ws_trades[f"E{idx}"] = cname
        ws_trades[f"F{idx}"] = shares
        ws_trades[f"F{idx}"].number_format = "#,##0"
        ws_trades[f"G{idx}"] = price
        ws_trades[f"G{idx}"].number_format = "$#,##0.00"
        ws_trades[f"H{idx}"] = fees
        ws_trades[f"H{idx}"].number_format = "$#,##0.00"

        # Net Amount = IF BUY: (Shares * Price) + Fees, IF SELL: (Shares * Price) - Fees
        ws_trades[f"I{idx}"] = f'=IF(C{idx}="BUY", (F{idx}*G{idx})+H{idx}, (F{idx}*G{idx})-H{idx})'
        ws_trades[f"I{idx}"].number_format = "$#,##0.00"

        # Realized P&L
        if ttype == "SELL":
            ws_trades[f"J{idx}"] = 748.50
        else:
            ws_trades[f"J{idx}"] = 0.00
        ws_trades[f"J{idx}"].number_format = "$#,##0.00"

        ws_trades[f"K{idx}"] = broker
        ws_trades[f"L{idx}"] = notes

        for c in range(1, len(trade_headers) + 1):
            col_letter = get_column_letter(c)
            cell = ws_trades[f"{col_letter}{idx}"]
            cell.font = font_body
            cell.border = thin_border
            if idx % 2 == 0:
                cell.fill = fill_zebra

    # Total Row for Trade Log
    tot_t_row = 15
    ws_trades[f"A{tot_t_row}"] = "TOTAL"
    ws_trades[f"A{tot_t_row}"].font = font_bold
    ws_trades[f"A{tot_t_row}"].border = total_border

    for c in range(2, 9):
        col_letter = get_column_letter(c)
        ws_trades[f"{col_letter}{tot_t_row}"].border = total_border

    ws_trades[f"I{tot_t_row}"] = f"=SUM(I5:I14)"
    ws_trades[f"I{tot_t_row}"].font = font_bold
    ws_trades[f"I{tot_t_row}"].number_format = "$#,##0.00"
    ws_trades[f"I{tot_t_row}"].border = total_border

    ws_trades[f"J{tot_t_row}"] = f"=SUM(J5:J14)"
    ws_trades[f"J{tot_t_row}"].font = font_bold
    ws_trades[f"J{tot_t_row}"].number_format = "$#,##0.00"
    ws_trades[f"J{tot_t_row}"].border = total_border

    for c in range(11, len(trade_headers) + 1):
        col_letter = get_column_letter(c)
        ws_trades[f"{col_letter}{tot_t_row}"].border = total_border

    # -------------------------------------------------------------
    # 5. TAB: 💵 Dividends Tracker
    # -------------------------------------------------------------
    ws_div = wb.create_sheet(title="💵 Dividends")
    ws_div.views.sheetView[0].showGridLines = True
    ws_div.freeze_panes = "C5"

    ws_div["A2"] = "DIVIDEND INCOME & PASSIVE CASH FLOW"
    ws_div["A2"].font = font_title
    ws_div["A3"] = "Track dividend payments, payout dates, withholding tax, and net received cash."
    ws_div["A3"].font = font_subtitle

    div_headers = [
        ("Payment Date", align_center),
        ("Ticker", align_center),
        ("Company Name", align_left),
        ("Shares Held", align_right),
        ("Dividend / Share", align_right),
        ("Gross Dividend ($)", align_right),
        ("Tax / TDS ($)", align_right),
        ("Net Dividend ($)", align_right),
        ("Reinvested? (DRIP)", align_center),
        ("Account / Broker", align_left),
        ("Notes", align_left)
    ]

    for col_idx, (h_text, h_align) in enumerate(div_headers, start=1):
        col_letter = get_column_letter(col_idx)
        cell = f"{col_letter}4"
        ws_div[cell] = h_text
        ws_div[cell].font = font_header
        ws_div[cell].fill = fill_header
        ws_div[cell].alignment = h_align
        ws_div[cell].border = thin_border

    sample_divs = [
        ("2024-02-15", "AAPL", "Apple Inc.", 45, 0.24, 0.00, "No", "Zerodha", "Q1 Dividend payout"),
        ("2024-03-14", "MSFT", "Microsoft Corp.", 30, 0.75, 0.00, "Yes", "Interactive Brokers", "Q1 Dividend reinvested"),
        ("2024-03-28", "VOO", "Vanguard S&P 500 ETF", 50, 1.54, 0.00, "Yes", "Fidelity", "Q1 ETF distribution"),
        ("2024-05-16", "AAPL", "Apple Inc.", 45, 0.25, 0.00, "No", "Zerodha", "Q2 Dividend payout (increased rate)"),
        ("2024-06-10", "XOM", "Exxon Mobil Corp.", 30, 0.95, 0.00, "No", "Charles Schwab", "Q2 energy dividend"),
        ("2024-06-13", "MSFT", "Microsoft Corp.", 30, 0.75, 0.00, "Yes", "Interactive Brokers", "Q2 Dividend payout"),
        ("2024-06-28", "VOO", "Vanguard S&P 500 ETF", 50, 1.62, 0.00, "Yes", "Fidelity", "Q2 ETF distribution"),
        ("2024-08-15", "AAPL", "Apple Inc.", 45, 0.25, 0.00, "No", "Zerodha", "Q3 Dividend payout")
    ]

    for idx, div in enumerate(sample_divs, start=5):
        pdate, ticker, cname, shares, dps, tax, drip, broker, notes = div
        ws_div[f"A{idx}"] = pdate
        ws_div[f"A{idx}"].alignment = align_center
        ws_div[f"B{idx}"] = ticker
        ws_div[f"B{idx}"].alignment = align_center
        ws_div[f"C{idx}"] = cname
        ws_div[f"D{idx}"] = shares
        ws_div[f"D{idx}"].number_format = "#,##0"
        ws_div[f"E{idx}"] = dps
        ws_div[f"E{idx}"].number_format = "$#,##0.00"

        # Gross Dividend = Shares * DPS
        ws_div[f"F{idx}"] = f"=D{idx}*E{idx}"
        ws_div[f"F{idx}"].number_format = "$#,##0.00"

        # Tax
        ws_div[f"G{idx}"] = tax
        ws_div[f"G{idx}"].number_format = "$#,##0.00"

        # Net Dividend = Gross - Tax
        ws_div[f"H{idx}"] = f"=F{idx}-G{idx}"
        ws_div[f"H{idx}"].number_format = "$#,##0.00"

        ws_div[f"I{idx}"] = drip
        ws_div[f"I{idx}"].alignment = align_center
        ws_div[f"J{idx}"] = broker
        ws_div[f"K{idx}"] = notes

        for c in range(1, len(div_headers) + 1):
            col_letter = get_column_letter(c)
            cell = ws_div[f"{col_letter}{idx}"]
            cell.font = font_body
            cell.border = thin_border
            if idx % 2 == 0:
                cell.fill = fill_zebra

    tot_d_row = 5 + len(sample_divs)
    ws_div[f"A{tot_d_row}"] = "TOTAL DIVIDENDS"
    ws_div[f"A{tot_d_row}"].font = font_bold
    ws_div[f"A{tot_d_row}"].border = total_border

    for c in range(2, 6):
        col_letter = get_column_letter(c)
        ws_div[f"{col_letter}{tot_d_row}"].border = total_border

    ws_div[f"F{tot_d_row}"] = f"=SUM(F5:F{tot_d_row-1})"
    ws_div[f"F{tot_d_row}"].font = font_bold
    ws_div[f"F{tot_d_row}"].number_format = "$#,##0.00"
    ws_div[f"F{tot_d_row}"].border = total_border

    ws_div[f"G{tot_d_row}"] = f"=SUM(G5:G{tot_d_row-1})"
    ws_div[f"G{tot_d_row}"].font = font_bold
    ws_div[f"G{tot_d_row}"].number_format = "$#,##0.00"
    ws_div[f"G{tot_d_row}"].border = total_border

    ws_div[f"H{tot_d_row}"] = f"=SUM(H5:H{tot_d_row-1})"
    ws_div[f"H{tot_d_row}"].font = font_bold
    ws_div[f"H{tot_d_row}"].number_format = "$#,##0.00"
    ws_div[f"H{tot_d_row}"].border = total_border

    for c in range(9, len(div_headers) + 1):
        col_letter = get_column_letter(c)
        ws_div[f"{col_letter}{tot_d_row}"].border = total_border

    # -------------------------------------------------------------
    # 6. TAB: 🎯 Watchlist (Potential buys)
    # -------------------------------------------------------------
    ws_watch = wb.create_sheet(title="🎯 Watchlist")
    ws_watch.views.sheetView[0].showGridLines = True
    ws_watch.freeze_panes = "C5"

    ws_watch["A2"] = "STOCKS WATCHLIST & BUY TARGETS"
    ws_watch["A2"].font = font_title
    ws_watch["A3"] = "Track candidate stocks, target entry prices, 52-week ranges, and purchase rationales."
    ws_watch["A3"].font = font_subtitle

    watch_headers = [
        ("Ticker", align_center),
        ("Company Name", align_left),
        ("Sector", align_left),
        ("Exchange", align_center),
        ("Current Price (CMP)", align_right),
        ("Target Entry Price", align_right),
        ("Discount Needed (%)", align_right),
        ("52-Week Low", align_right),
        ("52-Week High", align_right),
        ("Signal / Status", align_center),
        ("Investment Thesis / Catalyst", align_left)
    ]

    for col_idx, (h_text, h_align) in enumerate(watch_headers, start=1):
        col_letter = get_column_letter(col_idx)
        cell = f"{col_letter}4"
        ws_watch[cell] = h_text
        ws_watch[cell].font = font_header
        ws_watch[cell].fill = fill_header
        ws_watch[cell].alignment = h_align
        ws_watch[cell].border = thin_border

    sample_watchlist = [
        ("TSM", "Taiwan Semiconductor", "Technology", "NYSE", 195.00, 170.00, 110.00, 205.00, "WAITING", "Waiting for pull-back to 50-day moving average"),
        ("COST", "Costco Wholesale Corp.", "Consumer Defensive", "NASDAQ", 890.00, 800.00, 550.00, 920.00, "OVERVALUED", "Elite membership renewal rates, but valuation stretched"),
        ("UNH", "UnitedHealth Group Inc.", "Healthcare", "NYSE", 580.00, 520.00, 440.00, 605.00, "WAITING", "Steady medical insurance growth with Optum upside"),
        ("ASML", "ASML Holding N.V.", "Technology", "NASDAQ", 710.00, 680.00, 650.00, 1080.00, "BUY ZONE", "Monopoly on EUV lithography machines; near fair value"),
        ("BRK.B", "Berkshire Hathaway Inc.", "Financial Services", "NYSE", 450.00, 420.00, 345.00, 480.00, "WAITING", "Massive cash pile, resilient diversified conglomerate")
    ]

    for idx, item in enumerate(sample_watchlist, start=5):
        ticker, name, sector, exch, cmp, entry, low52, high52, signal, notes = item
        ws_watch[f"A{idx}"] = ticker
        ws_watch[f"A{idx}"].alignment = align_center
        ws_watch[f"B{idx}"] = name
        ws_watch[f"C{idx}"] = sector
        ws_watch[f"D{idx}"] = exch
        ws_watch[f"D{idx}"].alignment = align_center
        ws_watch[f"E{idx}"] = cmp
        ws_watch[f"E{idx}"].number_format = "$#,##0.00"
        ws_watch[f"F{idx}"] = entry
        ws_watch[f"F{idx}"].number_format = "$#,##0.00"

        # Discount Needed (%) = (CMP - Target Entry) / CMP
        ws_watch[f"G{idx}"] = f"=IF(E{idx}>0, (E{idx}-F{idx})/E{idx}, 0)"
        ws_watch[f"G{idx}"].number_format = "0.00%"

        ws_watch[f"H{idx}"] = low52
        ws_watch[f"H{idx}"].number_format = "$#,##0.00"
        ws_watch[f"I{idx}"] = high52
        ws_watch[f"I{idx}"].number_format = "$#,##0.00"
        ws_watch[f"J{idx}"] = signal
        ws_watch[f"J{idx}"].alignment = align_center
        ws_watch[f"K{idx}"] = notes

        for c in range(1, len(watch_headers) + 1):
            col_letter = get_column_letter(c)
            cell = ws_watch[f"{col_letter}{idx}"]
            cell.font = font_body
            cell.border = thin_border
            if idx % 2 == 0:
                cell.fill = fill_zebra

    # -------------------------------------------------------------
    # 7. Add Data Validations (Dropdowns)
    # -------------------------------------------------------------
    dv_trade_type = DataValidation(type="list", formula1="='⚙️ Settings'!$A$4:$A$6", allow_blank=True)
    ws_trades.add_data_validation(dv_trade_type)
    dv_trade_type.add("C5:C100")

    dv_broker = DataValidation(type="list", formula1="='⚙️ Settings'!$D$4:$D$11", allow_blank=True)
    ws_trades.add_data_validation(dv_broker)
    dv_broker.add("K5:K100")

    dv_sector = DataValidation(type="list", formula1="='⚙️ Settings'!$B$4:$B$15", allow_blank=True)
    ws_holdings.add_data_validation(dv_sector)
    dv_sector.add("D5:D50")

    dv_strat = DataValidation(type="list", formula1="='⚙️ Settings'!$C$4:$C$8", allow_blank=True)
    ws_holdings.add_data_validation(dv_strat)
    dv_strat.add("R5:R50")

    # -------------------------------------------------------------
    # 8. Conditional Formatting (Visual Financial Alerts)
    # -------------------------------------------------------------
    rule_green = CellIsRule(operator='greaterThan', formula=['0'], stopIfTrue=False, fill=fill_green, font=font_green)
    rule_red = CellIsRule(operator='lessThan', formula=['0'], stopIfTrue=False, fill=fill_red, font=font_red)

    # In Holdings: Unrealized P&L ($) (Col K), Return (%) (Col L), Day P&L ($) (Col M)
    ws_holdings.conditional_formatting.add("K5:K14", rule_green)
    ws_holdings.conditional_formatting.add("K5:K14", rule_red)
    ws_holdings.conditional_formatting.add("L5:L14", rule_green)
    ws_holdings.conditional_formatting.add("L5:L14", rule_red)
    ws_holdings.conditional_formatting.add("M5:M14", rule_green)
    ws_holdings.conditional_formatting.add("M5:M14", rule_red)

    # In Watchlist: Signals
    rule_buy_zone = CellIsRule(operator='equal', formula=['"BUY ZONE"'], stopIfTrue=False, fill=fill_green, font=font_green)
    rule_overvalued = CellIsRule(operator='equal', formula=['"OVERVALUED"'], stopIfTrue=False, fill=fill_red, font=font_red)
    rule_waiting = CellIsRule(operator='equal', formula=['"WAITING"'], stopIfTrue=False, fill=fill_yellow, font=font_yellow)
    ws_watch.conditional_formatting.add("J5:J20", rule_buy_zone)
    ws_watch.conditional_formatting.add("J5:J20", rule_overvalued)
    ws_watch.conditional_formatting.add("J5:J20", rule_waiting)

    # Auto-adjust column widths across all sheets
    for ws in [ws_dash, ws_holdings, ws_trades, ws_div, ws_watch, ws_settings]:
        for col in ws.columns:
            max_len = 0
            col_letter = get_column_letter(col[0].column)
            for cell in col:
                if cell.row in [2, 3] and ws.title in ["📊 Dashboard", "📈 Holdings", "📝 Trade Log", "💵 Dividends", "🎯 Watchlist"]:
                    continue
                if cell.value is not None:
                    val_str = str(cell.value)
                    if len(val_str) > max_len and not val_str.startswith("="):
                        max_len = len(val_str)
            ws.column_dimensions[col_letter].width = max(max_len + 4, 12)

    # Specific fine-tuning for dashboard
    ws_dash.column_dimensions["A"].width = 3
    ws_dash.column_dimensions["B"].width = 24
    ws_dash.column_dimensions["C"].width = 18
    ws_dash.column_dimensions["D"].width = 24
    ws_dash.column_dimensions["E"].width = 18
    ws_dash.column_dimensions["F"].width = 24
    ws_dash.column_dimensions["G"].width = 24
    ws_dash.column_dimensions["H"].width = 46
    ws_dash.column_dimensions["I"].width = 16

    # Reorder sheets so Dashboard is first
    wb._sheets = [
        wb["📊 Dashboard"],
        wb["📈 Holdings"],
        wb["📝 Trade Log"],
        wb["💵 Dividends"],
        wb["🎯 Watchlist"],
        wb["⚙️ Settings"]
    ]
    wb.active = wb["📊 Dashboard"]

    # Save workbook
    wb.save(filename)
    print(f"Successfully generated: {os.path.abspath(filename)}")

if __name__ == "__main__":
    create_stock_portfolio_workbook()
