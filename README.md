# Kelly Criterion Visualization

## TL;DR - Generate Picture in 10 Seconds

```bash
git clone <repo-url>
cd kelly-criterion-viz
uv run python -c "from kelly_growth import create_kelly_plot; create_kelly_plot('kelly_growth.png')"
```

That's it. Check `kelly_growth.png`.

---

## What is This?

A minimalist Python implementation visualizing the Kelly Criterion for optimal betting and investment sizing. Shows how expected log growth rate varies with leverage for different loss probabilities.

## Quick Start with UV

```bash
# Install UV if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone and setup
git clone <repo-url>
cd kelly-criterion-viz

# Sync dependencies (creates .venv automatically)
uv sync

# Generate plot
uv run python kelly_growth.py

# Run tests
uv run pytest
```

## Mathematical Foundation

The Kelly Criterion maximizes the expected logarithm of wealth:

**G(l) = q·log(1+l) + p·log(1-l)**

Where:
- `l` = leverage/bet fraction (0 to 1)
- `p` = probability of losing
- `q = 1-p` = probability of winning
- `G(l)` = expected log growth rate

**Kelly Optimal**: l* = 1 - 2p (for even odds)

## Output

Generates a plot showing expected log growth rate vs leverage for different loss probabilities (p = 0 to 0.5). Red dots mark Kelly optimal points.

![Kelly Criterion Growth Curves](figures/kelly_growth.png)

## Key Insights

1. **Even with an edge** (p < 0.5), overbetting leads to negative growth
2. **Kelly optimal** maximizes long-term growth, not short-term wins
3. **Survival principle**: Bet size affects probability of ruin
4. **Fair game** (p = 0.5): Kelly = 0 (don't bet)

## Project Structure

```
.
├── kelly_growth.py      # Main visualization module
├── test_kelly_growth.py # Unit tests
├── pyproject.toml       # UV/package configuration
├── figures/             # Generated plots
├── proof/               # Student proof exercises
└── .gitignore          # Ignores cache files
```

## License

MIT
