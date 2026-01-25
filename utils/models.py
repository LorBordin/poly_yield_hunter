from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class Opportunity(BaseModel):
    id: str = Field(..., description="Polymarket ID")
    question: str = Field(..., description="Market Title")
    outcome: str = Field(..., description="Bet Outcome (e.g. Yes/No)")
    # rules can be long, so we might truncate or keep it all. Keeping it all for AI analysis.
    rules: str = Field(..., description="Full text rules") 
    url: str = Field(..., description="Polymarket URL")
    end_date: datetime
    
    # Financial Data
    best_ask: float = Field(..., description="Real entry price (e.g., 0.94)")
    liquidity_available: float = Field(..., description="Depth at best_ask (e.g., $150)")
    apy: float = Field(..., description="Annualized Yield")
    
    # AI Analysis
    ai_risk_score: Optional[int] = Field(None, description="1-10")
    ai_value_flag: Optional[str] = Field(None, description="UNDERVALUED, FAIR")
    ai_reasoning: Optional[str] = Field(None, description="Short explanation")
