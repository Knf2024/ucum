"""
===============================================================================
MODULE 1: VARIABLES & DATA TYPES
===============================================================================
YOUR TRANSLATION: Variables are deals. Data types are the currency of the deal.

Think of it this way:
- A VARIABLE is a labeled container. Like a folder in your deal file.
  You name it, you put something in it, you can change what's inside later.
- A DATA TYPE is what KIND of thing is in the folder.
  Is it a number? A name? A yes/no answer? A list of contacts?

You already do this. When you track a deal, you have:
  - The client name         (text)
  - The deal value           (number)
  - Whether it closed        (yes or no)
  - The date it closed       (date)
  - The stakeholders involved (a list)

That's EXACTLY what programming is. Labeling things and working with them.

HOW TO USE THIS FILE:
  You can run this entire file by typing in your terminal:
      python3 training/module_01_variables_and_data_types.py

  Or you can open a Python interactive shell:
      python3
  Then type any line below to see what it does. Type exit() to leave.
===============================================================================
"""

# ============================================================================
# LESSON 1: STRINGS (Text) - The Name on the Deal
# ============================================================================
# A string is text. Any text. Wrapped in quotes.
# You use strings every day: client names, email subjects, pitch decks.

client_name = "Meridian Health Systems"
deal_stage = "Negotiation"
your_role = "Strategic Advisor"

# Print means "show me on screen" -- it's how you see what's happening
print("=== LESSON 1: STRINGS (Text) ===")
print(client_name)
print(deal_stage)
print(your_role)

# You can combine strings. This is called CONCATENATION.
# Think of it as merging two talking points into one sentence.
introduction = "I'm " + your_role + " working with " + client_name
print(introduction)

# f-strings are the better way. The f stands for "format."
# Put variables inside curly braces {} and Python fills them in.
introduction_v2 = f"I'm {your_role} working with {client_name}"
print(introduction_v2)

# String methods -- things you can DO to text:
print(client_name.upper())          # MERIDIAN HEALTH SYSTEMS
print(client_name.lower())          # meridian health systems
print(deal_stage.replace("Negotiation", "Closed Won"))  # Change the stage
print(len(client_name))             # How many characters? Like a character count.

print()  # Blank line for readability


# ============================================================================
# LESSON 2: NUMBERS - The Financial Trail
# ============================================================================
# Two kinds of numbers:
#   int   = whole numbers (no decimals). Deal count, headcount, days.
#   float = decimal numbers. Revenue, percentages, conversion rates.

print("=== LESSON 2: NUMBERS ===")

deal_value = 450000              # int - four hundred fifty thousand
commission_rate = 0.12           # float - 12%
quarterly_target = 1200000.00    # float

# Math works exactly like you'd expect
commission = deal_value * commission_rate
print(f"Deal value: ${deal_value:,}")          # The :, adds commas
print(f"Commission rate: {commission_rate:.0%}")  # :.0% shows as percentage
print(f"Your commission: ${commission:,.2f}")   # :,.2f = commas + 2 decimals

# How far from target?
remaining = quarterly_target - deal_value
percent_to_target = deal_value / quarterly_target
print(f"Remaining to hit target: ${remaining:,.2f}")
print(f"Progress: {percent_to_target:.1%}")

# Common math operations:
# +   addition
# -   subtraction
# *   multiplication
# /   division
# **  exponent (power of)
# //  integer division (drops the decimal)
# %   modulo (the remainder after division)

# Compound growth example -- your money brain will love this
initial_investment = 10000
annual_return = 0.08
years = 10
future_value = initial_investment * (1 + annual_return) ** years
print(f"\n${initial_investment:,} at {annual_return:.0%} for {years} years = ${future_value:,.2f}")

print()


# ============================================================================
# LESSON 3: BOOLEANS - The Yes/No Decision
# ============================================================================
# A boolean is either True or False. That's it.
# Every negotiation has binary decision points. This is that.

print("=== LESSON 3: BOOLEANS ===")

deal_is_signed = True
client_is_responsive = True
competitor_involved = False
above_discount_threshold = False

print(f"Deal signed: {deal_is_signed}")
print(f"Competitor involved: {competitor_involved}")

