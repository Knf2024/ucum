"""
===============================================================================
MODULE 3: LOOPS & COLLECTIONS
===============================================================================
YOUR TRANSLATION: This is pipeline management and portfolio tracking.

You don't manage ONE deal. You manage dozens. Hundreds.
You need structures that hold MANY things, and you need ways to go
through them one by one, apply rules, filter, sort, and summarize.

Collections = your CRM database, your pipeline, your contact list.
Loops = processing every record, one at a time, automatically.

This is where code starts saving you HOURS of manual work.

RUN THIS FILE:
    python3 training/module_03_loops_and_collections.py
===============================================================================
"""

# ============================================================================
# LESSON 1: LISTS - Your Pipeline
# ============================================================================
# A list is an ordered collection of items. Like a ranked deal pipeline.
# Created with square brackets []. Items separated by commas.

print("=== LESSON 1: LISTS ===")

# A simple list of client names
pipeline = ["Acme Corp", "Globex Industries", "Initech", "Umbrella Co", "Stark Labs"]
print(f"Pipeline: {pipeline}")
print(f"Number of deals: {len(pipeline)}")  # len() = length = count

# ACCESS items by position (INDEX). Counting starts at 0, not 1.
# This trips everyone up at first. Just remember: first item = index 0.
print(f"First deal: {pipeline[0]}")     # Acme Corp
print(f"Second deal: {pipeline[1]}")    # Globex Industries
print(f"Last deal: {pipeline[-1]}")     # Stark Labs (negative = from the end)

# MODIFY the list
pipeline.append("Wayne Enterprises")    # Add to the end
print(f"After adding Wayne: {pipeline}")

pipeline.insert(0, "Priority One Inc")  # Insert at specific position
print(f"After inserting at top: {pipeline}")

removed = pipeline.pop()                # Remove and return the last item
print(f"Removed: {removed}")

pipeline.remove("Initech")              # Remove by name
print(f"After removing Initech: {pipeline}")

# CHECK membership
print(f"Is 'Acme Corp' in pipeline? {'Acme Corp' in pipeline}")     # True
print(f"Is 'Initech' in pipeline? {'Initech' in pipeline}")         # False

# SORT
pipeline.sort()                         # Alphabetical
print(f"Sorted: {pipeline}")

pipeline.sort(reverse=True)             # Reverse alphabetical
print(f"Reverse sorted: {pipeline}")

print()


# ============================================================================
# LESSON 2: DICTIONARIES - The Deal File
# ============================================================================
# A dictionary (dict) maps KEYS to VALUES. Like a file cabinet where
# every drawer has a label and contains specific information.
# Created with curly braces {}. Each entry is key: value.
#
# YOUR TRANSLATION: This IS your CRM record for a deal.

print("=== LESSON 2: DICTIONARIES ===")

deal = {
    "client": "Meridian Health",
    "value": 750000,
    "stage": "Negotiation",
    "champion": "Sarah Chen",
    "competitor": "Vendorly",
    "close_probability": 0.72,
    "signed": False
}

# ACCESS values by key
print(f"Client: {deal['client']}")
print(f"Value: ${deal['value']:,}")
print(f"Stage: {deal['stage']}")
print(f"Close probability: {deal['close_probability']:.0%}")

# UPDATE values
deal["stage"] = "Verbal Commit"
deal["close_probability"] = 0.90
print(f"Updated stage: {deal['stage']}")

# ADD new keys
deal["expected_close_date"] = "2026-03-15"
deal["notes"] = "Champion pushing for board approval this week"
print(f"Close date: {deal['expected_close_date']}")

# SAFE ACCESS with .get() -- won't crash if the key doesn't exist
# Like asking "is there a secondary contact?" without assuming there is one
secondary = deal.get("secondary_contact", "None assigned")
print(f"Secondary contact: {secondary}")

# SEE all keys and values
print(f"\nAll fields: {list(deal.keys())}")
print(f"Number of fields: {len(deal)}")

print()


