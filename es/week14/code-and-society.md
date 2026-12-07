# Who Does Your Code Serve? Python, Equity, and Justice

All semester you have written programs that make decisions: an `if` that blocks a library card, a loop that totals fines, a function that cleans up names, a robot that decides whether to move. Every one of those decisions was a choice made by a programmer. This chapter asks what those choices do to people, and gives you a few habits for writing code that serves everyone it touches.

None of this needs new Python. Everything below uses tools you already know: strings, `if` statements, lists, dictionaries, loops, and functions. Run each example yourself, in Jupyter or on Colab.

```{admonition} The big idea
:class: important
Code applies the same rule to everyone, very fast, and very consistently. That is exactly why a small unfair choice in code can affect thousands of people before anyone notices.
```

## 1. Who fits the form

Programs decide what counts as valid input. Here is a name check that looks reasonable:

```python
def is_valid_name(name):
    """A 'reasonable' check: letters only, at least two characters."""
    return name.isalpha() and len(name) >= 2

names = ["Alice", "O'Neil", "José", "Mary-Kate", "Nguyễn", "Li", "Van der Berg", "X"]

for name in names:
    print(f"{name:15} {'accepted' if is_valid_name(name) else 'REJECTED'}")
```

Run it. `O'Neil`, `Mary-Kate`, and `Van der Berg` are rejected because apostrophes, hyphens, and spaces aren't letters, and `X` is rejected for being one character. Real people have all of those names. A patron who can't register because the form rejects their name simply doesn't get a library card.

A fairer check asks only what the program truly needs:

```python
def is_valid_name(name):
    """Accept any name that isn't blank. Store it exactly as the person typed it."""
    return name.strip() != ""

for name in names:
    print(f"{name:15} {'accepted' if is_valid_name(name) else 'REJECTED'}")
```

The same idea applies to every field you require. If your program demands a home address, who doesn't have one? If it demands a phone number, an email address, or a middle name, who is left out? Each required field is a claim that *everyone* has that thing.

```{tip}
Store names exactly as people type them, and don't "fix" them with `.title()` or `.upper()`. Week 3's AI check shows what `.title()` does to "McDonald".
```

### Categories

When a program offers a fixed list of choices, the list decides who fits:

```python
GENDER_OPTIONS = ["Male", "Female"]   # who can't answer this honestly?

def record_gender(choice):
    if choice not in GENDER_OPTIONS:
        raise ValueError(f"'{choice}' is not an allowed option")
    return choice

try:
    record_gender("Nonbinary")
except ValueError as error:
    print("Error:", error)
```

Before you write a list of categories, ask two questions: does the program need this information at all, and if it does, can people describe themselves in their own words?

## 2. Averages hide gaps

Week 7 taught you to count with dictionaries. Here is circulation data from a small library system:

```python
loans = [
    {"branch": "Main",      "patrons": 4200, "loans": 21000},
    {"branch": "Northside", "patrons": 3100, "loans": 14900},
    {"branch": "Riverside", "patrons": 2600, "loans": 11300},
    {"branch": "Southside", "patrons": 1900, "loans":  3400},
]

total_loans = sum(b["loans"] for b in loans)
total_patrons = sum(b["patrons"] for b in loans)
print(f"System-wide: {total_loans / total_patrons:.1f} loans per patron")
```

About 4.3 loans per patron sounds fine. Now break the number down by branch, the habit called **disaggregation**:

```python
for b in loans:
    per_patron = b["loans"] / b["patrons"]
    flag = "  <-- far below the rest" if per_patron < 3 else ""
    print(f"{b['branch']:10} {per_patron:4.1f} loans per patron{flag}")
```

Southside's patrons borrow far less. The single average hid that completely. The number alone doesn't tell you *why* (fewer open hours? a smaller collection? fines that keep people away?), but it tells you where to look. A pattern is not a cause; it is a question worth asking.

## 3. Rules that sort people

Policies become code, and code applies them without exceptions. Here is a fine rule like many libraries once used:

```python
def can_borrow(fines_owed, limit=10.00):
    return fines_owed < limit

patrons = {"Ana": 0.00, "Ben": 12.50, "Chloe": 4.75, "Dev": 25.00}

for name, owed in patrons.items():
    print(f"{name:6} owes ${owed:5.2f}  can borrow: {can_borrow(owed)}")
```

The rule is the same for everyone, but its effects aren't. A $12.50 fine is a small annoyance for one family and a real barrier for another, and a blocked card often means children stop borrowing too. For this reason the American Library Association called fines a form of social inequity in 2019, and many libraries have since gone fine-free.

The lesson for programmers: when you write a rule into code, ask who it falls on hardest. Treating everyone the same is not always treating everyone fairly.

## 4. Bias in data and algorithms

Programs that learn from past data repeat the patterns in it. Here is a tiny "recommended for you" feature that suggests the most-borrowed titles:

