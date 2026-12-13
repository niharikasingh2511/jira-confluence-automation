- Workflow: calculate compound interest with `work/moduel12-task/compound_interest.py` instead of computing it by hand.
- **When to use:**
  + The user asks for the future value, final amount or interest earned on a principal.
  + The inputs are a principal, an annual rate, a compounding frequency and a number of years.
  + Do not use it for loan repayments, regular deposits or inflation. The tool does not cover them.
- **Input format:**
  + Principal: amount greater than 0.
  + Annual rate: percent, so 5 means 5%. Convert 0.05 or "5 percent" to 5.
  + Compounds per year: whole number greater than 0. Monthly is 12, quarterly 4, daily 365, yearly 1.
  + Years: number greater than 0. Decimals are allowed.
  + If any value is missing, ask for it. Do not guess.
- **Processing steps:**
  + Run `python3 work/moduel12-task/compound_interest.py PRINCIPAL RATE COMPOUNDS YEARS`.
  + Example: `python3 work/moduel12-task/compound_interest.py 1000 5 12 10`.
  + If the tool exits with an error, report the message and ask for corrected input.
- **Output format:**
  + Bullets: Final amount, Interest earned, then the inputs used.
  + Copy the figures from the tool output. Do not recalculate them.
- **Constraints:**
  + Figures are rounded to 2 decimals. Say so if the user needs exact values.
  + Do not state the currency unless the user did.
