"""Transparent basic seller metrics. Validate definitions against source data."""
from math import ceil
from typing import Iterable

def _non_negative(value: float, name: str) -> float:
    value = float(value)
    if value < 0:
        raise ValueError(f"{name} must be >= 0")
    return value

def required_visits(target_orders: float, conversion_rate: float) -> int:
    target_orders = _non_negative(target_orders, "target_orders")
    conversion_rate = _non_negative(conversion_rate, "conversion_rate")
    if conversion_rate <= 0 or conversion_rate > 1:
        raise ValueError("conversion_rate must be between 0 and 1")
    return ceil(target_orders / conversion_rate)

def orders_from_visits(visits: float, conversion_rate: float) -> float:
    visits = _non_negative(visits, "visits")
    if not 0 <= conversion_rate <= 1:
        raise ValueError("conversion_rate must be between 0 and 1")
    return visits * conversion_rate

def acos_percent(ad_spend: float, attributed_sales: float) -> float:
    ad_spend = _non_negative(ad_spend, "ad_spend")
    attributed_sales = _non_negative(attributed_sales, "attributed_sales")
    if attributed_sales == 0:
        raise ValueError("attributed_sales must be > 0")
    return ad_spend / attributed_sales * 100

def roas(attributed_sales: float, ad_spend: float) -> float:
    attributed_sales = _non_negative(attributed_sales, "attributed_sales")
    ad_spend = _non_negative(ad_spend, "ad_spend")
    if ad_spend == 0:
        raise ValueError("ad_spend must be > 0")
    return attributed_sales / ad_spend

def tacos_percent(ad_spend: float, total_sales: float) -> float:
    ad_spend = _non_negative(ad_spend, "ad_spend")
    total_sales = _non_negative(total_sales, "total_sales")
    if total_sales == 0:
        raise ValueError("total_sales must be > 0")
    return ad_spend / total_sales * 100

def contribution(net_revenue: float, variable_costs: Iterable[float]) -> float:
    net_revenue = float(net_revenue)
    costs = [_non_negative(c, "variable_cost") for c in variable_costs]
    return net_revenue - sum(costs)

def reorder_point(daily_demand: float, lead_time_days: float, safety_stock: float) -> float:
    daily_demand = _non_negative(daily_demand, "daily_demand")
    lead_time_days = _non_negative(lead_time_days, "lead_time_days")
    safety_stock = _non_negative(safety_stock, "safety_stock")
    return daily_demand * lead_time_days + safety_stock
