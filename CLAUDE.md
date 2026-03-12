# Grocery Getter

AI-powered weekly meal planning and grocery ordering agent. Plans Mediterranean/pescatarian high-protein meals, builds an interactive HTML meal plan, and adds items to your King Soopers cart via the Kroger API.

## Start Here

The primary agent is defined at `.claude/agents/grocery-getter.md` — it handles the full weekly workflow. Say `ready` to kick it off.

## Project Structure

```
grocery-getter/
├── .claude/
│   ├── agents/
│   │   └── grocery-getter.md       # Agent definition (meal planning + cart workflow)
│   └── agent-memory/
│       └── grocery-getter/         # Persistent memory (preferences, brands, history)
├── kroger-mcp/                     # Kroger API MCP server (git submodule)
│   ├── server.py                   # MCP server exposing Kroger tools
│   ├── setup_auth.py               # OAuth2 authorization flow
│   ├── auth.py                     # Token management
│   └── requirements.txt
├── config.example.py               # Copy to kroger-mcp/config.py with your credentials
├── meal-plan.html                  # Current week's interactive meal plan
├── .mcp.json                       # MCP server config (local, gitignored)
├── .mcp.json.example               # MCP template
└── CLAUDE.md                       # This file
```

## Dietary Framework

- **Diet**: Mediterranean / pescatarian, high protein + high fiber
- **Protein**: Fish, seafood, eggs, tofu, tempeh, legumes, Impossible/Beyond — no poultry/beef/pork
- **Cancer-protective focus**: Cruciferous veg, soy, leafy greens, berries, whole grains
- **Strictly banned**: Fake sweeteners (stevia, monk fruit, erythritol, sucralose), carrageenan, mono/diglycerides, ultra-processed ingredients
- **Accepted sweeteners**: Cane sugar, honey, agave, maple syrup
- **Goals**: 30 unique plants/week, 3 fermented foods/day
- **Dairy**: Lactose-free or alternatives

## Weekly Workflow

1. Say `ready` → agent proposes the week's meal plan
2. Approve or give feedback → agent builds the HTML file
3. Open `meal-plan.html` → review meals, adjust grocery checklist
4. Hit "Generate Cart List" and paste output into Claude Code
5. Agent builds your King Soopers cart via Kroger API

## Kroger API Notes

- Only supports adding to cart (no delete/clear endpoint) — clear cart manually at kingsoopers.com before each run
- Refresh token rotates on every use — don't make test API calls after fresh auth
- Restart MCP server via `/mcp` in Claude Code to pick up a new token

## Key Conventions

- Agent memory lives in `.claude/agent-memory/grocery-getter/` — preferences, brands, weekly history
- `meal-plan.html` is overwritten each week
- Costco overlap items are flagged in the grocery checklist
- Taylor Farms Green Goddess Salad Kit is added every week automatically
- Organic preferred; in-season produce when possible
