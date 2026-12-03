# Topic 2: Lists, Tuples, Dictionaries and Sets

Topic 2 focuses on selecting the right collection for a problem and processing
collections safely and clearly. The main ideas are:

- **Lists:** Ordered, mutable collections support operations such as adding,
  removing and serving items in a queue.
- **Tuples:** Fixed-size, immutable records are useful for data that belongs
  together, such as a latitude and longitude pair.
- **Dictionaries:** Key-value mappings represent relationships such as SKU
  quantities or accounts and their followees.
- **Sets:** Unique values support fast membership checks and operations on
  relationships without duplicate entries.
- **Collection tools:** `Counter` can rank repeated values, while `deque`
  efficiently tracks recent events in sliding windows.
- **Validation and input preservation:** Validate collection shapes and
  values before processing, and avoid unexpectedly changing caller-owned data.

## Topic 2 Problem Overview

### P01 – Hospital OPD Queue Manager

Process patient registration, emergency priority, cancellations and service
operations. This exercise uses lists to maintain a waiting queue and a served
list, with tuples representing each operation.

### P02 – Delivery Route Waypoints

Analyze a list of latitude-longitude pairs to return the route's start point,
end point and bounding box. This exercise uses tuples for fixed coordinate
records and demonstrates that the input route remains unchanged.

### P03 – Multi-Warehouse Stock Consolidation

Combine SKU quantities from two warehouses and return the SKUs at or below a
reorder level. This exercise uses dictionaries for inventory and sorted lists
for stable low-stock results.

### P04 – Social Network Follow Suggestions

Recommend accounts followed by a user's followees while excluding the user and
accounts they already follow. This exercise combines dictionaries, sets and
`Counter` to rank suggestions deterministically.

### P05 – Card Fraud Velocity Detector

Identify the first transactions that exceed per-card transaction and device
thresholds. This exercise combines transaction tuples, dictionaries, sets and
`deque`-based sliding windows.

## Learning Outcome

Together, these assignments progress from basic list and tuple operations to
combining dictionaries, sets and collection utilities. They demonstrate how
to represent real-world data, validate it, and produce useful results without
unintended changes to the input.