```python
from collections import Counter

history = (["Popular Thriller"] * 40 + ["Celebrity Memoir"] * 30 +
           ["Bilingual Picture Book"] * 6 + ["Local History of Southside"] * 3)

counts = Counter(history)
print("Recommended for you:", [title for title, n in counts.most_common(2)])
```

The popular books get recommended, so they get borrowed more, so they get recommended more. The bilingual picture book and the local history may never appear, even for the patrons who would value them most. Nobody wrote "ignore Southside" into the code; the data did it.

Watch out for **proxy variables** too. A program that never sees race or income can still sort people by them through a ZIP code, a branch, or a language preference.

## 5. Access: who can use what you build

Who can use your program? Think about the library robot from Weeks 13 and 14:

- A robot that only responds to a touchscreen excludes patrons who can't see it or can't reach it.
- A robot that only speaks English excludes patrons who don't.
- A notebook that only runs on a powerful laptop excludes students without one. (That is one reason this book's notebooks also run on Google Colab.)

Small choices in your own code help. Print messages that make sense when read aloud by a screen reader. Don't use color as the only signal. And when your program reports something, explain it in words, the way the Week 14 capstone robot logs *why* it did each thing.

## 6. Privacy: what your program remembers

Week 9 taught you to write logs to files. Look at what this log keeps:

```python
checkouts = [("Ana", "Managing Anxiety"), ("Ben", "Learning English"), ("Ana", "Divorce and You")]

with open("checkout_log.txt", "w", encoding="utf-8") as log:
    for patron, title in checkouts:
        log.write(f"{patron} borrowed {title}\n")

print(open("checkout_log.txt", encoding="utf-8").read())
```

That file reveals what people are reading, and reading records can reveal health, immigration, family, and money matters. In Illinois, library registration and circulation records are confidential by law. A safer log keeps only what the program needs:

```python
from collections import Counter

topic_counts = Counter(title for _, title in checkouts)

with open("checkout_summary.txt", "w", encoding="utf-8") as log:
    for title, n in topic_counts.items():
        log.write(f"{title}: {n}\n")   # counts only, no names

print(open("checkout_summary.txt", encoding="utf-8").read())
```

Collect less, keep it for less time, and never link a person to what they read unless the job truly needs it.

## Designing for justice: a checklist

Before you call a program finished, ask:

1. **Who fits?** Which real names, addresses, and identities would my input checks reject?
2. **Who is missing?** Whose data isn't in my dataset, and what will my program do for them?
3. **Who is affected most?** Does a rule that treats everyone the same fall harder on some people?
4. **What does the average hide?** Did I break my results down by group?
5. **Who can use it?** Does it work without a touchscreen, without English, without a fast laptop?
6. **What does it remember?** Am I storing more about people than the program needs?

## Check your understanding

1. Rewrite `is_valid_name()` so it also rejects names longer than 100 characters. Is there anyone that could still exclude? Explain.
2. Add a fifth branch to the `loans` list with 800 patrons and 3,900 loans. How does the system-wide average change, and what does the per-branch breakdown show?
3. Change the fine rule so patrons under 18 are never blocked. Then explain one reason a library might choose to remove fines altogether instead.
4. Apply the checklist to your Week 14 capstone robot. Which question was hardest to answer?

```{admonition} Comprobación de IA
:class: tip
**What AI tools do here.** AI systems recommend, rank, and decide things about people, and they learn the patterns, including the unfair ones, in the data they were trained on.

**What you need to know to check them.** Everything in this chapter: who fits the input rules, what the average hides, who a rule falls on hardest, and what the program remembers.

**Try it.** Ask an AI to write a sign-up form validator for a library card. Run it on the eight names in Section 1. Who did it reject? (Not for graded work; see the course's AI Use Policy.)
```

## Optional Readings

- American Library Association. (2019). *Resolution on monetary library fines as a form of social inequity.*
- Benjamin, R. (2019). *Race after technology: Abolitionist tools for the New Jim Code.* Polity.
- Buolamwini, J., & Gebru, T. (2018). Gender shades: Intersectional accuracy disparities in commercial gender classification. *Proceedings of Machine Learning Research, 81*, 77–91.
- D'Ignazio, C., & Klein, L. F. (2020). *Data feminism.* MIT Press. Free online at [data-feminism.mitpress.mit.edu](https://data-feminism.mitpress.mit.edu/)
- Eubanks, V. (2018). *Automating inequality: How high-tech tools profile, police, and punish the poor.* St. Martin's Press.
- McKenzie, P. (2010). *Falsehoods programmers believe about names.* [kalzumeus.com](https://www.kalzumeus.com/2010/06/17/falsehoods-programmers-believe-about-names/)
- Noble, S. U. (2018). *Algorithms of oppression: How search engines reinforce racism.* NYU Press.
