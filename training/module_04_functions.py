"""
===============================================================================
MODULE 4: FUNCTIONS
===============================================================================
YOUR TRANSLATION: Functions are your team members and your playbooks.

When you delegate, you say:
  "Take this information, apply this process, and give me back the result."

That's a function. You give it INPUTS, it follows a PROCESS, and it
returns an OUTPUT. You write the function ONCE, and then you can call
it a thousand times without re-explaining the process.

Why this matters:
  - You stop repeating yourself (DRY = Don't Repeat Yourself)
  - You can test processes in isolation
  - You can hand a function to someone and they use it without knowing
    how it works inside, just like handing off a playbook

When you build functions, you're building a SYSTEM, not just code.
You're the leader who builds processes that scale.

RUN THIS FILE:
    python3 training/module_04_functions.py
===============================================================================
"""

# ============================================================================
# LESSON 1: DEFINING AND CALLING A FUNCTION
# ============================================================================
# def = "define" a new function
# The name should describe what it DOES (verb + noun)
# Parameters go in parentheses -- these are the INPUTS
# return sends back the OUTPUT

print("=== LESSON 1: BASIC FUNCTIONS ===")

def calculate_commission(revenue, rate):
    """Calculate commission from revenue and rate."""
    commission = revenue * rate
    return commission

# CALLING the function: use its name and pass in values
result = calculate_commission(500000, 0.12)
print(f"Commission on $500K at 12%: ${result:,.2f}")

# You can call it as many times as you want with different inputs
print(f"Commission on $800K at 10%: ${calculate_commission(800000, 0.10):,.2f}")
print(f"Commission on $1.2M at 15%: ${calculate_commission(1200000, 0.15):,.2f}")

# The """ text """ inside the function is called a DOCSTRING.
# It's documentation. It tells the next person (or future you) what
# this function does. Always write these. It's your process documentation.

print()


# ============================================================================
# LESSON 2: PARAMETERS AND ARGUMENTS
# ============================================================================
# PARAMETERS = the variable names in the function definition (the template)
# ARGUMENTS = the actual values you pass in when calling (the data)
#
# Think of it like a form:
#   Parameters = the blank fields on the form
#   Arguments = what you write in the blanks

print("=== LESSON 2: PARAMETERS ===")

# DEFAULT PARAMETERS: pre-filled values that get used if nothing else is provided
def qualify_deal(value, has_champion=False, has_budget=False, stage="Discovery"):
    """Score and qualify a deal based on key criteria."""
    score = 0
    if value >= 500000:
        score += 30
    elif value >= 200000:
        score += 20
    else:
        score += 10

    if has_champion:
        score += 30
    if has_budget:
        score += 25
    if stage in ("Negotiation", "Verbal", "Proposal"):
        score += 15

    return score

# Call with all arguments
score1 = qualify_deal(750000, True, True, "Negotiation")
print(f"Full qualification: {score1}/100")

# Call with some defaults
score2 = qualify_deal(300000, has_champion=True)
print(f"Partial info: {score2}/100")

# Call with minimum info
score3 = qualify_deal(50000)
print(f"Minimal info: {score3}/100")

# KEYWORD ARGUMENTS: specify by name for clarity
# When a function has many parameters, naming them makes your code readable
score4 = qualify_deal(
    value=600000,
    has_champion=True,
    has_budget=False,
    stage="Proposal"
)
print(f"Named args: {score4}/100")

print()


# ============================================================================
# LESSON 3: RETURNING VALUES
# ============================================================================
# A function can return anything: a number, text, a boolean, a list,
# a dictionary, even multiple values at once.

print("=== LESSON 3: RETURN VALUES ===")

def analyze_pipeline(deals):
    """Analyze a list of deals and return key metrics."""
    if not deals:
        return {"total": 0, "count": 0, "average": 0, "weighted": 0}

    total = sum(d["value"] for d in deals)
    count = len(deals)
    average = total / count
    weighted = sum(d["value"] * d["prob"] for d in deals)

    # Return a dictionary with all the metrics
    return {
        "total": total,
        "count": count,
        "average": average,
        "weighted": weighted
    }

