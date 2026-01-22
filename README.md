# 🏹 PolyYield Hunter

**PolyYield Hunter** is an automated "Yield Farming Advisor" for [Polymarket](https://polymarket.com). 
The bot scans for high-probability, short-term arbitrage opportunities, validates them via **Google Gemini AI** (for risk and value assessment), and dispatches actionable signals to a private **Telegram channel**.

---

## 🏗 Architecture

```mermaid
graph LR
    A[Polymarket API] -->|Market Data| B(Python Engine)
    B -->|Filter & Math| C{Gemini AI}
    C -->|Risk & Value Audit| D[Telegram Bot]
    E[GitHub Actions] -->|Daily Trigger| B
```

Logical Flow:

1. **Scanner**: Python fetches markets via Gamma API.
2. **Filter**: Math engine calculates APY and checks Order Book liquidity.
3. **Audit**: Gemini AI analyzes rules for semantic traps and checks if price is undervalued.
4. **Notify**: Telegram bot sends structured alerts to a private channel.
5. **Automate**: GitHub Actions runs the script daily.

---

## 🗺️ Development Roadmap

### 🗓 Phase 1: Core Engine (Scanner & Math)

**Goal**: Retrieve a raw list of mathematically valid opportunities.

- **Liquidity Threshold**: $100 depth (Optimized for small cap entry ~$5).
- **Target**: Short-term (< 7 days), High Yield (> 15% APY).

- [ ] **Gamma Client Setup**: Implement GET /markets with pagination.
- [ ] **Hard Filters**:
    - [ ] active: true / closed: false
    - [ ] endDate: < Today + 7 days
    - [ ] volume: > 1,000 USDC
- [ ] **Order Book Analysis**:
    - [ ] Fetch Order Book for candidates.
    - [ ] Identify Best Ask.
    - [ ] Check if $100 USDC is available within 2% spread.
    - [ ] Yield Logic: Calculate APY based on Best Ask.

### 🗓 Phase 2: Notification Channel

**Goal**: Deliver structured alerts to a private Telegram Channel.

- [ ] **Bot Setup**: Create Bot via BotFather & get API_TOKEN.
- [ ] **Channel Setup**: Create Private Channel, add Bot as Admin, extract CHANNEL_ID.
- [ ] **Notifier Module**:
    - [ ] Create send_telegram_alert() function.
    - [ ] Format message (HTML/Markdown) with APY, Expiration, and Link.

### 🗓 Phase 3: Intelligent Auditor (Gemini AI)

**Goal**: Use LLM to filter semantic traps and estimate Value.

**Model**: gemini-2.0-flash

**Tasks**: Risk Audit (Ambiguity check) + Value Estimation (Price vs Probability).

- [ ] **Prompt Engineering**: Design system prompt for the "Pessimistic Lawyer/Value Investor" persona.
- [ ] **Structured Output**: Force JSON response.

```json
{
  "risk_score": 1, 
  "value_assessment": "UNDERVALUED | FAIR | OVERVALUED",
  "reasoning": "...",
  "verdict": "APPROVE"
}
```

### 🗓 Phase 4: Automation (DevOps)

**Goal**: "Set and Forget" deployment.

- [ ] **Secret Management**: Add keys to GitHub Secrets (POLY_KEY, TG_TOKEN, GEMINI_KEY).
- [ ] **Requirements**: Freeze requirements.txt.
- [ ] **Workflow**: Create .github/workflows/daily_scan.yml.
- [ ] **Cron Schedule**: Set to 0 8 * * * (Daily at 08:00 UTC).

---

## 📦 Data Structure

The internal object passed through the pipeline:
```python
class Opportunity:
    id: str                 # Polymarket ID
    question: str           # Market Title
    rules: str              # Full text rules
    end_date: datetime
    
    # Financial Data
    best_ask: float         # Real entry price (e.g., 0.94)
    liquidity_available: float # Depth at best_ask (e.g., $150)
    apy: float              # Annualized Yield
    
    # AI Analysis
    ai_risk_score: int      # 1-10
    ai_value_flag: str      # "UNDERVALUED", "FAIR"
    ai_reasoning: str       # Short explanation
```

---

## 🛠️ Setup & Configuration

### Prerequisites

- Python 3.10+
- Telegram Bot Token & Channel ID
- Google Gemini API Key

### Installation
1. Clone the repo:

```bash
git clone [https://github.com/your-username/PolyYield-Hunter.git](https://github.com/your-username/PolyYield-Hunter.git)
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set Environment Variables:

```bash
export GEMINI_API_KEY="your_key"
export TELEGRAM_TOKEN="your_token"
export CHANNEL_ID="your_channel_id"
```

4. Run the scanner:

```bash
python main.py
```

--- 

## ⚠️ Disclaimer

This project is for educational purposes only. Prediction markets involve risk. Use at your own discretion.