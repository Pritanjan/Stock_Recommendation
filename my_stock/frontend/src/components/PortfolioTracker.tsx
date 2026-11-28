"use client";

import React, { useState, useEffect } from "react";
import {
  TrendingUp,
  TrendingDown,
  DollarSign,
  Plus,
  RefreshCw,
  Edit2,
  Trash2,
  Layers,
  PieChart,
  Calendar,
  Wallet,
  ShieldCheck,
  Zap,
  Award,
  ChevronDown,
  CheckCircle2,
  Clock,
  X
} from "lucide-react";
import { BACKEND_URL } from "@/config/api";

interface Holding {
  id: number;
  name: string;
  symbol: string;
  sector: string;
  shares: number;
  avg_buy_price: number;
  charges: number;
  cost_basis: number;
  cmp: number;
  current_value: number;
  unrealized_pnl: number;
  unrealized_roi_pct: number;
  dividends: number;
  net_return_with_div: number;
  portfolio_weight_cost_pct: number;
  target_price?: number;
  category: string;
  notes: string;
}

interface Bond {
  id: number;
  issuer: string;
  security_type: string;
  units: number;
  face_value: number;
  total_invested: number;
  coupon_rate: number;
  payout_frequency: string;
  payout_day: string;
  monthly_interest: number;
  annual_interest: number;
  purchase_date: string;
  maturity_date: string;
  rating: string;
  status: string;
  notes: string;
}

interface ClosedTrade {
  id: string;
  name: string;
  category: string;
  dop: string;
  dos: string;
  shares: number;
  cost_paid: number;
  sp_per_share: number;
  sp_gross: number;
  dp_charges: number;
  other_charges: number;
  price_got: number;
  profit: number;
  dividends: number;
  roi: number;
}

interface IntradayTrade {
  id: string;
  date: string;
  stock: string;
  pnl: number;
  result: string;
  broker: string;
  notes: string;
}

interface SectorStat {
  sector: string;
  holdings: number;
  invested: number;
  current_value: number;
  cost_allocation_pct: number;
  market_allocation_pct: number;
}

interface PortfolioData {
  kpis: {
    stocks_invested_cost: number;
    stocks_current_value: number;
    unrealized_pnl: number;
    unrealized_roi_pct: number;
    bonds_invested: number;
    monthly_bond_interest: number;
    annual_bond_interest: number;
    total_combined_capital: number;
    annual_passive_income: number;
    realized_profit_closed: number;
    total_dividends_earned: number;
    intraday_net_pnl: number;
    total_net_profit_all_time: number;
    all_time_roi_pct: number;
    active_stock_positions: number;
    closed_winning_trades: number;
    groww_wallet_balance: number;
  };
  open_holdings: Holding[];
  sector_breakdown: SectorStat[];
  bonds: Bond[];
  closed_trades: ClosedTrade[];
  intraday_trades: IntradayTrade[];
  ipos: Array<{
    date: string;
    company: string;
    amount: number;
    status: string;
    shares: number;
    profit: number;
    roi: number;
  }>;
  broker: string;
}

