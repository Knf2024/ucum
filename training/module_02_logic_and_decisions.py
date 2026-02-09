"""
===============================================================================
MODULE 2: LOGIC & DECISIONS (if / elif / else)
===============================================================================
YOUR TRANSLATION: This is negotiation strategy in code.

Every negotiation has a decision tree:
  - IF the client says yes → proceed to contract
  - ELIF (else if) they push back on price → offer the value-add package
  - ELIF they go silent → follow up in 48 hours
  - ELSE → reassess and determine if this deal is worth pursuing

That's EXACTLY what if/elif/else does in Python.
You've been writing this logic in your head your entire career.
Now you're writing it in a language a machine can execute.

RUN THIS FILE:
    python3 training/module_02_logic_and_decisions.py
===============================================================================
"""

# ============================================================================
# LESSON 1: THE BASIC IF STATEMENT
# ============================================================================
# if <condition is True>:
#     do this thing
#
# CRITICAL RULE: Python uses INDENTATION (spaces) to know what's "inside"
# the if block. The 4 spaces before a line aren't optional -- they're the
# structure. Think of it like org chart levels. Indentation = hierarchy.

print("=== LESSON 1: BASIC IF ===")

deal_value = 500000

if deal_value > 250000:
    print("This is an enterprise-tier deal.")
    print("Assign a senior account executive.")

# If the condition is False, Python skips everything indented under it.
if deal_value > 1000000:
    print("This is a whale. Pull in the VP.")
    # This won't print because 500000 is not > 1000000

print()


# ============================================================================
# LESSON 2: IF / ELSE - The Binary Decision
# ============================================================================
# Either one thing happens, or the other. No middle ground.
# Like: either we close this quarter, or we don't.

print("=== LESSON 2: IF / ELSE ===")

client_responded = False

if client_responded:
    print("Client is engaged. Move to next step.")
else:
    print("No response. Trigger follow-up sequence.")

# With numbers
quota = 1000000
revenue_closed = 780000

if revenue_closed >= quota:
    print("Quota met. Celebrate.")
else:
    gap = quota - revenue_closed
    print(f"${gap:,} short of quota. Time to push.")

print()


# ============================================================================
# LESSON 3: IF / ELIF / ELSE - The Decision Tree
# ============================================================================
# This is where your strategic brain kicks in.
# Multiple conditions, checked in order, first match wins.
# Like qualifying a lead through a scoring rubric.

print("=== LESSON 3: IF / ELIF / ELSE (Decision Tree) ===")

lead_score = 72

if lead_score >= 90:
    tier = "Hot - Immediate outreach"
    priority = 1
elif lead_score >= 70:
    tier = "Warm - Schedule this week"
    priority = 2
elif lead_score >= 50:
    tier = "Cool - Nurture sequence"
    priority = 3
else:
    tier = "Cold - Archive for now"
    priority = 4

print(f"Lead score: {lead_score}")
print(f"Classification: {tier}")
print(f"Priority level: {priority}")

# IMPORTANT: Python checks from TOP to BOTTOM and STOPS at the first match.
# A score of 95 would match both >= 90 AND >= 70, but only the first one
# executes. This is like your sales playbook: go to Step 1 first.

print()


# ============================================================================
# LESSON 4: COMPOUND CONDITIONS - Reading the Room
# ============================================================================
# Real decisions aren't based on one factor. Neither is code.
# Use 'and', 'or', 'not' to combine conditions.

print("=== LESSON 4: COMPOUND CONDITIONS ===")

deal_value = 750000
has_champion = True           # Someone inside the org who's fighting for you
budget_approved = True
competitor_in_play = True
decision_maker_met = False

# ALL conditions must be True for 'and'
strong_deal = has_champion and budget_approved and deal_value > 500000
print(f"Strong deal? {strong_deal}")  # True

# At least ONE condition must be True for 'or'
risk_present = competitor_in_play or not decision_maker_met
print(f"Risk present? {risk_present}")  # True

# Combined strategy assessment
if strong_deal and not risk_present:
    print("Green light. Push for close.")
elif strong_deal and risk_present:
    print("Strong position but risks exist. Address risks, then close.")
elif not strong_deal and not risk_present:
    print("Low risk but weak deal. Build more value before pushing.")
else:
    print("Weak deal with risks. Re-evaluate if this is worth pursuing.")

print()


# ============================================================================
# LESSON 5: NESTED IFS - The Multi-Layer Strategy
# ============================================================================
# Sometimes a decision leads to another decision inside it.
# Like: IF they're interested → THEN check their budget → THEN check timeline