pipeline = [
    {"client": "Acme",    "value": 500000, "prob": 0.80},
    {"client": "Globex",  "value": 750000, "prob": 0.45},
    {"client": "Initech", "value": 200000, "prob": 0.90},
]

metrics = analyze_pipeline(pipeline)
print(f"Total pipeline: ${metrics['total']:,}")
print(f"Deal count: {metrics['count']}")
print(f"Average deal: ${metrics['average']:,.0f}")
print(f"Weighted forecast: ${metrics['weighted']:,.0f}")

# RETURNING MULTIPLE VALUES using tuple unpacking
def min_max(numbers):
    """Return both the minimum and maximum of a list."""
    return min(numbers), max(numbers)

smallest, largest = min_max([250000, 500000, 120000, 900000])
print(f"\nSmallest deal: ${smallest:,}")
print(f"Largest deal: ${largest:,}")

print()


# ============================================================================
# LESSON 4: SCOPE - Who Can See What
# ============================================================================
# Variables created INSIDE a function only exist inside that function.
# Variables created OUTSIDE a function exist everywhere.
#
# YOUR TRANSLATION: What happens in a meeting stays in that meeting
# unless you specifically report it out.

print("=== LESSON 4: SCOPE ===")

company_name = "Our Company"  # This exists everywhere (global)

def generate_pitch(client):
    """Generate a pitch message."""
    # 'greeting' only exists inside this function (local)
    greeting = f"Dear {client},"
    pitch = f"{greeting} {company_name} would love to partner with you."
    return pitch

print(generate_pitch("Acme Corp"))
print(f"Company name is still accessible: {company_name}")
# print(greeting)  # This would CRASH -- 'greeting' doesn't exist out here

print()


# ============================================================================
# LESSON 5: FUNCTIONS CALLING FUNCTIONS - Building a System
# ============================================================================
# Functions can call other functions. This is how you build layered systems.
# Like how your org works: the VP calls the Director, the Director calls
# the Manager, the Manager calls the Rep. Each level does its part.

print("=== LESSON 5: FUNCTIONS CALLING FUNCTIONS ===")

def calculate_deal_score(deal):
    """Score a single deal."""
    score = 0
    score += min(deal["value"] / 20000, 40)  # Up to 40 points for value
    score += deal["prob"] * 40                # Up to 40 points for probability
    if deal.get("champion"):
        score += 20                           # 20 bonus points for champion
    return round(score)

def categorize_deal(score):
    """Categorize a deal based on its score."""
    if score >= 80:
        return "A-tier"
    elif score >= 60:
        return "B-tier"
    elif score >= 40:
        return "C-tier"
    else:
        return "D-tier"

def generate_pipeline_report(pipeline):
    """Generate a full pipeline report using other functions."""
    print("PIPELINE REPORT")
    print("-" * 55)

    for deal in pipeline:
        score = calculate_deal_score(deal)           # Call function 1
        category = categorize_deal(score)             # Call function 2
        print(f"  {deal['client']:<15} ${deal['value']:>10,}  "
              f"Score: {score:>3}  [{category}]")

    metrics = analyze_pipeline(pipeline)              # Call function from Lesson 3
    print("-" * 55)
    print(f"  Total: ${metrics['total']:,}  |  "
          f"Weighted: ${metrics['weighted']:,.0f}  |  "
          f"Deals: {metrics['count']}")

# Build the pipeline
full_pipeline = [
    {"client": "Acme Corp",   "value": 500000, "prob": 0.80, "champion": True},
    {"client": "Globex",      "value": 750000, "prob": 0.45, "champion": False},
    {"client": "Initech",     "value": 200000, "prob": 0.90, "champion": True},
    {"client": "Umbrella Co", "value": 950000, "prob": 0.30, "champion": False},
    {"client": "Stark Labs",  "value": 1500000,"prob": 0.70, "champion": True},
]

