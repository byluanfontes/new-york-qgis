# Morphocity urban screening toolkit

An early-stage, dependency-free Python companion to the existing New York QGIS project. It provides transparent preliminary calculations for architects, planners and development analysts.

## Usage

Requires Python 3.9 or newer. From the repository directory:

```python
from urban_toolkit import development_capacity, feasibility

capacity = development_capacity(10000, 5, 12000)
print(capacity)
print(feasibility(capacity["maximum_floor_area"], .8, 50, .9, .3, .05, 20000000))
```

This hypothetical example uses square feet, USD, annual rent per square foot, and decimal ratios. The theoretical maximum floor area is 50,000 square feet, annual NOI is $1.26 million, and illustrative stabilized value is $25.2 million.

## Testing

Run `python -m unittest -v` from the repository root.

## Limitations

FAR is an input, not a verified zoning determination. The model does not account for zoning lot mergers, exemptions, setbacks, height limits, affordability incentives, financing, taxes, timing, leasing commissions or detailed operating expenses. It is not an appraisal or investment recommendation. Inputs are illustrative rather than observed market data.

Future work: documented public-data ingestion, parcel-level spatial joins, and QGIS integration. Those features are not implemented yet.

## Contributions

Open an issue describing a reproducible problem or a proposed improvement. Include input units, assumptions and tests with any calculation changes. Do not submit confidential client data.

The original QGIS project is preserved.
