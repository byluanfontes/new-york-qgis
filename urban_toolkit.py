"""Preliminary urban development screening calculations (not zoning advice)."""
import math

def nonnegative(**values):
    for name, value in values.items():
        if not math.isfinite(value) or value < 0:
            raise ValueError(f"{name} must be finite and nonnegative")

def development_capacity(lot_area, far, existing_floor_area=0):
    """Return theoretical floor area and unused capacity in the input area units."""
    nonnegative(lot_area=lot_area, far=far, existing_floor_area=existing_floor_area)
    maximum = lot_area * far
    return {"maximum_floor_area": maximum,
            "remaining_floor_area": max(0, maximum - existing_floor_area)}

def feasibility(floor_area, efficiency, annual_rent_per_area, occupancy,
                operating_expense_ratio, cap_rate, total_cost):
    """Unlevered stabilized income-property screening using consistent units."""
    nonnegative(floor_area=floor_area, efficiency=efficiency,
                annual_rent_per_area=annual_rent_per_area, occupancy=occupancy,
                operating_expense_ratio=operating_expense_ratio,
                cap_rate=cap_rate, total_cost=total_cost)
    if max(efficiency, occupancy, operating_expense_ratio) > 1:
        raise ValueError("Efficiency, occupancy and expense ratio must be within 0..1")
    if cap_rate == 0 or total_cost == 0:
        raise ValueError("Cap rate and total cost must be positive")
    rentable_area = floor_area * efficiency
    revenue = rentable_area * annual_rent_per_area * occupancy
    noi = revenue * (1 - operating_expense_ratio)
    value = noi / cap_rate
    return {"rentable_area": rentable_area, "annual_effective_revenue": revenue,
            "annual_noi": noi, "stabilized_value": value,
            "yield_on_cost": noi / total_cost, "value_less_cost": value - total_cost}
