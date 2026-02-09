"""
===============================================================================
MODULE 5: REAL-WORLD PROJECT -- YOUR DEAL INTELLIGENCE SYSTEM
===============================================================================
This module puts everything together. You're going to build a small but
complete system that does something genuinely useful:

    A Deal Intelligence Dashboard

This pulls together EVERY concept from Modules 1-4:
  - Variables & types       (Module 1)
  - Logic & decisions       (Module 2)
  - Loops & collections     (Module 3)
  - Functions               (Module 4)

You'll also learn two critical new concepts:
  - CLASSES: How to create your own custom data types
  - FILE I/O: How to read and write data from files (like CSV exports)

YOUR TRANSLATION: You're building a tool that thinks the way you think.
It scores deals, identifies risks, forecasts revenue, and tells you
where to focus your time -- automatically.

This is the transition from "learning Python" to "using Python to win."

RUN THIS FILE:
    python3 training/module_05_real_world_project.py
===============================================================================
"""

import json          # For saving/loading data (built into Python)
from datetime import datetime, timedelta  # For working with dates


# ============================================================================
# PART 1: CLASSES -- Building Your Own Data Types
# ============================================================================
# A CLASS is a blueprint for creating objects. Like designing a CRM record
# type that has specific fields and built-in behaviors.
#
# YOUR TRANSLATION: You're designing the system, not just using it.
# You're deciding what data matters, what calculations run automatically,
# and what rules apply. You're the architect.

class Deal:
    """Represents a single deal in your pipeline.

    A class bundles DATA (attributes) and BEHAVIOR (methods) together.
    Attributes = the fields on the record
    Methods = the actions you can take on the record
    """

    # Class-level constants -- shared by ALL deals
    STAGES = ["Discovery", "Qualification", "Proposal",
              "Negotiation", "Verbal", "Closed Won", "Closed Lost"]

    COMMISSION_TIERS = [
        (1500000, 0.15, "President's Club"),
        (1000000, 0.12, "Accelerator"),
        (500000,  0.10, "Standard"),
        (0,       0.08, "Base"),
    ]

    def __init__(self, client, value, stage="Discovery", probability=0.10,
                 champion=None, competitor=None, notes=""):
        """Initialize a new deal. __init__ runs when you CREATE a deal.

        'self' refers to THIS specific deal instance. It's like saying
        'this deal's client name' vs 'that deal's client name.'
        """
        self.client = client
        self.value = value
        self.stage = stage
        self.probability = probability
        self.champion = champion
        self.competitor = competitor
        self.notes = notes
        self.created_date = datetime.now().strftime("%Y-%m-%d")
        self.activities = []

    def weighted_value(self):
        """Calculate probability-weighted deal value."""
        return self.value * self.probability

    def score(self):
        """Score this deal on a 100-point scale."""
        s = 0
        # Value component (0-35 points)
        s += min(self.value / 30000, 35)
        # Probability component (0-35 points)
        s += self.probability * 35
        # Champion bonus (0-15 points)
        if self.champion:
            s += 15
        # Stage advancement (0-15 points)
        stage_index = self.STAGES.index(self.stage) if self.stage in self.STAGES else 0
        s += (stage_index / (len(self.STAGES) - 1)) * 15
        return round(s)

    def tier(self):
        """Categorize deal based on score."""
        s = self.score()
        if s >= 80:   return "A"
        elif s >= 60: return "B"
        elif s >= 40: return "C"
        else:         return "D"

    def risk_factors(self):
        """Identify risk factors for this deal."""
        risks = []
        if not self.champion:
            risks.append("No internal champion identified")
        if self.competitor:
            risks.append(f"Competitor in play: {self.competitor}")
        if self.probability < 0.30:
            risks.append("Low win probability")
        if self.stage in ("Discovery", "Qualification") and self.value > 500000:
            risks.append("High value but early stage -- validate budget")
        return risks

    def advance_stage(self):
        """Move deal to next stage."""
        if self.stage in ("Closed Won", "Closed Lost"):
            return f"{self.client} is already closed."
        current = self.STAGES.index(self.stage)
        if current < len(self.STAGES) - 2:  # Don't auto-advance to Closed Lost
            self.stage = self.STAGES[current + 1]
            self.activities.append(f"Advanced to {self.stage}")
            return f"{self.client} moved to {self.stage}"
        return f"{self.client} is at final active stage."

    def log_activity(self, note):
        """Add an activity note to the deal."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.activities.append(f"[{timestamp}] {note}")

    def summary(self):
        """Return a formatted summary string."""
        risks = self.risk_factors()
        risk_str = f"  RISKS: {'; '.join(risks)}" if risks else ""
        return (
            f"[{self.tier()}] {self.client:<20} "
            f"${self.value:>10,}  "
            f"{self.stage:<14} "
            f"{self.probability:>5.0%}  "
            f"Score:{self.score():>3}  "
            f"Wtd:${self.weighted_value():>10,.0f}"
            f"{risk_str}"
        )

    def to_dict(self):
        """Convert deal to dictionary (for saving to file)."""
        return {
            "client": self.client,
            "value": self.value,
            "stage": self.stage,
            "probability": self.probability,
            "champion": self.champion,
            "competitor": self.competitor,
            "notes": self.notes,
            "created_date": self.created_date,
            "activities": self.activities,
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Deal from a dictionary (for loading from file)."""
        deal = cls(
            client=data["client"],
            value=data["value"],
            stage=data.get("stage", "Discovery"),
            probability=data.get("probability", 0.10),
            champion=data.get("champion"),
            competitor=data.get("competitor"),
            notes=data.get("notes", ""),
        )
        deal.created_date = data.get("created_date", deal.created_date)
        deal.activities = data.get("activities", [])
        return deal


