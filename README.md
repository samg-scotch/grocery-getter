# Grocery Getter

An AI-powered weekly meal planning and grocery ordering agent built with [Claude Code](https://claude.ai/claude-code). Plans Mediterranean/pescatarian high-protein meals, builds an interactive HTML meal plan, and adds items directly to your King Soopers cart via the Kroger API.

## What It Does

Each week the agent:
1. **Proposes a meal plan** — 7 breakfasts + 5 dinners (Mon–Thu, Sun), tailored to dietary guidelines, health goals, and variety from prior weeks
2. **Builds an interactive HTML file** — day-by-day view with expandable recipes, step-by-step cooking directions, plant/fermented food trackers, and a Sunday meal prep guide
3. **Presents a grocery checklist** — ingredient list with Costco overlap detection, weekly staples, quantity controls, and a live cost estimate
4. **Adds approved items to your King Soopers cart** — using preferred brands, organic-first, no banned additives

## Dietary Framework

- Mediterranean / pescatarian
- High protein, high fiber
- Cancer-protective foods prioritized (cruciferous veg, soy, leafy greens, berries, whole grains)
- **Strictly avoided**: fake sweeteners (stevia, monk fruit, erythritol, sucralose, etc.), carrageenan, mono/diglycerides, ultra-processed ingredients
- **Only accepted sweeteners**: cane sugar, honey, agave, maple syrup
- Organic produce preferred, in-season when possible
- 30 unique plants/week and 3 fermented foods/day goals

## Project Structure

```
grocery-getter/
├── .claude/
│   ├── agents/
│   │   └── grocery-getter.md       # Claude Code agent definition
│   └── agent-memory/
│       └── grocery-getter/         # Persistent agent memory (preferences, brands, history)
├── kroger-mcp/                     # Kroger API MCP server (git submodule → EricLott/kroger-mcp)
│   ├── server.py                   # MCP server exposing Kroger tools to Claude
│   ├── setup_auth.py               # OAuth2 authorization flow
│   ├── auth.py                     # Token management
│   └── requirements.txt
├── config.example.py               # ← Copy to kroger-mcp/config.py and fill in credentials
├── meal-plan.html                  # Current week's interactive meal plan UI
├── .mcp.json.example               # ← Copy to .mcp.json and set your paths
├── LICENSE
└── README.md
```

## Setup

### 1. Clone the repo

```bash
git clone --recurse-submodules https://github.com/dworthman/grocery-getter.git
cd grocery-getter
```

### 2. Set up the Kroger MCP server

```bash
cd kroger-mcp
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Configure credentials
cp ../config.example.py config.py
# Edit config.py with your Kroger Developer API credentials
# Get them at: https://developer.kroger.com
```

### 3. Authorize with Kroger

```bash
python setup_auth.py
# Opens your browser → log in with your King Soopers account
# Saves a refresh token to config.py
```

### 4. Configure Claude Code MCP

```bash
cp .mcp.json.example .mcp.json
# Edit .mcp.json — replace placeholder paths with absolute paths to your installation
```

Then in Claude Code, run `/mcp` to connect the Kroger server.

### 5. Run the agent

Open Claude Code in this project directory and say `ready` — the grocery-getter agent will start the weekly workflow.

## Weekly Workflow

1. **Say `ready`** — agent proposes the week's meal plan
2. **Approve or give feedback** — agent adjusts and builds the HTML file
3. **Open `meal-plan.html`** in your browser — review meals, check/uncheck grocery items, adjust quantities
4. **Hit "Generate Cart List"** and paste the output into Claude Code
5. **Agent builds your King Soopers cart** — searches for preferred brands, checks ingredients, adds approved items

## Grocery Logic

- **Costco items** are pre-checked (assumed needed) — deselect what you already have
- **Weekly staples** (baby food, beverages, snacks, etc.) default to unchecked — opt in to what you need
- **Taylor Farms Green Goddess Salad Kit** is added every week automatically
- Agent always prefers organic, checks for banned additives, and flags anything suspect

## Kroger API Notes

- The Kroger public API only supports adding to cart — no delete/clear cart endpoint exists
- Clear your cart manually at kingsoopers.com before each weekly run
- The refresh token rotates on every use — never make test API calls after fresh auth
- Restart the MCP server via `/mcp` in Claude Code (not externally) to pick up a new token

## Credits

Kroger MCP server based on [EricLott/kroger-mcp](https://github.com/EricLott/kroger-mcp).
