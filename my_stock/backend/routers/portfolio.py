from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import json
import os
import yfinance as yf

router = APIRouter(prefix="/api/portfolio", tags=["Portfolio"])

DATA_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "portfolio_data.json")

def load_data() -> dict:
    if not os.path.exists(DATA_FILE):
        return {"open_holdings": [], "bonds": [], "closed_trades": [], "intraday_trades": [], "ipos": []}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data: dict):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

class StockCreate(BaseModel):
    name: str
    symbol: Optional[str] = ""
    sector: str
    shares: float
    avg_buy_price: float
    charges: Optional[float] = 0.0
    cmp: Optional[float] = None
    target_price: Optional[float] = None
    category: Optional[str] = "Core / Long Term"
    notes: Optional[str] = ""

class StockUpdate(BaseModel):
    name: Optional[str] = None
    symbol: Optional[str] = None
    sector: Optional[str] = None
    shares: Optional[float] = None
    avg_buy_price: Optional[float] = None
    charges: Optional[float] = None
    cmp: Optional[float] = None
    target_price: Optional[float] = None
    category: Optional[str] = None
    notes: Optional[str] = None

class BondCreate(BaseModel):
    issuer: str
    security_type: Optional[str] = "Secured NCD"
    units: int
    face_value: float = 10000.0
    coupon_rate: float = 12.0
    payout_frequency: str = "Monthly"
    payout_day: str = "1st of Every Month"
    purchase_date: Optional[str] = "2024-08-01"
    maturity_date: Optional[str] = "2029-08-01"
    rating: Optional[str] = "CRISIL BBB+"
    status: Optional[str] = "ACTIVE"
    notes: Optional[str] = ""