# ============================================================================
# PART 2: THE PIPELINE CLASS -- Your Command Center
# ============================================================================

class Pipeline:
    """Manages a collection of deals with analysis capabilities."""

    def __init__(self, name="My Pipeline"):
        self.name = name
        self.deals = []

    def add_deal(self, deal):
        """Add a deal to the pipeline."""
        self.deals.append(deal)

    def remove_deal(self, client_name):
        """Remove a deal by client name."""
        self.deals = [d for d in self.deals if d.client != client_name]

    def find_deal(self, client_name):
        """Find a deal by client name."""
        for deal in self.deals:
            if deal.client.lower() == client_name.lower():
                return deal
        return None

    def total_value(self):
        """Sum of all deal values."""
        return sum(d.value for d in self.deals)

    def weighted_forecast(self):
        """Probability-weighted pipeline value."""
        return sum(d.weighted_value() for d in self.deals)

    def active_deals(self):
        """Deals not yet closed."""
        return [d for d in self.deals
                if d.stage not in ("Closed Won", "Closed Lost")]

    def won_deals(self):
        """Closed won deals."""
        return [d for d in self.deals if d.stage == "Closed Won"]

    def lost_deals(self):
        """Closed lost deals."""
        return [d for d in self.deals if d.stage == "Closed Lost"]

    def win_rate(self):
        """Win rate based on closed deals."""
        won = len(self.won_deals())
        lost = len(self.lost_deals())
        total_closed = won + lost
        if total_closed == 0:
            return 0.0
        return won / total_closed

    def deals_by_stage(self):
        """Count deals in each stage."""
        counts = {}
        for deal in self.deals:
            counts[deal.stage] = counts.get(deal.stage, 0) + 1
        return counts

    def deals_by_tier(self):
        """Group active deals by tier."""
        tiers = {"A": [], "B": [], "C": [], "D": []}
        for deal in self.active_deals():
            tiers[deal.tier()].append(deal)
        return tiers

    def top_risks(self):
        """Identify deals with the most risk factors."""
        risky = []
        for deal in self.active_deals():
            risks = deal.risk_factors()
            if risks:
                risky.append((deal, risks))
        risky.sort(key=lambda x: len(x[1]), reverse=True)
        return risky

    def commission_projection(self, total_revenue=None):
        """Project commission based on weighted forecast."""
        if total_revenue is None:
            total_revenue = sum(d.value for d in self.won_deals())
            total_revenue += self.weighted_forecast()

        for threshold, rate, name in Deal.COMMISSION_TIERS:
            if total_revenue >= threshold:
                return {
                    "revenue": total_revenue,
                    "tier": name,
                    "rate": rate,
                    "commission": total_revenue * rate
                }
        return {"revenue": 0, "tier": "None", "rate": 0, "commission": 0}

    def report(self):
        """Print a full pipeline report."""
        print("\n" + "=" * 90)
        print(f"  PIPELINE REPORT: {self.name}")
        print(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print("=" * 90)

        # Active deals sorted by score
        active = sorted(self.active_deals(), key=lambda d: d.score(), reverse=True)
        if active:
            print("\n  ACTIVE DEALS (sorted by score):")
            print("  " + "-" * 86)
            for deal in active:
                print(f"  {deal.summary()}")
        else:
            print("\n  No active deals.")

        # Won deals
        won = self.won_deals()
        if won:
            print(f"\n  CLOSED WON ({len(won)}):")
            print("  " + "-" * 86)
            for deal in won:
                print(f"  {deal.summary()}")

        # Lost deals
        lost = self.lost_deals()
        if lost:
            print(f"\n  CLOSED LOST ({len(lost)}):")
            print("  " + "-" * 86)
            for deal in lost:
                print(f"  {deal.summary()}")

        # Metrics
        print("\n  KEY METRICS:")
        print("  " + "-" * 86)
        print(f"  Total pipeline:       ${self.total_value():>12,}")
        print(f"  Weighted forecast:    ${self.weighted_forecast():>12,.0f}")
        print(f"  Active deals:         {len(self.active_deals()):>12}")
        print(f"  Win rate:             {self.win_rate():>12.0%}")

        # Stage distribution
        print("\n  STAGE DISTRIBUTION:")
        for stage, count in sorted(self.deals_by_stage().items()):
            bar = "#" * (count * 4)
            print(f"  {stage:<14} {count:>3}  {bar}")

        # Tier distribution
        print("\n  TIER BREAKDOWN:")
        tiers = self.deals_by_tier()
        for tier_name in ["A", "B", "C", "D"]:
            tier_deals = tiers[tier_name]
            tier_value = sum(d.value for d in tier_deals)
            print(f"  Tier {tier_name}: {len(tier_deals)} deals, ${tier_value:,}")

        # Risk assessment
        risky = self.top_risks()
        if risky:
            print("\n  RISK ASSESSMENT:")
            print("  " + "-" * 86)
            for deal, risks in risky[:5]:  # Top 5 riskiest
                print(f"  {deal.client} ({len(risks)} risks):")
                for risk in risks:
                    print(f"    - {risk}")

        # Commission projection
        proj = self.commission_projection()
        print("\n  COMMISSION PROJECTION:")
        print("  " + "-" * 86)
        print(f"  Projected revenue:    ${proj['revenue']:>12,.0f}")
        print(f"  Commission tier:      {proj['tier']:>12}")
        print(f"  Commission rate:      {proj['rate']:>12.0%}")
        print(f"  Projected commission: ${proj['commission']:>12,.0f}")

        print("\n" + "=" * 90)

    def save(self, filepath):
        """Save pipeline to a JSON file."""
        data = {
            "name": self.name,
            "deals": [d.to_dict() for d in self.deals],
            "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Pipeline saved to {filepath}")

    @classmethod
    def load(cls, filepath):
        """Load pipeline from a JSON file."""
        with open(filepath, "r") as f:
            data = json.load(f)
        pipeline = cls(name=data.get("name", "Loaded Pipeline"))
        for deal_data in data.get("deals", []):
            pipeline.add_deal(Deal.from_dict(deal_data))
        print(f"Loaded {len(pipeline.deals)} deals from {filepath}")
        return pipeline


# ============================================================================
# PART 3: LET'S RUN IT
# ============================================================================

print("Building your pipeline...\n")

# Create the pipeline
my_pipeline = Pipeline("Q1 2026 Pipeline")

# Add deals -- change these to reflect your world
my_pipeline.add_deal(Deal(
    client="Meridian Health Systems",
    value=1200000,
    stage="Negotiation",
    probability=0.70,
    champion="Sarah Chen, VP Operations",
    competitor="Vendorly",
    notes="Champion is strong but CFO is skeptical on budget"
))

my_pipeline.add_deal(Deal(
    client="Atlas Financial Group",
    value=800000,
    stage="Proposal",
    probability=0.55,
    champion="James Wright, Director of Tech",
    notes="Need to address security concerns in next meeting"
))

my_pipeline.add_deal(Deal(
    client="Pinnacle Manufacturing",
    value=450000,
    stage="Discovery",
    probability=0.20,
    competitor="Legacy Systems Inc",
    notes="Early stage, exploring if there's a real need here"
))

my_pipeline.add_deal(Deal(
    client="Vertex Biotech",
    value=2000000,
    stage="Qualification",
    probability=0.25,
    champion="Dr. Lisa Park, Chief Science Officer",
    competitor="BioTech Solutions",
    notes="Massive opportunity but complex procurement process"
))

my_pipeline.add_deal(Deal(
    client="Coastal Logistics",
    value=350000,
    stage="Verbal",
    probability=0.90,
    champion="Mike Torres, COO",
    notes="Verbal yes, awaiting legal review of contract"
))

my_pipeline.add_deal(Deal(
    client="Summit Education",
    value=150000,
    stage="Closed Won",
    probability=1.0,
    champion="Amy Rodriguez, Head of IT",
    notes="Signed last week. Smooth close."
))

my_pipeline.add_deal(Deal(
    client="Northwind Analytics",
    value=600000,
    stage="Closed Lost",
    probability=0.0,
    competitor="DataVault",
    notes="Lost on price. They went 20% below our floor."
))

# Generate the full report
my_pipeline.report()

# Demonstrate individual deal operations
print("\n--- DEAL OPERATIONS DEMO ---\n")

# Find a specific deal
deal = my_pipeline.find_deal("Meridian Health Systems")
if deal:
    print(f"Found: {deal.client}")
    print(f"  Score: {deal.score()}")
    print(f"  Tier: {deal.tier()}")
    print(f"  Risks: {deal.risk_factors()}")

    # Log an activity
    deal.log_activity("Follow-up call with CFO scheduled for Thursday")
    deal.log_activity("Sent updated ROI analysis to champion")
    print(f"  Activities: {deal.activities}")

    # Advance stage
    result = deal.advance_stage()
    print(f"  Stage change: {result}")

# Save the pipeline to a file
print()
my_pipeline.save("training/my_pipeline_data.json")

# Show what the saved data looks like
print("\nYour pipeline data is now saved as JSON -- a format that")
print("any system, API, or database can read. This is how real")
print("software moves data around.")

print("\n" + "=" * 90)
print("  WHAT YOU JUST BUILT:")
print("  - A Deal class with scoring, risk analysis, and stage management")
print("  - A Pipeline class with forecasting, commission projection, and reporting")
print("  - Data persistence (save/load from files)")
print("  - A complete analytics system in ~350 lines of Python")
print("")
print("  WHAT'S NEXT:")
print("  - Read module_06_claude_code_guide.md for how to use Claude Code")
print("    to accelerate everything you've learned here")
print("  - Start modifying this code to match YOUR actual workflow")
print("  - Ask Claude Code to help you extend it: add charts, connect to")
print("    APIs, build a web interface, or analyze real CSV exports")
print("=" * 90)
