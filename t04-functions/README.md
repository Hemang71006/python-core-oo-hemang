# Topic 4: Functions

Topic 4 focuses on writing reusable functions and composing behavior from
smaller pieces. The main ideas are:

- **Function arguments:** Use defaults, keyword-only arguments, `*args` and
  `**kwargs` to design flexible interfaces.
- **Return values:** Return multiple related results together and validate
  values before processing.
- **Higher-order functions and closures:** Create functions that accept or
  return other functions, and capture values in reusable rules.
- **Decorators:** Wrap functions to add behavior while preserving metadata
  with `functools.wraps`.
- **Resilience and caching:** Retry temporary failures and cache successful
  results with a time-to-live.
- **Dependency injection:** Supply clock and sleep functions to make
  time-dependent behavior easier to test.

## Topic 4 Problem Overview

### P01 – Forex Currency Converter

Convert an amount between currencies using default or custom exchange rates,
with an optional service fee.

**Concepts:** Default and keyword-only arguments, nested dictionaries and
input validation.

**Folder:** `t04-p01-forex-currency-converter`

### P02 – Patient BMI Screening

Calculate a patient's BMI, round it to two decimal places and return its health
category.

**Concepts:** Arithmetic, conditional classification, tuple returns and
input validation.

**Folder:** `t04-p02-patient-bmi-screening`

### P03 – Multi-Channel Alert Dispatcher

Create one independent dispatch record per recipient, including the channel,
message, priority and caller-provided metadata.

**Concepts:** `*args`, keyword-only arguments, `**kwargs` and safe copying of
metadata.

**Folder:** `t04-p03-multi-channel-alert-dispatcher`

### P04 – Composable Discount Rules Engine

Create reusable discount rules and apply them in sequence to a price.

**Concepts:** First-class functions, closures, functions that return
functions and rule pipelines.

**Folder:** `t04-p04-composable-discount-rules-engine`

### P05 – Resilient Exchange-Rate Client

Wrap an exchange-rate function with retries and time-limited caching.

**Concepts:** Decorator factories, closures, `functools.wraps`, dependency
injection and exception handling.

**Folder:** `t04-p05-resilient-exchange-rate-client`

## Learning Outcome

These assignments progress from practical function signatures to higher-order
functions and decorators. They demonstrate how to build reusable behavior,
validate inputs, and make external or time-dependent work more resilient.
