# Topic 3: Comprehensions

Topic 3 explores concise ways to build collections from existing data. The
main ideas are:

- **List comprehensions:** Filter and transform records into a new list.
- **Dictionary comprehensions:** Build mappings while grouping or updating
  records.
- **Set comprehensions:** Collect unique values from data.
- **Nested comprehensions:** Process two-dimensional structures such as seat
  grids.
- **Generator expressions:** Process values lazily to reduce memory use for
  large inputs.

## Topic 3 Problem Overview

### P01 – In-Stock Product Listing

Filter product records to keep items with available stock and return their
names in uppercase.

**Concepts:** List comprehensions, filtering, transformation and validation.

**Folder:** `t03-p01-in-stock-product-listing`

### P02 – Department-wise Salary Revision

Keep Engineering employees, apply a 10% salary increase, and return the new
salaries rounded to whole rupees.

**Concepts:** Dictionary comprehensions, grouping, transformations and
validation.

**Folder:** `t03-p02-department-wise-salary-revision`

### P03 – Suspicious IP Extraction from Server Logs

Find IP addresses that produced HTTP status codes of 500 or higher, and return
their sorted list with the error count for each address.

**Concepts:** Set and dictionary comprehensions, filtering and aggregation.

**Folder:** `t03-p03-suspicious-ip-extraction-from-server-logs`

### P04 – Cinema Seat Availability Grid

Analyze a cinema seat grid to list free seats and calculate row and column
occupancy.

**Concepts:** Nested list comprehensions, `enumerate()`, `zip()` and
two-dimensional data.

**Folder:** `t03-p04-cinema-seat-availability-grid`

### P05 – Memory-Efficient Revenue Aggregation

Compare list-comprehension and generator-based revenue totals for orders above
1000, including the peak memory used by each approach.

**Concepts:** List comprehensions, generator expressions and lazy evaluation.

**Folder:** `t03-p05-memory-efficient-revenue-aggregation`

## Learning Outcome

These assignments demonstrate how comprehensions can make filtering,
transformation and grouping expressive and readable. They also show when a
generator is preferable to building a complete collection in memory.