@router.get("")
def get_portfolio():
    """Returns complete portfolio analytics, open holdings with cost-based weights, bonds, and closed trades."""
    data = load_data()
    open_holdings = data.get("open_holdings", [])
    bonds = data.get("bonds", [])
    closed_trades = data.get("closed_trades", [])
    intraday_trades = data.get("intraday_trades", [])
    ipos = data.get("ipos", [])

    # Compute open holdings values
    total_open_cost = sum(h.get("cost_basis", (h["shares"] * h["avg_buy_price"] + h.get("charges", 0.0))) for h in open_holdings)
    total_open_value = 0.0
    total_open_div = 0.0

    enriched_holdings = []
    for h in open_holdings:
        shares = float(h.get("shares", 0))
        avg_buy = float(h.get("avg_buy_price", 0))
        charges = float(h.get("charges", 0))
        cost_basis = float(h.get("cost_basis", (shares * avg_buy) + charges))
        cmp = float(h.get("cmp", avg_buy)) if h.get("cmp") is not None else avg_buy
        curr_val = shares * cmp
        pnl = curr_val - cost_basis
        roi = (pnl / cost_basis * 100) if cost_basis > 0 else 0.0
        divs = float(h.get("dividends", 0.0))
        total_ret_with_div = pnl + divs
        weight_cost = (cost_basis / total_open_cost * 100) if total_open_cost > 0 else 0.0

        total_open_value += curr_val
        total_open_div += divs

        enriched_holdings.append({
            **h,
            "shares": shares,
            "avg_buy_price": avg_buy,
            "charges": charges,
            "cost_basis": round(cost_basis, 2),
            "cmp": round(cmp, 2),
            "current_value": round(curr_val, 2),
            "unrealized_pnl": round(pnl, 2),
            "unrealized_roi_pct": round(roi, 2),
            "dividends": round(divs, 2),
            "net_return_with_div": round(total_ret_with_div, 2),
            "portfolio_weight_cost_pct": round(weight_cost, 2)
        })

    total_unrealized_pnl = total_open_value - total_open_cost
    total_unrealized_roi = (total_unrealized_pnl / total_open_cost * 100) if total_open_cost > 0 else 0.0

    # Sector breakdown (Cost basis vs Market value)
    sector_map: Dict[str, Dict[str, Any]] = {}
    for h in enriched_holdings:
        sec = h.get("sector", "Other")
        if sec not in sector_map:
            sector_map[sec] = {"sector": sec, "holdings": 0, "invested": 0.0, "current_value": 0.0}
        sector_map[sec]["holdings"] += 1
        sector_map[sec]["invested"] += h["cost_basis"]
        sector_map[sec]["current_value"] += h["current_value"]

    sector_breakdown = []
    for sec, stats in sector_map.items():
        cost_pct = (stats["invested"] / total_open_cost * 100) if total_open_cost > 0 else 0.0
        mkt_pct = (stats["current_value"] / total_open_value * 100) if total_open_value > 0 else 0.0
        sector_breakdown.append({
            "sector": sec,
            "holdings": stats["holdings"],
            "invested": round(stats["invested"], 2),
            "current_value": round(stats["current_value"], 2),
            "cost_allocation_pct": round(cost_pct, 2),
            "market_allocation_pct": round(mkt_pct, 2)
        })
    sector_breakdown.sort(key=lambda x: x["invested"], reverse=True)

    # Realized Closed Trades Profit
    total_realized_profit = sum(float(t.get("profit", 0.0)) for t in closed_trades)
    total_closed_cost = sum(float(t.get("cost_paid", 0.0)) for t in closed_trades)
    closed_win_count = sum(1 for t in closed_trades if float(t.get("profit", 0.0)) > 0)

    # Intraday
    total_intraday_pnl = sum(float(i.get("pnl", 0.0)) for i in intraday_trades)

    # Dividends
    total_dividends = 840.80  # FY24, FY25, FY26 total

    # Net Profit
    total_net_profit = total_realized_profit + total_dividends + total_intraday_pnl
    total_capital_deployed = total_closed_cost + total_open_cost
    all_time_roi = (total_net_profit / total_capital_deployed * 100) if total_capital_deployed > 0 else 0.0

    # Bonds Summary
    total_bonds_invested = sum(float(b.get("total_invested", 0.0)) for b in bonds)
    monthly_bond_interest = sum(float(b.get("monthly_interest", 0.0)) for b in bonds)
    annual_bond_interest = monthly_bond_interest * 12

    return {
        "kpis": {
            "stocks_invested_cost": round(total_open_cost, 2),
            "stocks_current_value": round(total_open_value, 2),
            "unrealized_pnl": round(total_unrealized_pnl, 2),
            "unrealized_roi_pct": round(total_unrealized_roi, 2),
            "bonds_invested": round(total_bonds_invested, 2),
            "monthly_bond_interest": round(monthly_bond_interest, 2),
            "annual_bond_interest": round(annual_bond_interest, 2),
            "total_combined_capital": round(total_open_cost + total_bonds_invested, 2),
            "annual_passive_income": round(annual_bond_interest + total_dividends, 2),
            "realized_profit_closed": round(total_realized_profit, 2),
            "total_dividends_earned": round(total_dividends, 2),
            "intraday_net_pnl": round(total_intraday_pnl, 2),
            "total_net_profit_all_time": round(total_net_profit, 2),
            "all_time_roi_pct": round(all_time_roi, 2),
            "active_stock_positions": len(open_holdings),
            "closed_winning_trades": closed_win_count,
            "groww_wallet_balance": data.get("groww_wallet_balance", -57042.41)
        },
        "open_holdings": enriched_holdings,
        "sector_breakdown": sector_breakdown,
        "bonds": bonds,
        "closed_trades": closed_trades,
        "intraday_trades": intraday_trades,
        "ipos": ipos,
        "broker": "Groww"
    }

@router.post("/holdings")
def add_holding(stock: StockCreate):
    """Add a new stock position to Open Holdings."""
    data = load_data()
    open_holdings = data.get("open_holdings", [])
    new_id = max([h.get("id", 0) for h in open_holdings], default=0) + 1

    cost_basis = round((stock.shares * stock.avg_buy_price) + (stock.charges or 0.0), 2)
    cmp_val = stock.cmp if stock.cmp is not None else stock.avg_buy_price

    new_stock = {
        "id": new_id,
        "name": stock.name.strip(),
        "symbol": stock.symbol.strip() if stock.symbol else f"{stock.name.upper().replace(' ', '')}.NS",
        "sector": stock.sector.strip(),
        "shares": stock.shares,
        "avg_buy_price": stock.avg_buy_price,
        "charges": stock.charges or 0.0,
        "cost_basis": cost_basis,
        "cmp": cmp_val,
        "dividends": 0.0,
        "target_price": stock.target_price,
        "category": stock.category or "Core / Long Term",
        "notes": stock.notes or f"Bought via Groww"
    }
    open_holdings.append(new_stock)
    data["open_holdings"] = open_holdings
    save_data(data)
    return {"message": f"Successfully added {stock.name}", "stock": new_stock}