# ============================================================================
# LESSON 3: FOR LOOPS - Processing the Pipeline
# ============================================================================
# A for loop goes through a collection, item by item, and does something
# with each one. This is you reviewing every deal in your pipeline on
# Monday morning.

print("=== LESSON 3: FOR LOOPS ===")

clients = ["Acme Corp", "Globex", "Initech", "Umbrella Co", "Stark Labs"]

# Basic loop: do something for EACH client
print("Morning pipeline review:")
for client in clients:
    print(f"  - Review status of {client}")

# Loop with index using enumerate()
# enumerate gives you both the position number AND the item
print("\nRanked pipeline:")
for rank, client in enumerate(clients, start=1):
    print(f"  #{rank}: {client}")

# Loop through a dictionary
print("\nDeal details:")
deal_summary = {"client": "Acme Corp", "value": 500000, "stage": "Proposal"}
for key, value in deal_summary.items():
    print(f"  {key}: {value}")

print()


# ============================================================================
# LESSON 4: FOR LOOPS WITH LOGIC - Filtering and Analysis
# ============================================================================
# This is where loops become powerful. Combine loops with if statements
# to filter, categorize, and analyze your data.

print("=== LESSON 4: LOOPS + LOGIC ===")

# A list of deal dictionaries -- this is your pipeline database
pipeline = [
    {"client": "Acme Corp",    "value": 250000, "stage": "Closed Won",  "prob": 1.0},
    {"client": "Globex",       "value": 800000, "stage": "Negotiation", "prob": 0.65},
    {"client": "Initech",      "value": 120000, "stage": "Discovery",   "prob": 0.20},
    {"client": "Umbrella Co",  "value": 950000, "stage": "Proposal",    "prob": 0.45},
    {"client": "Stark Labs",   "value": 1500000,"stage": "Negotiation", "prob": 0.70},
    {"client": "Wayne Ent",    "value": 300000, "stage": "Closed Lost", "prob": 0.0},
    {"client": "Oscorp",       "value": 600000, "stage": "Verbal",      "prob": 0.85},
]

# Calculate total pipeline value
total_value = 0
weighted_value = 0
for deal in pipeline:
    total_value += deal["value"]                        # += means "add to"
    weighted_value += deal["value"] * deal["prob"]      # weighted by probability

print(f"Total pipeline: ${total_value:,}")
print(f"Weighted pipeline: ${weighted_value:,.0f}")

# Filter: only show deals in negotiation
print("\nDeals in Negotiation:")
for deal in pipeline:
    if deal["stage"] == "Negotiation":
        print(f"  {deal['client']}: ${deal['value']:,} ({deal['prob']:.0%})")

# Find the biggest deal
biggest = pipeline[0]
for deal in pipeline:
    if deal["value"] > biggest["value"]:
        biggest = deal
print(f"\nBiggest deal: {biggest['client']} at ${biggest['value']:,}")

# Count deals by stage
stage_counts = {}
for deal in pipeline:
    stage = deal["stage"]
    if stage in stage_counts:
        stage_counts[stage] += 1
    else:
        stage_counts[stage] = 1

print("\nDeals by stage:")
for stage, count in stage_counts.items():
    print(f"  {stage}: {count}")

print()


# ============================================================================
# LESSON 5: WHILE LOOPS - Keep Going Until a Condition is Met
# ============================================================================
# A while loop keeps running AS LONG AS a condition is True.
# Like following up with a prospect until they respond or you hit your limit.

print("=== LESSON 5: WHILE LOOPS ===")

follow_ups = 0
max_attempts = 5
responded = False

print("Follow-up sequence:")
while follow_ups < max_attempts and not responded:
    follow_ups += 1
    print(f"  Attempt {follow_ups}: Sending follow-up...")

    # Simulate: they respond on attempt 3
    if follow_ups == 3:
        responded = True
        print(f"  >>> Client responded on attempt {follow_ups}!")

if not responded:
    print(f"  No response after {max_attempts} attempts. Moving on.")

print()


