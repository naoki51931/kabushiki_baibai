def summarize_daily_pnl(snapshots: list[dict]) -> dict:
    if not snapshots:
        return {"equity": 0, "unrealized_pnl": 0}
    latest = snapshots[-1]
    return {
        "equity": latest.get("equity", 0),
        "unrealized_pnl": latest.get("unrealized_pnl", 0),
    }