# Comparison operators CREATE booleans:
# ==  equals (is this the same as that?)
# !=  not equals
# >   greater than
# <   less than
# >=  greater than or equal to
# <=  less than or equal to

revenue = 450000
target = 500000

print(f"\nRevenue >= target? {revenue >= target}")     # False
print(f"Revenue > 400000? {revenue > 400000}")          # True
print(f"Revenue == 450000? {revenue == 450000}")         # True
print(f"Revenue != target? {revenue != target}")         # True

# Boolean logic -- AND, OR, NOT
# and = BOTH must be true
# or  = AT LEAST ONE must be true
# not = flip it

green_light = deal_is_signed and client_is_responsive
print(f"\nGreen light to proceed (signed AND responsive): {green_light}")

risk_flag = competitor_involved or above_discount_threshold
print(f"Risk flag (competitor OR deep discount): {risk_flag}")

print()


# ============================================================================
# LESSON 4: NONE - The Empty Chair at the Table
# ============================================================================
# None means "nothing here yet." Not zero. Not empty text. NOTHING.
# It's the unsigned contract. The meeting not yet scheduled.

print("=== LESSON 4: NONE ===")

signed_date = None
assigned_rep = None

print(f"Signed date: {signed_date}")    # None
print(f"Has a signed date? {signed_date is not None}")  # False

# Later, when the deal closes:
signed_date = "2026-02-09"
print(f"Now signed date: {signed_date}")
print(f"Has a signed date? {signed_date is not None}")  # True

print()


# ============================================================================
# LESSON 5: TYPE CHECKING - Know What You're Working With
# ============================================================================
# type() tells you what kind of data something is.
# Like checking whether a document is a contract, an invoice, or a proposal.

print("=== LESSON 5: TYPE CHECKING ===")

print(type(client_name))        # <class 'str'>      -- string (text)
print(type(deal_value))         # <class 'int'>      -- integer (whole number)
print(type(commission_rate))    # <class 'float'>    -- float (decimal number)
print(type(deal_is_signed))     # <class 'bool'>     -- boolean (True/False)
print(type(signed_date))        # <class 'str'>      -- it's a string now
print(type(None))               # <class 'NoneType'> -- nothing

# Converting between types (CASTING):
# Sometimes you get a number as text and need to do math with it.
# Like getting "$500,000" from a form and needing the actual number.

text_number = "750000"
real_number = int(text_number)       # Convert text to integer
print(f"\nConverted '{text_number}' to number: {real_number + 1}")  # 750001

price = 99.99
price_as_text = str(price)           # Convert number to text
print(f"Price as text: '{price_as_text}'")

print()


# ============================================================================
# LESSON 6: PRACTICE EXERCISES
# ============================================================================
# These are for you to modify and experiment with.
# Change the values. Run the file. See what happens.
# Breaking things is how you learn. You can't break anything permanently here.

print("=== LESSON 6: YOUR TURN ===")
print("Modify the values below in this file, save it, and run it again.\n")

# Exercise 1: Build your own deal profile
my_name = "Your Name Here"          # <- Change this
my_biggest_deal = 0                  # <- Put a number here
my_win_rate = 0.0                    # <- Put your win rate (e.g., 0.73 for 73%)
am_i_ready_to_learn = True           # <- Keep this True

print(f"Name: {my_name}")
print(f"Biggest deal: ${my_biggest_deal:,}")
print(f"Win rate: {my_win_rate:.0%}")
print(f"Ready to learn Python: {am_i_ready_to_learn}")

# Exercise 2: Calculate something real
# Annual salary, monthly expenses, savings rate, projected savings in 5 years
annual_salary = 0          # <- Your number
monthly_expenses = 0       # <- Your number
monthly_savings = (annual_salary / 12) - monthly_expenses
annual_savings = monthly_savings * 12
five_year_projection = annual_savings * 5

print(f"\nMonthly savings: ${monthly_savings:,.2f}")
print(f"Annual savings: ${annual_savings:,.2f}")
print(f"5-year projection (no interest): ${five_year_projection:,.2f}")

print("\n" + "="*60)
print("MODULE 1 COMPLETE.")
print("Next: module_02_logic_and_decisions.py")
print("="*60)