# ============================================================================
# LESSON 6: LIST COMPREHENSIONS - The Power Move
# ============================================================================
# A list comprehension builds a new list from an existing one in a single line.
# It's the most Pythonic thing you'll learn. It's efficient, clean, and elegant.
#
# YOUR TRANSLATION: It's like telling your assistant "give me all deals
# over 500K sorted by probability" and getting the answer instantly.

print("=== LESSON 6: LIST COMPREHENSIONS ===")

# Get all client names from the pipeline
names = [deal["client"] for deal in pipeline]
print(f"All clients: {names}")

# Get only high-value deals (value > 500K)
high_value = [deal for deal in pipeline if deal["value"] > 500000]
print(f"High-value deals: {[d['client'] for d in high_value]}")

# Get expected revenue for each active deal
expected = [
    f"{deal['client']}: ${deal['value'] * deal['prob']:,.0f}"
    for deal in pipeline
    if deal["prob"] > 0
]
print("Expected revenue per active deal:")
for item in expected:
    print(f"  {item}")

# Quick math with list comprehensions
values = [deal["value"] for deal in pipeline]
print(f"\nAll values: {values}")
print(f"Average deal size: ${sum(values) / len(values):,.0f}")
print(f"Max deal: ${max(values):,}")
print(f"Min deal: ${min(values):,}")

print()


# ============================================================================
# LESSON 7: TUPLES AND SETS - The Minor Players
# ============================================================================
# TUPLES: Like a list but IMMUTABLE (can't be changed after creation).
# Use for things that shouldn't change, like coordinates or fixed categories.
# Created with parentheses ().

print("=== LESSON 7: TUPLES AND SETS ===")

# These stages are fixed -- they shouldn't change during the program
STAGES = ("Discovery", "Qualification", "Proposal", "Negotiation",
          "Verbal", "Closed Won", "Closed Lost")
print(f"Available stages: {STAGES}")
print(f"First stage: {STAGES[0]}")

# SETS: An UNORDERED collection with NO DUPLICATES.
# Perfect for finding unique values, like "which industries are we selling to?"

industries = ["Healthcare", "Tech", "Finance", "Healthcare", "Tech",
              "Manufacturing", "Finance", "Healthcare"]
unique_industries = set(industries)
print(f"\nAll mentions: {industries}")
print(f"Unique industries: {unique_industries}")
print(f"We serve {len(unique_industries)} industries")

# Set operations -- these are powerful for comparing groups
my_clients = {"Acme", "Globex", "Initech", "Stark Labs"}
competitor_clients = {"Globex", "Umbrella", "Oscorp", "Stark Labs"}

overlap = my_clients & competitor_clients        # Intersection: both
only_mine = my_clients - competitor_clients       # Difference: only mine
all_clients = my_clients | competitor_clients     # Union: everyone

print(f"\nCompetitive overlap: {overlap}")
print(f"Exclusive to us: {only_mine}")
print(f"Total market: {all_clients}")

print()


# ============================================================================
# LESSON 8: PRACTICE EXERCISES
# ============================================================================

print("=== LESSON 8: YOUR TURN ===")

# Exercise 1: Build your own pipeline and calculate metrics
# Replace this data with your own (real or fictional)
my_pipeline = [
    {"client": "Client A", "value": 100000, "probability": 0.5},
    {"client": "Client B", "value": 200000, "probability": 0.8},
    {"client": "Client C", "value": 50000,  "probability": 0.3},
    # Add more deals here
]

total = sum(d["value"] for d in my_pipeline)
weighted = sum(d["value"] * d["probability"] for d in my_pipeline)
avg_prob = sum(d["probability"] for d in my_pipeline) / len(my_pipeline)

print(f"Your pipeline: ${total:,}")
print(f"Weighted forecast: ${weighted:,.0f}")
print(f"Average win probability: {avg_prob:.0%}")
print(f"Number of deals: {len(my_pipeline)}")

# Exercise 2: Find which deals need attention (probability < 50%)
at_risk = [d["client"] for d in my_pipeline if d["probability"] < 0.5]
print(f"At-risk deals: {at_risk}")

print("\n" + "="*60)
print("MODULE 3 COMPLETE.")
print("Next: module_04_functions.py")
print("="*60)