export const PortfolioTracker: React.FC = () => {
  const [data, setData] = useState<PortfolioData | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);
  const [isSyncing, setIsSyncing] = useState<boolean>(false);
  const [activeTab, setActiveTab] = useState<
    "dashboard" | "holdings" | "bonds" | "closed" | "intraday" | "dividends" | "ipos" | "ledger"
  >("dashboard");

  // Modals
  const [showAddStockModal, setShowAddStockModal] = useState<boolean>(false);
  const [editingStock, setEditingStock] = useState<Holding | null>(null);
  const [showAddBondModal, setShowAddBondModal] = useState<boolean>(false);

  // Form states
  const [stockForm, setStockForm] = useState({
    name: "",
    symbol: "",
    sector: "Metals & Mining",
    shares: 1,
    avg_buy_price: 100,
    charges: 2.5,
    cmp: 100,
    target_price: 150,
    category: "Core / Long Term",
    notes: ""
  });

  const [bondForm, setBondForm] = useState({
    issuer: "",
    security_type: "Secured NCD",
    units: 2,
    face_value: 10000,
    coupon_rate: 12.0,
    payout_frequency: "Monthly",
    payout_day: "1st of Every Month",
    maturity_date: "2029-08-01",
    rating: "CRISIL BBB+",
    notes: ""
  });

  const fetchPortfolio = async () => {
    try {
      const res = await fetch(`${BACKEND_URL}/api/portfolio`);
      if (res.ok) {
        const json = await res.json();
        setData(json);
      }
    } catch (e) {
      console.error("Failed to load portfolio:", e);
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    fetchPortfolio();
  }, []);

  const handleSyncCmp = async () => {
    setIsSyncing(true);
    try {
      const res = await fetch(`${BACKEND_URL}/api/portfolio/sync-cmp`, { method: "POST" });
      if (res.ok) {
        await fetchPortfolio();
      }
    } catch (e) {
      console.error("Failed to sync live quotes:", e);
    } finally {
      setIsSyncing(false);
    }
  };

  const handleAddStock = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const res = await fetch(`${BACKEND_URL}/api/portfolio/holdings`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(stockForm)
      });
      if (res.ok) {
        setShowAddStockModal(false);
        setStockForm({
          name: "",
          symbol: "",
          sector: "Metals & Mining",
          shares: 1,
          avg_buy_price: 100,
          charges: 2.5,
          cmp: 100,
          target_price: 150,
          category: "Core / Long Term",
          notes: ""
        });
        await fetchPortfolio();
      }
    } catch (e) {
      console.error("Failed to add stock:", e);
    }
  };

  const handleUpdateStock = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editingStock) return;
    try {
      const res = await fetch(`${BACKEND_URL}/api/portfolio/holdings/${editingStock.id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          cmp: editingStock.cmp,
          shares: editingStock.shares,
          avg_buy_price: editingStock.avg_buy_price,
          target_price: editingStock.target_price,
          notes: editingStock.notes
        })
      });
      if (res.ok) {
        setEditingStock(null);
        await fetchPortfolio();
      }
    } catch (e) {
      console.error("Failed to update stock:", e);
    }
  };

  const handleDeleteStock = async (id: number, name: string) => {
    if (!confirm(`Are you sure you want to remove ${name} from open holdings?`)) return;
    try {
      const res = await fetch(`${BACKEND_URL}/api/portfolio/holdings/${id}`, {
        method: "DELETE"
      });
      if (res.ok) {
        await fetchPortfolio();
      }
    } catch (e) {
      console.error("Failed to delete stock:", e);
    }
  };

  const handleAddBond = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const res = await fetch(`${BACKEND_URL}/api/portfolio/bonds`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(bondForm)
      });
      if (res.ok) {
        setShowAddBondModal(false);
        await fetchPortfolio();
      }
    } catch (e) {
      console.error("Failed to add bond:", e);
    }
  };

  if (isLoading) {
    return (
      <div className="flex flex-col items-center justify-center p-16 text-slate-400">
        <RefreshCw className="w-8 h-8 animate-spin text-emerald-500 mb-3" />
        <p className="text-sm">Loading your Groww stock & bond portfolio...</p>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="p-8 text-center text-rose-500 bg-rose-50 rounded-xl">
        Failed to load portfolio data. Please make sure the backend server is running on port 8000.
      </div>
    );
  }

  const kpis = data.kpis;

  return (
    <div className="w-full space-y-6">
      {/* Top Banner with Action Controls */}
      <div className="bg-gradient-to-r from-slate-900 via-slate-800 to-indigo-950 p-6 rounded-2xl text-white shadow-xl border border-slate-800">
        <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div>
            <div className="flex items-center gap-3">
              <h1 className="text-2xl font-bold tracking-tight">Groww Wealth & Portfolio Tracker</h1>
              <span className="px-2.5 py-0.5 text-xs font-semibold bg-emerald-500/20 text-emerald-400 border border-emerald-500/30 rounded-full flex items-center gap-1">
                <ShieldCheck className="w-3.5 h-3.5" /> Groww Broker Active
              </span>
            </div>
            <p className="text-sm text-slate-400 mt-1">
              Real-time Indian equities, corporate bonds (NCDs), swing trades, IPO flips, dividends & ledger.
            </p>
          </div>

          <div className="flex items-center flex-wrap gap-2.5">
            <button
              onClick={handleSyncCmp}
              disabled={isSyncing}
              className="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 rounded-lg text-sm font-medium flex items-center gap-2 transition disabled:opacity-50"
            >
              <RefreshCw className={`w-4 h-4 ${isSyncing ? "animate-spin text-emerald-400" : ""}`} />
              {isSyncing ? "Syncing Quotes..." : "Sync Live NSE Quotes"}
            </button>

            <button
              onClick={() => setShowAddStockModal(true)}
              className="px-4 py-2 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg text-sm font-medium flex items-center gap-1.5 shadow-md transition"
            >
              <Plus className="w-4 h-4" /> Add Stock
            </button>

            <button
              onClick={() => setShowAddBondModal(true)}
              className="px-4 py-2 bg-indigo-600 hover:bg-indigo-500 text-white rounded-lg text-sm font-medium flex items-center gap-1.5 shadow-md transition"
            >
              <Plus className="w-4 h-4" /> Add Bond
            </button>
          </div>
        </div>

        {/* Tab Switcher */}
        <div className="flex items-center gap-1 mt-6 overflow-x-auto border-t border-slate-700/60 pt-4 scrollbar-none">
          {[
            { key: "dashboard", label: "📊 Dashboard", count: null },
            { key: "holdings", label: "📈 Open Holdings", count: data.open_holdings.length },
            { key: "bonds", label: "🏛️ Bonds & Fixed Income", count: data.bonds.length },
            { key: "closed", label: "💰 Closed Trades", count: data.closed_trades.length },
            { key: "intraday", label: "⚡ Intraday", count: data.intraday_trades.length },
            { key: "dividends", label: "💵 Dividends", count: "₹840.80" },
            { key: "ipos", label: "🚀 IPOs", count: data.ipos.length },
            { key: "ledger", label: "🏦 Groww Cashbook", count: null }
          ].map((tab) => (
            <button
              key={tab.key}
              onClick={() => setActiveTab(tab.key as any)}
              className={`px-3.5 py-1.5 rounded-lg text-xs font-semibold whitespace-nowrap transition flex items-center gap-1.5 ${
                activeTab === tab.key
                  ? "bg-emerald-500 text-white shadow-sm"
                  : "text-slate-300 hover:bg-slate-800 hover:text-white"
              }`}
            >
              {tab.label}
              {tab.count !== null && (
                <span className="px-1.5 py-0.2 bg-black/25 text-white text-[10px] rounded-full">
                  {tab.count}
                </span>
              )}
            </button>
          ))}
        </div>
      </div>

      {/* TAB 1: EXECUTIVE DASHBOARD */}
      {activeTab === "dashboard" && (
        <div className="space-y-6">
          {/* KPI Grid */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
              <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 block">Stocks Invested (Cost)</span>
              <p className="text-xl font-bold text-slate-900 mt-1">₹{kpis.stocks_invested_cost.toLocaleString("en-IN")}</p>
              <span className="text-xs text-slate-500 mt-0.5 block">{kpis.active_stock_positions} open stock positions</span>
            </div>

            <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
              <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 block">Stocks Current Value</span>
              <p className="text-xl font-bold text-slate-900 mt-1">₹{kpis.stocks_current_value.toLocaleString("en-IN")}</p>
              <div className="flex items-center gap-1.5 mt-0.5">
                <span className={`text-xs font-semibold flex items-center ${kpis.unrealized_pnl >= 0 ? "text-emerald-600" : "text-rose-600"}`}>
                  {kpis.unrealized_pnl >= 0 ? <TrendingUp className="w-3.5 h-3.5 inline mr-0.5" /> : <TrendingDown className="w-3.5 h-3.5 inline mr-0.5" />}
                  ₹{kpis.unrealized_pnl >= 0 ? "+" : ""}{kpis.unrealized_pnl.toLocaleString("en-IN")} ({kpis.unrealized_roi_pct}%)
                </span>
              </div>
            </div>

            <div className="bg-indigo-50/70 p-4 rounded-xl border border-indigo-200 shadow-sm">
              <span className="text-[11px] font-bold uppercase tracking-wider text-indigo-700 block">Bonds Invested (Cost)</span>
              <p className="text-xl font-bold text-indigo-950 mt-1">₹{kpis.bonds_invested.toLocaleString("en-IN")}</p>
              <span className="text-xs font-semibold text-indigo-600 mt-0.5 block">
                ₹{kpis.monthly_bond_interest.toLocaleString("en-IN")}/mo passive cash
              </span>
            </div>

            <div className="bg-emerald-50/70 p-4 rounded-xl border border-emerald-200 shadow-sm">
              <span className="text-[11px] font-bold uppercase tracking-wider text-emerald-800 block">Total Net Profit (All-Time)</span>
              <p className="text-xl font-bold text-emerald-950 mt-1">₹{kpis.total_net_profit_all_time.toLocaleString("en-IN")}</p>
              <span className="text-xs font-semibold text-emerald-700 mt-0.5 block">
                ROI: {kpis.all_time_roi_pct}% all-time
              </span>
            </div>

            <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
              <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 block">Realized Trade Profit</span>
              <p className="text-xl font-bold text-emerald-600 mt-1">+₹{kpis.realized_profit_closed.toLocaleString("en-IN")}</p>
              <span className="text-xs text-slate-500 mt-0.5 block">{kpis.closed_winning_trades} / 12 profitable exits</span>
            </div>

            <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
              <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 block">Total Dividends Earned</span>
              <p className="text-xl font-bold text-emerald-600 mt-1">+₹{kpis.total_dividends_earned.toLocaleString("en-IN")}</p>
              <span className="text-xs text-slate-500 mt-0.5 block">Across FY24, FY25 & FY26</span>
            </div>

            <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
              <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 block">Intraday Net P&L</span>
              <p className="text-xl font-bold text-rose-600 mt-1">₹{kpis.intraday_net_pnl.toLocaleString("en-IN")}</p>
              <span className="text-xs text-slate-500 mt-0.5 block">Across 8 executed day trades</span>
            </div>

            <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
              <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 block">Groww Wallet Cash</span>
              <p className="text-xl font-bold text-slate-800 mt-1">₹{kpis.groww_wallet_balance.toLocaleString("en-IN")}</p>
              <span className="text-xs text-slate-500 mt-0.5 block">Net ledger balance</span>
            </div>
          </div>

          {/* Sector Allocation Breakdown (Calculated from Cost Basis!) */}
          <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
            <div className="flex items-center justify-between mb-4">
              <div>
                <h3 className="text-base font-bold text-slate-900">Sector Allocation (Cost-Basis Weighting)</h3>
                <p className="text-xs text-slate-500">
                  Calculated strictly from your actual invested capital (Total Price Paid), not market fluctuations.
                </p>
              </div>
              <span className="text-xs font-semibold px-2 py-1 bg-slate-100 text-slate-700 rounded-md">
                100% Capital Accounted
              </span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {data.sector_breakdown.map((sec) => (
                <div key={sec.sector} className="p-3.5 bg-slate-50 rounded-xl border border-slate-200/80">
                  <div className="flex items-center justify-between text-xs font-semibold text-slate-800 mb-1.5">
                    <span className="flex items-center gap-1.5">
                      <span className="w-2 h-2 rounded-full bg-emerald-500"></span>
                      {sec.sector} ({sec.holdings} {sec.holdings === 1 ? "stock" : "stocks"})
                    </span>
                    <span className="font-bold text-slate-900">
                      ₹{sec.invested.toLocaleString("en-IN")} ({sec.cost_allocation_pct}%)
                    </span>
                  </div>
                  <div className="w-full bg-slate-200 h-2 rounded-full overflow-hidden">
                    <div
                      className="bg-emerald-600 h-2 rounded-full transition-all duration-500"
                      style={{ width: `${Math.min(sec.cost_allocation_pct, 100)}%` }}
                    />
                  </div>
                  <div className="flex justify-between items-center text-[10px] text-slate-500 mt-1.5">
                    <span>Current Value: ₹{sec.current_value.toLocaleString("en-IN")}</span>
                    <span>Market Weight: {sec.market_allocation_pct}%</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* TAB 2: OPEN HOLDINGS (Active Stocks) */}
      {activeTab === "holdings" && (
        <div className="space-y-4">
          <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
            <div className="p-4 bg-slate-50 border-b border-slate-200 flex flex-col sm:flex-row justify-between items-start sm:items-center gap-3">
              <div>
                <h3 className="text-base font-bold text-slate-900">Active Stock Holdings</h3>
                <p className="text-xs text-slate-500">
                  {data.open_holdings.length} stocks currently held in Groww account. Click Edit to update CMP or shares.
                </p>
              </div>
              <button
                onClick={() => setShowAddStockModal(true)}
                className="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg text-xs font-semibold flex items-center gap-1 transition"
              >
                <Plus className="w-3.5 h-3.5" /> Add New Stock
              </button>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs border-collapse">
                <thead>
                  <tr className="bg-slate-900 text-white uppercase text-[10px] tracking-wider font-semibold">
                    <th className="p-3 text-center">#</th>
                    <th className="p-3">Company</th>
                    <th className="p-3">Sector</th>
                    <th className="p-3 text-right">Shares</th>
                    <th className="p-3 text-right">Avg Buy</th>
                    <th className="p-3 text-right">Cost (Paid)</th>
                    <th className="p-3 text-right bg-slate-800 text-emerald-400">Current Price</th>
                    <th className="p-3 text-right">Current Value</th>
                    <th className="p-3 text-right">Unrealized P&L</th>
                    <th className="p-3 text-right">Return %</th>
                    <th className="p-3 text-right">Cost Weight</th>
                    <th className="p-3 text-center">Actions</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {data.open_holdings.map((h, idx) => (
                    <tr key={h.id} className={idx % 2 === 0 ? "bg-white hover:bg-slate-50" : "bg-slate-50/50 hover:bg-slate-100/70"}>
                      <td className="p-3 text-center text-slate-400 font-mono">{idx + 1}</td>
                      <td className="p-3">
                        <div className="font-bold text-slate-900">{h.name}</div>
                        <div className="text-[10px] text-slate-500 font-mono">{h.symbol}</div>
                      </td>
                      <td className="p-3 text-slate-600">{h.sector}</td>
                      <td className="p-3 text-right font-semibold text-slate-900">{h.shares}</td>
                      <td className="p-3 text-right text-slate-700">₹{h.avg_buy_price.toLocaleString("en-IN")}</td>
                      <td className="p-3 text-right font-semibold text-slate-900">₹{h.cost_basis.toLocaleString("en-IN")}</td>
                      <td className="p-3 text-right font-bold text-emerald-700 bg-emerald-50/50">
                        ₹{h.cmp.toLocaleString("en-IN")}
                      </td>
                      <td className="p-3 text-right font-bold text-slate-900">₹{h.current_value.toLocaleString("en-IN")}</td>
                      <td className={`p-3 text-right font-bold ${h.unrealized_pnl >= 0 ? "text-emerald-600" : "text-rose-600"}`}>
                        {h.unrealized_pnl >= 0 ? "+" : ""}₹{h.unrealized_pnl.toLocaleString("en-IN")}
                      </td>
                      <td className="p-3 text-right">
                        <span
                          className={`px-1.5 py-0.5 rounded text-[11px] font-bold ${
                            h.unrealized_roi_pct >= 0 ? "bg-emerald-100 text-emerald-800" : "bg-rose-100 text-rose-800"
                          }`}
                        >
                          {h.unrealized_roi_pct >= 0 ? "+" : ""}{h.unrealized_roi_pct}%
                        </span>
                      </td>
                      <td className="p-3 text-right font-mono font-semibold text-slate-800">
                        {h.portfolio_weight_cost_pct}%
                      </td>
                      <td className="p-3 text-center">
                        <div className="flex items-center justify-center gap-1.5">
                          <button
                            onClick={() => setEditingStock(h)}
                            className="p-1 hover:bg-slate-200 text-slate-600 rounded transition"
                            title="Edit Stock"
                          >
                            <Edit2 className="w-3.5 h-3.5" />
                          </button>
                          <button
                            onClick={() => handleDeleteStock(h.id, h.name)}
                            className="p-1 hover:bg-rose-100 text-rose-600 rounded transition"
                            title="Delete Stock"
                          >
                            <Trash2 className="w-3.5 h-3.5" />
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
                <tfoot>
                  <tr className="bg-slate-900 text-white font-bold text-xs border-t-2 border-slate-900">
                    <td colSpan={3} className="p-3 text-center uppercase tracking-wider">TOTAL OPEN PORTFOLIO</td>
                    <td className="p-3 text-right">
                      {data.open_holdings.reduce((sum, h) => sum + h.shares, 0)}
                    </td>
                    <td className="p-3 text-right">—</td>
                    <td className="p-3 text-right font-mono text-emerald-400">
                      ₹{kpis.stocks_invested_cost.toLocaleString("en-IN")}
                    </td>
                    <td className="p-3 text-right bg-slate-800">—</td>
                    <td className="p-3 text-right font-mono text-emerald-400">
                      ₹{kpis.stocks_current_value.toLocaleString("en-IN")}
                    </td>
                    <td className="p-3 text-right font-mono text-emerald-400">
                      +₹{kpis.unrealized_pnl.toLocaleString("en-IN")}
                    </td>
                    <td className="p-3 text-right text-emerald-400">
                      +{kpis.unrealized_roi_pct}%
                    </td>
                    <td className="p-3 text-right font-mono text-emerald-400">100.00%</td>
                    <td className="p-3 text-center">—</td>
                  </tr>
                </tfoot>
              </table>
            </div>
          </div>
        </div>
      )}

      {/* TAB 3: 🏛️ BONDS & FIXED INCOME */}
      {activeTab === "bonds" && (
        <div className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="bg-indigo-900 text-white p-5 rounded-2xl shadow-sm border border-indigo-800">
              <span className="text-xs uppercase font-bold text-indigo-300 block">Total Bonds Invested</span>
              <p className="text-2xl font-bold mt-1">₹{kpis.bonds_invested.toLocaleString("en-IN")}</p>
              <span className="text-xs text-indigo-200 mt-1 block">Capital locked in Secured NCDs</span>
            </div>

            <div className="bg-white p-5 rounded-2xl shadow-sm border border-slate-200">
              <span className="text-xs uppercase font-bold text-slate-500 block">Monthly Passive Interest</span>
              <p className="text-2xl font-bold text-indigo-600 mt-1">₹{kpis.monthly_bond_interest.toLocaleString("en-IN")} / mo</p>
              <span className="text-xs text-slate-500 mt-1 block">Credited on 1st of every month</span>
            </div>

            <div className="bg-white p-5 rounded-2xl shadow-sm border border-slate-200">
              <span className="text-xs uppercase font-bold text-slate-500 block">Annual Interest Income</span>
              <p className="text-2xl font-bold text-emerald-600 mt-1">₹{kpis.annual_bond_interest.toLocaleString("en-IN")} / yr</p>
              <span className="text-xs text-slate-500 mt-1 block">12.00% p.a. fixed return</span>
            </div>

            <div className="bg-white p-5 rounded-2xl shadow-sm border border-slate-200">
              <span className="text-xs uppercase font-bold text-slate-500 block">Maturity Date</span>
              <p className="text-2xl font-bold text-slate-900 mt-1">Aug 2029</p>
              <span className="text-xs text-slate-500 mt-1 block">Full Principal Redemption</span>
            </div>
          </div>

          {/* Master Holdings */}
          <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
            <div className="p-4 bg-slate-50 border-b border-slate-200 flex justify-between items-center">
              <div>
                <h3 className="text-base font-bold text-slate-900">Corporate Bond Holdings</h3>
                <p className="text-xs text-slate-500">Fixed monthly cash flows from institutional NCDs.</p>
              </div>
              <button
                onClick={() => setShowAddBondModal(true)}
                className="px-3 py-1.5 bg-indigo-600 hover:bg-indigo-500 text-white rounded-lg text-xs font-semibold flex items-center gap-1 transition"
              >
                <Plus className="w-3.5 h-3.5" /> Add Bond
              </button>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs border-collapse">
                <thead>
                  <tr className="bg-indigo-950 text-white uppercase text-[10px] tracking-wider font-semibold">
                    <th className="p-3">Bond ID</th>
                    <th className="p-3">Issuer Name</th>
                    <th className="p-3">Security Series</th>
                    <th className="p-3 text-right">Units</th>
                    <th className="p-3 text-right">Face Value</th>
                    <th className="p-3 text-right">Total Cost</th>
                    <th className="p-3 text-right">Coupon Rate</th>
                    <th className="p-3 text-center">Payout Day</th>
                    <th className="p-3 text-right text-emerald-400">Monthly Interest</th>
                    <th className="p-3 text-center">Maturity Date</th>
                    <th className="p-3 text-center">Rating</th>
                    <th className="p-3 text-center">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {data.bonds.map((b) => (
                    <tr key={b.id} className="bg-white hover:bg-slate-50">
                      <td className="p-3 font-mono font-semibold text-slate-500">BND-0{b.id}</td>
                      <td className="p-3 font-bold text-slate-900">{b.issuer}</td>
                      <td className="p-3 text-slate-600">{b.security_type}</td>
                      <td className="p-3 text-right font-semibold text-slate-900">{b.units}</td>
                      <td className="p-3 text-right text-slate-700">₹{b.face_value.toLocaleString("en-IN")}</td>
                      <td className="p-3 text-right font-bold text-slate-900">₹{b.total_invested.toLocaleString("en-IN")}</td>
                      <td className="p-3 text-right font-semibold text-indigo-700">{b.coupon_rate}% p.a.</td>
                      <td className="p-3 text-center text-slate-700">{b.payout_day}</td>
                      <td className="p-3 text-right font-bold text-emerald-600">₹{b.monthly_interest.toLocaleString("en-IN")}</td>
                      <td className="p-3 text-center font-mono text-slate-700">{b.maturity_date}</td>
                      <td className="p-3 text-center">
                        <span className="px-2 py-0.5 bg-indigo-50 text-indigo-700 border border-indigo-200 rounded text-[10px] font-semibold">
                          {b.rating}
                        </span>
                      </td>
                      <td className="p-3 text-center">
                        <span className="px-2 py-0.5 bg-emerald-100 text-emerald-800 rounded text-[10px] font-semibold">
                          {b.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {/* TAB 4: CLOSED TRADES */}
      {activeTab === "closed" && (
        <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
          <div className="p-4 bg-slate-50 border-b border-slate-200 flex justify-between items-center">
            <div>
              <h3 className="text-base font-bold text-slate-900">Realized Closed Positions & IPO Flips</h3>
              <p className="text-xs text-slate-500">12 completed profitable trade exits through Groww.</p>
            </div>
            <span className="text-xs font-bold text-emerald-700 px-3 py-1 bg-emerald-50 border border-emerald-200 rounded-lg">
              100% Win Rate (+₹{kpis.realized_profit_closed.toLocaleString("en-IN")})
            </span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs border-collapse">
              <thead>
                <tr className="bg-slate-900 text-white uppercase text-[10px] tracking-wider font-semibold">
                  <th className="p-3">Trade ID</th>
                  <th className="p-3">Stock / Scrip</th>
                  <th className="p-3">Category</th>
                  <th className="p-3 text-center">DOP</th>
                  <th className="p-3 text-center">DOS</th>
                  <th className="p-3 text-right">Shares</th>
                  <th className="p-3 text-right">Cost Paid</th>
                  <th className="p-3 text-right">Gross SP</th>
                  <th className="p-3 text-right">Groww DP</th>
                  <th className="p-3 text-right">Net Got</th>
                  <th className="p-3 text-right">Realized Profit</th>
                  <th className="p-3 text-right">ROI %</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {data.closed_trades.map((t, idx) => (
                  <tr key={t.id} className={idx % 2 === 0 ? "bg-white" : "bg-slate-50/50"}>
                    <td className="p-3 font-mono font-semibold text-slate-500">{t.id}</td>
                    <td className="p-3 font-bold text-slate-900">{t.name}</td>
                    <td className="p-3 text-slate-600">{t.category}</td>
                    <td className="p-3 text-center font-mono text-slate-500">{t.dop}</td>
                    <td className="p-3 text-center font-mono text-slate-500">{t.dos}</td>
                    <td className="p-3 text-right">{t.shares}</td>
                    <td className="p-3 text-right">₹{t.cost_paid.toLocaleString("en-IN")}</td>
                    <td className="p-3 text-right">₹{t.sp_gross.toLocaleString("en-IN")}</td>
                    <td className="p-3 text-right font-mono text-rose-600">₹{t.dp_charges}</td>
                    <td className="p-3 text-right font-semibold">₹{t.price_got.toLocaleString("en-IN")}</td>
                    <td className="p-3 text-right font-bold text-emerald-600">+₹{t.profit.toLocaleString("en-IN")}</td>
                    <td className="p-3 text-right">
                      <span className="px-1.5 py-0.5 rounded text-[11px] font-bold bg-emerald-100 text-emerald-800">
                        +{t.roi}%
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* TAB 5: INTRADAY */}
      {activeTab === "intraday" && (
        <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
          <div className="p-4 bg-slate-50 border-b border-slate-200 flex justify-between items-center">
            <div>
              <h3 className="text-base font-bold text-slate-900">Intraday Trading Execution Log</h3>
              <p className="text-xs text-slate-500">Day trades executed via Groww.</p>
            </div>
            <span className="text-xs font-bold text-rose-700 px-3 py-1 bg-rose-50 border border-rose-200 rounded-lg">
              Total Intraday P&L: ₹{kpis.intraday_net_pnl.toLocaleString("en-IN")}
            </span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs border-collapse">
              <thead>
                <tr className="bg-slate-900 text-white uppercase text-[10px] tracking-wider font-semibold">
                  <th className="p-3">Trade ID</th>
                  <th className="p-3 text-center">Execution Date</th>
                  <th className="p-3">Stock Name</th>
                  <th className="p-3 text-right">Net P&L (₹)</th>
                  <th className="p-3 text-center">Outcome</th>
                  <th className="p-3 text-center">Broker</th>
                  <th className="p-3">Remarks / Strategy</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {data.intraday_trades.map((item, idx) => (
                  <tr key={item.id} className={idx % 2 === 0 ? "bg-white" : "bg-slate-50/50"}>
                    <td className="p-3 font-mono font-semibold text-slate-500">{item.id}</td>
                    <td className="p-3 text-center font-mono text-slate-500">{item.date}</td>
                    <td className="p-3 font-bold text-slate-900">{item.stock}</td>
                    <td className={`p-3 text-right font-bold ${item.pnl >= 0 ? "text-emerald-600" : "text-rose-600"}`}>
                      {item.pnl >= 0 ? "+" : ""}₹{item.pnl.toLocaleString("en-IN")}
                    </td>
                    <td className="p-3 text-center">
                      <span
                        className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                          item.result === "WIN" ? "bg-emerald-100 text-emerald-800" : "bg-rose-100 text-rose-800"
                        }`}
                      >
                        {item.result}
                      </span>
                    </td>
                    <td className="p-3 text-center text-slate-600">{item.broker}</td>
                    <td className="p-3 text-slate-500 text-[11px]">{item.notes}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* TAB 6: DIVIDENDS */}
      {activeTab === "dividends" && (
        <div className="space-y-6">
          <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
            <h3 className="text-base font-bold text-slate-900 mb-2">Fiscal Year Dividend Income</h3>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="p-4 bg-emerald-50 rounded-xl border border-emerald-200">
                <span className="text-xs font-semibold text-emerald-700 block">FY 2024-25</span>
                <p className="text-xl font-bold text-emerald-950 mt-1">₹8.00</p>
                <span className="text-[11px] text-emerald-600">NALCO Q3 payout</span>
              </div>
              <div className="p-4 bg-emerald-50 rounded-xl border border-emerald-200">
                <span className="text-xs font-semibold text-emerald-700 block">FY 2025-26</span>
                <p className="text-xl font-bold text-emerald-950 mt-1">₹473.20</p>
                <span className="text-[11px] text-emerald-600">12 dividend payouts</span>
              </div>
              <div className="p-4 bg-emerald-50 rounded-xl border border-emerald-200">
                <span className="text-xs font-semibold text-emerald-700 block">FY 2026-27</span>
                <p className="text-xl font-bold text-emerald-950 mt-1">₹359.60</p>
                <span className="text-[11px] text-emerald-600">10 dividend payouts</span>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 7: IPOS */}
      {activeTab === "ipos" && (
        <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
          <div className="p-4 bg-slate-50 border-b border-slate-200 flex justify-between items-center">
            <div>
              <h3 className="text-base font-bold text-slate-900">IPO Applications & Listing Day Flips</h3>
              <p className="text-xs text-slate-500">Track all 4 IPO investments with 100% allotment.</p>
            </div>
            <span className="text-xs font-bold text-emerald-700 px-3 py-1 bg-emerald-50 border border-emerald-200 rounded-lg">
              Total Listing Profit: +₹19,144.61
            </span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs border-collapse">
              <thead>
                <tr className="bg-slate-900 text-white uppercase text-[10px] tracking-wider font-semibold">
                  <th className="p-3 text-center">Date</th>
                  <th className="p-3">Company Name</th>
                  <th className="p-3 text-right">Blocked Capital</th>
                  <th className="p-3 text-center">Status</th>
                  <th className="p-3 text-right">Shares</th>
                  <th className="p-3 text-right">Listing Profit</th>
                  <th className="p-3 text-right">Gain ROI</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {data.ipos.map((ipo) => (
                  <tr key={ipo.company} className="bg-white hover:bg-slate-50">
                    <td className="p-3 text-center font-mono text-slate-500">{ipo.date}</td>
                    <td className="p-3 font-bold text-slate-900">{ipo.company}</td>
                    <td className="p-3 text-right">₹{ipo.amount.toLocaleString("en-IN")}</td>
                    <td className="p-3 text-center">
                      <span className="px-2 py-0.5 bg-emerald-100 text-emerald-800 rounded font-semibold text-[10px]">
                        ✅ {ipo.status}
                      </span>
                    </td>
                    <td className="p-3 text-right font-semibold">{ipo.shares}</td>
                    <td className="p-3 text-right font-bold text-emerald-600">+₹{ipo.profit.toLocaleString("en-IN")}</td>
                    <td className="p-3 text-right font-bold text-emerald-700">+{ipo.roi}%</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* TAB 8: GROWW CASHBOOK */}
      {activeTab === "ledger" && (
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <div className="flex justify-between items-center">
            <div>
              <h3 className="text-base font-bold text-slate-900">Groww Trading Account Cashbook</h3>
              <p className="text-xs text-slate-500">Complete reconciliation of bank deposits (B to G) and withdrawals (G to B).</p>
            </div>
            <div className="p-3 bg-slate-100 rounded-xl text-right">
              <span className="text-[10px] uppercase font-bold text-slate-500 block">Current Wallet Position</span>
              <span className="text-lg font-bold text-slate-900">₹{kpis.groww_wallet_balance.toLocaleString("en-IN")}</span>
            </div>
          </div>
          <p className="text-xs text-slate-600 bg-slate-50 p-4 rounded-xl border border-slate-200">
            All 80 deposit and withdrawal entries are permanently logged in your Groww double-entry audit ledger.
          </p>
        </div>
      )}

      {/* MODAL: ADD NEW STOCK */}
      {showAddStockModal && (
        <div className="fixed inset-0 z-50 bg-black/60 flex items-center justify-center p-4">
          <div className="bg-white rounded-2xl shadow-2xl max-w-lg w-full p-6 border border-slate-200 animate-in fade-in zoom-in-95">
            <div className="flex justify-between items-center pb-3 border-b border-slate-200">
              <h3 className="text-lg font-bold text-slate-900 flex items-center gap-2">
                <Plus className="w-5 h-5 text-emerald-600" /> Add New Stock to Portfolio
              </h3>
              <button onClick={() => setShowAddStockModal(false)} className="text-slate-400 hover:text-slate-600">
                <X className="w-5 h-5" />
              </button>
            </div>

            <form onSubmit={handleAddStock} className="space-y-4 mt-4">
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Company Name</label>
                  <input
                    type="text"
                    required
                    value={stockForm.name}
                    onChange={(e) => setStockForm({ ...stockForm, name: e.target.value })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none"
                    placeholder="e.g. Infosys"
                  />
                </div>
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">NSE Symbol (optional)</label>
                  <input
                    type="text"
                    value={stockForm.symbol}
                    onChange={(e) => setStockForm({ ...stockForm, symbol: e.target.value })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none"
                    placeholder="e.g. INFY.NS"
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Sector</label>
                  <select
                    value={stockForm.sector}
                    onChange={(e) => setStockForm({ ...stockForm, sector: e.target.value })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none"
                  >
                    <option>Metals & Mining</option>
                    <option>Telecom / Networking</option>
                    <option>Financial Services & NBFC</option>
                    <option>Life Insurance</option>
                    <option>Apparel & Retail</option>
                    <option>IT Services & Software</option>
                    <option>Renewable Energy</option>
                    <option>Automotive & Ancillary</option>
                    <option>Oil & Gas / Energy</option>
                    <option>FMCG / Dairy</option>
                  </select>
                </div>
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Category</label>
                  <select
                    value={stockForm.category}
                    onChange={(e) => setStockForm({ ...stockForm, category: e.target.value })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none"
                  >
                    <option>Core / Long Term</option>
                    <option>Growth</option>
                    <option>Core / High Dividend</option>
                    <option>Swing Trade</option>
                    <option>Value / Auto</option>
                  </select>
                </div>
              </div>

              <div className="grid grid-cols-3 gap-3">
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Total Shares</label>
                  <input
                    type="number"
                    min="1"
                    required
                    value={stockForm.shares}
                    onChange={(e) => setStockForm({ ...stockForm, shares: parseFloat(e.target.value) || 0 })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none"
                  />
                </div>
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Avg Buy Price (₹)</label>
                  <input
                    type="number"
                    step="0.01"
                    required
                    value={stockForm.avg_buy_price}
                    onChange={(e) => setStockForm({ ...stockForm, avg_buy_price: parseFloat(e.target.value) || 0 })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none"
                  />
                </div>
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Charges (₹)</label>
                  <input
                    type="number"
                    step="0.01"
                    value={stockForm.charges}
                    onChange={(e) => setStockForm({ ...stockForm, charges: parseFloat(e.target.value) || 0 })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none"
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Current Price / CMP (₹)</label>
                  <input
                    type="number"
                    step="0.01"
                    value={stockForm.cmp}
                    onChange={(e) => setStockForm({ ...stockForm, cmp: parseFloat(e.target.value) || 0 })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none"
                  />
                </div>
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Target Price (₹)</label>
                  <input
                    type="number"
                    step="0.01"
                    value={stockForm.target_price}
                    onChange={(e) => setStockForm({ ...stockForm, target_price: parseFloat(e.target.value) || 0 })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none"
                  />
                </div>
              </div>

              <div>
                <label className="text-xs font-semibold text-slate-700 block mb-1">Notes / Thesis</label>
                <input
                  type="text"
                  value={stockForm.notes}
                  onChange={(e) => setStockForm({ ...stockForm, notes: e.target.value })}
                  className="w-full text-xs p-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none"
                  placeholder="e.g. Bought on Groww dip"
                />
              </div>

              <div className="pt-2 flex justify-end gap-2">
                <button
                  type="button"
                  onClick={() => setShowAddStockModal(false)}
                  className="px-4 py-2 border border-slate-300 text-slate-700 text-xs font-semibold rounded-lg hover:bg-slate-50 transition"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-5 py-2 bg-emerald-600 text-white text-xs font-semibold rounded-lg hover:bg-emerald-500 transition shadow-md"
                >
                  Save Stock to Portfolio
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* MODAL: EDIT STOCK */}
      {editingStock && (
        <div className="fixed inset-0 z-50 bg-black/60 flex items-center justify-center p-4">
          <div className="bg-white rounded-2xl shadow-2xl max-w-md w-full p-6 border border-slate-200">
            <div className="flex justify-between items-center pb-3 border-b border-slate-200">
              <h3 className="text-base font-bold text-slate-900">Update {editingStock.name}</h3>
              <button onClick={() => setEditingStock(null)} className="text-slate-400 hover:text-slate-600">
                <X className="w-5 h-5" />
              </button>
            </div>

            <form onSubmit={handleUpdateStock} className="space-y-4 mt-4">
              <div>
                <label className="text-xs font-semibold text-slate-700 block mb-1">Current Market Price (CMP ₹)</label>
                <input
                  type="number"
                  step="0.01"
                  required
                  value={editingStock.cmp}
                  onChange={(e) => setEditingStock({ ...editingStock, cmp: parseFloat(e.target.value) || 0 })}
                  className="w-full text-sm font-bold p-2.5 border border-emerald-500 bg-emerald-50/30 rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none"
                />
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Total Shares</label>
                  <input
                    type="number"
                    value={editingStock.shares}
                    onChange={(e) => setEditingStock({ ...editingStock, shares: parseFloat(e.target.value) || 0 })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg outline-none"
                  />
                </div>
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Avg Buy Price (₹)</label>
                  <input
                    type="number"
                    step="0.01"
                    value={editingStock.avg_buy_price}
                    onChange={(e) => setEditingStock({ ...editingStock, avg_buy_price: parseFloat(e.target.value) || 0 })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg outline-none"
                  />
                </div>
              </div>

              <div>
                <label className="text-xs font-semibold text-slate-700 block mb-1">Notes</label>
                <input
                  type="text"
                  value={editingStock.notes || ""}
                  onChange={(e) => setEditingStock({ ...editingStock, notes: e.target.value })}
                  className="w-full text-xs p-2.5 border border-slate-300 rounded-lg outline-none"
                />
              </div>

              <div className="pt-2 flex justify-end gap-2">
                <button
                  type="button"
                  onClick={() => setEditingStock(null)}
                  className="px-4 py-2 border border-slate-300 text-slate-700 text-xs font-semibold rounded-lg hover:bg-slate-50 transition"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-5 py-2 bg-emerald-600 text-white text-xs font-semibold rounded-lg hover:bg-emerald-500 transition shadow-md"
                >
                  Update Stock
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* MODAL: ADD BOND */}
      {showAddBondModal && (
        <div className="fixed inset-0 z-50 bg-black/60 flex items-center justify-center p-4">
          <div className="bg-white rounded-2xl shadow-2xl max-w-lg w-full p-6 border border-slate-200">
            <div className="flex justify-between items-center pb-3 border-b border-slate-200">
              <h3 className="text-lg font-bold text-indigo-950 flex items-center gap-2">
                <Plus className="w-5 h-5 text-indigo-600" /> Add Corporate Bond / NCD
              </h3>
              <button onClick={() => setShowAddBondModal(false)} className="text-slate-400 hover:text-slate-600">
                <X className="w-5 h-5" />
              </button>
            </div>

            <form onSubmit={handleAddBond} className="space-y-4 mt-4">
              <div>
                <label className="text-xs font-semibold text-slate-700 block mb-1">Issuer / Company Name</label>
                <input
                  type="text"
                  required
                  value={bondForm.issuer}
                  onChange={(e) => setBondForm({ ...bondForm, issuer: e.target.value })}
                  className="w-full text-xs p-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none"
                  placeholder="e.g. Indel Money Pvt. Ltd."
                />
              </div>

              <div className="grid grid-cols-3 gap-3">
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Units (Bonds)</label>
                  <input
                    type="number"
                    min="1"
                    required
                    value={bondForm.units}
                    onChange={(e) => setBondForm({ ...bondForm, units: parseInt(e.target.value) || 1 })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg outline-none"
                  />
                </div>
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Face Value (₹)</label>
                  <input
                    type="number"
                    required
                    value={bondForm.face_value}
                    onChange={(e) => setBondForm({ ...bondForm, face_value: parseFloat(e.target.value) || 10000 })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg outline-none"
                  />
                </div>
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Coupon Rate (% p.a.)</label>
                  <input
                    type="number"
                    step="0.1"
                    required
                    value={bondForm.coupon_rate}
                    onChange={(e) => setBondForm({ ...bondForm, coupon_rate: parseFloat(e.target.value) || 12 })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg outline-none"
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Payout Day</label>
                  <input
                    type="text"
                    value={bondForm.payout_day}
                    onChange={(e) => setBondForm({ ...bondForm, payout_day: e.target.value })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg outline-none"
                    placeholder="1st of Every Month"
                  />
                </div>
                <div>
                  <label className="text-xs font-semibold text-slate-700 block mb-1">Maturity Date</label>
                  <input
                    type="date"
                    value={bondForm.maturity_date}
                    onChange={(e) => setBondForm({ ...bondForm, maturity_date: e.target.value })}
                    className="w-full text-xs p-2.5 border border-slate-300 rounded-lg outline-none"
                  />
                </div>
              </div>

              <div className="pt-2 flex justify-end gap-2">
                <button
                  type="button"
                  onClick={() => setShowAddBondModal(false)}
                  className="px-4 py-2 border border-slate-300 text-slate-700 text-xs font-semibold rounded-lg hover:bg-slate-50 transition"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-5 py-2 bg-indigo-600 text-white text-xs font-semibold rounded-lg hover:bg-indigo-500 transition shadow-md"
                >
                  Save Bond
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};