generate_pipeline_report(full_pipeline)

print()


# ============================================================================
# LESSON 6: LAMBDA FUNCTIONS - The Quick Delegate
# ============================================================================
# A lambda is a tiny, one-line, unnamed function.
# It's for when you need a quick operation and a full function is overkill.
# Like asking someone to "just sort these by value" -- you don't need
# to write a whole playbook for that.

print("=== LESSON 6: LAMBDA FUNCTIONS ===")

# Sort deals by value (highest first)
sorted_by_value = sorted(full_pipeline, key=lambda d: d["value"], reverse=True)
print("Sorted by value (highest first):")
for deal in sorted_by_value:
    print(f"  {deal['client']}: ${deal['value']:,}")

# Sort by probability (highest first)
sorted_by_prob = sorted(full_pipeline, key=lambda d: d["prob"], reverse=True)
print("\nSorted by probability (highest first):")
for deal in sorted_by_prob:
    print(f"  {deal['client']}: {deal['prob']:.0%}")

# Sort by weighted value (value * probability)
sorted_by_weighted = sorted(
    full_pipeline,
    key=lambda d: d["value"] * d["prob"],
    reverse=True
)
print("\nSorted by weighted value (highest first):")
for deal in sorted_by_weighted:
    weighted = deal["value"] * deal["prob"]
    print(f"  {deal['client']}: ${weighted:,.0f}")

print()


# ============================================================================
# LESSON 7: ERROR HANDLING - When Things Go Wrong
# ============================================================================
# try/except catches errors so your program doesn't crash.
# Like having a contingency plan when a deal falls through.

print("=== LESSON 7: ERROR HANDLING ===")

def safe_divide(a, b):
    """Divide a by b, handling the case where b is zero."""
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("  Warning: Can't divide by zero. Returning 0.")
        return 0

print(f"100 / 25 = {safe_divide(100, 25)}")
print(f"100 / 0 = {safe_divide(100, 0)}")

def get_deal_value(deal_dict, field):
    """Safely get a field from a deal dictionary."""
    try:
        return deal_dict[field]
    except KeyError:
        print(f"  Warning: '{field}' not found in deal record.")
        return None

test_deal = {"client": "Acme", "value": 500000}
print(f"\nClient: {get_deal_value(test_deal, 'client')}")
print(f"Stage: {get_deal_value(test_deal, 'stage')}")

print()


# ============================================================================
# LESSON 8: PRACTICE EXERCISES
# ============================================================================

print("=== LESSON 8: YOUR TURN ===")

# Exercise 1: Write a function that takes a salary and returns
# a breakdown: monthly, weekly, daily, hourly (assume 40hr/week, 50 weeks)
def salary_breakdown(annual_salary):
    """Break down an annual salary into smaller time periods."""
    monthly = annual_salary / 12
    weekly = annual_salary / 52
    daily = weekly / 5        # 5 working days
    hourly = daily / 8        # 8 hours per day
    return {
        "annual": annual_salary,
        "monthly": monthly,
        "weekly": weekly,
        "daily": daily,
        "hourly": hourly
    }

breakdown = salary_breakdown(150000)  # <- Change this number
for period, amount in breakdown.items():
    print(f"  {period.capitalize():>10}: ${amount:,.2f}")

# Exercise 2: Write a function that tells you if a deal is worth pursuing
# based on YOUR criteria. What matters to you? Value? Probability? Champion?
# Define the rules. Make the machine think like you.

print()
print("Challenge: Write your own qualify_my_way() function.")
print("Define what makes a deal worth YOUR time.")
print("Edit this file, write the function, and run it.")

print("\n" + "="*60)
print("MODULE 4 COMPLETE.")
print("Next: module_05_real_world_project.py")
print("="*60)