print("=== LESSON 5: NESTED IFS ===")

interested = True
budget = 300000
timeline_months = 2

if interested:
    print("Client is interested.")
    if budget >= 250000:
        print("  Budget is sufficient.")
        if timeline_months <= 3:
            print("  Timeline is tight. Prioritize this deal NOW.")
        else:
            print("  Timeline is relaxed. Nurture but don't rush.")
    else:
        print(f"  Budget is ${budget:,} -- below threshold. Explore upsell or adjust scope.")
else:
    print("Client isn't interested. Move on. Protect your time.")

print()


# ============================================================================
# LESSON 6: THE TERNARY EXPRESSION - The One-Liner Decision
# ============================================================================
# Sometimes you need a quick decision in a single line.
# Like glancing at a deal and instantly knowing: pursue or pass.

print("=== LESSON 6: ONE-LINE DECISIONS ===")

score = 85
action = "pursue" if score >= 70 else "pass"
print(f"Score {score} → {action}")

revenue = 920000
target = 1000000
status = "on track" if revenue >= target * 0.9 else "at risk"
print(f"Revenue ${revenue:,} → {status}")

print()


# ============================================================================
# LESSON 7: TRUTHINESS - What Python Considers "True" or "False"
# ============================================================================
# This is subtle but powerful. In Python, some values are "truthy" (act like
# True) and some are "falsy" (act like False), even if they aren't literally
# True or False.
#
# YOUR TRANSLATION: It's like reading between the lines.
# "We'll circle back" (falsy -- that deal is dead)
# "Let's get the contract drafted" (truthy -- that's real)

print("=== LESSON 7: TRUTHINESS ===")

# FALSY values (these all act like False):
#   False, None, 0, 0.0, "" (empty string), [] (empty list), {} (empty dict)

# TRUTHY values (everything else):
#   True, any non-zero number, any non-empty string, any non-empty list

pipeline = []  # Empty list -- no deals
if pipeline:
    print("Pipeline has deals.")
else:
    print("Pipeline is empty. Start prospecting.")

pipeline = ["Acme Corp", "Globex", "Initech"]  # Now it has deals
if pipeline:
    print(f"Pipeline active: {len(pipeline)} deals in play.")

client_notes = ""  # Empty string
if not client_notes:
    print("No notes on file. Do your research before the call.")

print()


# ============================================================================
# LESSON 8: PRACTICE EXERCISES
# ============================================================================

print("=== LESSON 8: YOUR TURN ===")
print("Modify the variables below and run the file to test your logic.\n")

# Exercise 1: Build a commission calculator with tiers
# Change the revenue number and see how the commission changes
revenue_closed = 850000   # <- Change this

if revenue_closed >= 1500000:
    rate = 0.15
    tier_name = "President's Club"
elif revenue_closed >= 1000000:
    rate = 0.12
    tier_name = "Accelerator"
elif revenue_closed >= 500000:
    rate = 0.10
    tier_name = "Standard"
else:
    rate = 0.08
    tier_name = "Base"

commission = revenue_closed * rate
print(f"Revenue: ${revenue_closed:,}")
print(f"Tier: {tier_name}")
print(f"Rate: {rate:.0%}")
print(f"Commission: ${commission:,.2f}")

# Exercise 2: Deal qualification checker
# Change these values and see the output change
print()
has_budget = True          # <- Toggle these
has_authority = True       # <- Toggle these
has_need = True            # <- Toggle these
has_timeline = False       # <- Toggle these

bant_score = sum([has_budget, has_authority, has_need, has_timeline])
# sum() adds up True (1) and False (0) values

if bant_score == 4:
    print(f"BANT Score: {bant_score}/4 → FULLY QUALIFIED. Close it.")
elif bant_score == 3:
    missing = []
    if not has_budget:    missing.append("Budget")
    if not has_authority: missing.append("Authority")
    if not has_need:      missing.append("Need")
    if not has_timeline:  missing.append("Timeline")
    print(f"BANT Score: {bant_score}/4 → Almost there. Missing: {', '.join(missing)}")
elif bant_score == 2:
    print(f"BANT Score: {bant_score}/4 → Needs work. Keep qualifying.")
else:
    print(f"BANT Score: {bant_score}/4 → Not ready. Nurture or disqualify.")

print("\n" + "="*60)
print("MODULE 2 COMPLETE.")
print("Next: module_03_loops_and_collections.py")
print("="*60)
