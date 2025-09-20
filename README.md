# Abundant vs. Deficient Number Analyzer

This Python script classifies a given positive integer as **Abundant**, **Deficient**, or **Perfect** based on the sum of its proper divisors.

---

## What Are Abundant, Deficient, and Perfect Numbers?

- **Abundant Number** → Sum of proper divisors > Number  
  Example: 12 → Divisors (1, 2, 3, 4, 6) → Sum = 16 > 12  
- **Deficient Number** → Sum of proper divisors < Number  
  Example: 8 → Divisors (1, 2, 4) → Sum = 7 < 8  
- **Perfect Number** → Sum of proper divisors = Number  
  Example: 28 → Divisors (1, 2, 4, 7, 14) → Sum = 28  

---

## How It Works

1. Prompts the user for a positive integer.  
2. Computes the **sum of divisors** (excluding the number itself).  
3. Compares the divisor sum with the number:  
   - If greater → **Abundant**  
   - If smaller → **Deficient**  
   - If equal → **Perfect**  
4. Prints the classification result.  

---

## How to Run

Save the file as `abundant_deficient_number_analyzer.py` and run it:

```bash
python abundant_deficient_number_analyzer.py