@router.put("/holdings/{holding_id}")
def update_holding(holding_id: int, update: StockUpdate):
    """Update details or CMP of an existing stock."""
    data = load_data()
    open_holdings = data.get("open_holdings", [])

    target_idx = None
    for idx, h in enumerate(open_holdings):
        if h.get("id") == holding_id:
            target_idx = idx
            break

    if target_idx is None:
        raise HTTPException(status_code=404, detail="Stock holding not found")

    curr = open_holdings[target_idx]
    if update.name is not None: curr["name"] = update.name.strip()
    if update.symbol is not None: curr["symbol"] = update.symbol.strip()
    if update.sector is not None: curr["sector"] = update.sector.strip()
    if update.shares is not None: curr["shares"] = update.shares
    if update.avg_buy_price is not None: curr["avg_buy_price"] = update.avg_buy_price
    if update.charges is not None: curr["charges"] = update.charges
    if update.cmp is not None: curr["cmp"] = update.cmp
    if update.target_price is not None: curr["target_price"] = update.target_price
    if update.category is not None: curr["category"] = update.category
    if update.notes is not None: curr["notes"] = update.notes

    # Recalculate cost basis
    curr["cost_basis"] = round((curr["shares"] * curr["avg_buy_price"]) + curr.get("charges", 0.0), 2)
    open_holdings[target_idx] = curr
    data["open_holdings"] = open_holdings
    save_data(data)
    return {"message": "Stock updated successfully", "stock": curr}

@router.delete("/holdings/{holding_id}")
def delete_holding(holding_id: int):
    """Delete an open stock holding."""
    data = load_data()
    open_holdings = data.get("open_holdings", [])
    filtered = [h for h in open_holdings if h.get("id") != holding_id]

    if len(filtered) == len(open_holdings):
        raise HTTPException(status_code=404, detail="Stock holding not found")

    data["open_holdings"] = filtered
    save_data(data)
    return {"message": f"Deleted holding #{holding_id}"}

@router.post("/bonds")
def add_bond(bond: BondCreate):
    """Add a new corporate bond / NCD holding."""
    data = load_data()
    bonds = data.get("bonds", [])
    new_id = max([b.get("id", 0) for b in bonds], default=0) + 1

    total_invested = round(bond.units * bond.face_value, 2)
    monthly_int = round((total_invested * (bond.coupon_rate / 100)) / 12, 2)
    annual_int = round(monthly_int * 12, 2)

    new_bond = {
        "id": new_id,
        "issuer": bond.issuer.strip(),
        "security_type": bond.security_type or "Secured NCD",
        "units": bond.units,
        "face_value": bond.face_value,
        "total_invested": total_invested,
        "coupon_rate": bond.coupon_rate,
        "payout_frequency": bond.payout_frequency,
        "payout_day": bond.payout_day,
        "monthly_interest": monthly_int,
        "annual_interest": annual_int,
        "purchase_date": bond.purchase_date or "2024-08-01",
        "maturity_date": bond.maturity_date or "2029-08-01",
        "rating": bond.rating or "CRISIL BBB+",
        "status": bond.status or "ACTIVE",
        "notes": bond.notes or "Monthly interest payout"
    }
    bonds.append(new_bond)
    data["bonds"] = bonds
    save_data(data)
    return {"message": f"Successfully added bond {bond.issuer}", "bond": new_bond}

@router.post("/sync-cmp")
def sync_live_cmps():
    """Fetch real-time CMP quotes for all open stocks via yfinance and update the portfolio."""
    data = load_data()
    open_holdings = data.get("open_holdings", [])

    updated_count = 0
    errors = []

    for h in open_holdings:
        sym = h.get("symbol")
        if not sym:
            continue
        try:
            ticker = yf.Ticker(sym)
            quote = ticker.fast_info
            price = getattr(quote, "last_price", None) or getattr(quote, "regular_market_price", None)
            if price and price > 0:
                h["cmp"] = round(float(price), 2)
                updated_count += 1
        except Exception as e:
            errors.append(f"{sym}: {str(e)}")

    data["open_holdings"] = open_holdings
    save_data(data)
    return {
        "message": f"Successfully updated CMP for {updated_count} stocks.",
        "updated_count": updated_count,
        "errors": errors
    }
