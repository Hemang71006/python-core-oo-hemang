# T08-P03: Audit, Timestamp and Soft-Delete Mixins for Hospital Billing

## Difficulty

Hard

## Industry Scenario

Compliance requires every hospital invoice to be stamped with a creation
time, audited whenever it is saved and soft-deleted instead of permanently
removed. Several models need exactly the same behaviors, so the team extracts
them into reusable mixins and composes them per model.

## Problem Statement

Build cooperative mixins `TimestampMixin`, `AuditMixin` and
`SoftDeleteMixin` on top of a `Base` model, then create
`Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base)`.
Every `save()` must call `super().save()` exactly once so the steps run in
Method Resolution Order. Print the MRO and the order in which the steps ran.

## Requirements

- `Base` implements `save()` and records `base:persisted`.
- `TimestampMixin.save()` sets a creation timestamp and records
  `timestamp:set`.
- `AuditMixin.save()` records `audit:begin`.
- `SoftDeleteMixin.save()` checks the soft-delete flag and records
  `softdelete:check`.
- Every mixin's `save()` calls `super().save()` exactly once.
- Use cooperative multiple inheritance and the exact declaration
  `Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base)`.
- Demonstrate the real MRO with `Invoice.__mro__`.
- Keep a `log` list that records the execution order.
- Set the timestamp only when appropriate.
- Provide a soft-delete operation and explain how it differs from a permanent
  delete.

## Concepts Learned

- Mixins as small, reusable behavior units
- Multiple inheritance
- Cooperative `super()` calls
- Method Resolution Order (MRO)
- Reading an MRO with `__mro__`
- Soft delete versus permanent delete

## Implementation Explanation

`Base` owns the record identity and the shared `log` list. Each mixin adds one
step and hands control to the next class with `super().save()`, so no mixin
calls `Base` directly.

### Method Resolution Order

`Invoice` declares four bases:

```python
Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base)
```

Python builds the MRO with the C3 linearization algorithm, which keeps each
class before its parents and preserves the order of the base list. The result
is:

```text
Invoice -> AuditMixin -> TimestampMixin -> SoftDeleteMixin -> Base -> object
```

### Cooperative `super()` call sequence

`Invoice` does not define `save()`, so the lookup starts at the first class in
the MRO that does:

1. `Invoice` - no `save()`, continue.
2. `AuditMixin.save()` appends `audit:begin`, then calls `super().save()`.
3. `TimestampMixin.save()` sets `created_at` on the first save, appends
   `timestamp:set`, then calls `super().save()`.
4. `SoftDeleteMixin.save()` checks the soft-delete flag, appends
   `softdelete:check`, then calls `super().save()`.
5. `Base.save()` appends `base:persisted` and ends the chain.

The log therefore becomes:

```text
['audit:begin', 'timestamp:set', 'softdelete:check', 'base:persisted']
```

Each `super()` call is resolved from the *instance's* MRO, not from the
mixin's own class, which is exactly what makes cooperative multiple
inheritance work.

### Why the timestamp is set only once

`TimestampMixin` sets `created_at` only when it is still `None`. A later
`save()` keeps the original creation time instead of moving it forward.

### Soft delete versus permanent delete

`soft_delete()` only sets the `deleted` flag, so the record stays in storage
and can be restored by `restore()`. A permanent delete would remove the row
from storage and could never be undone. When a soft-deleted record is saved
again, `SoftDeleteMixin` keeps the moment it was removed in `deleted_at`.

## Sample Input

```python
inv = Invoice(invoice_id=77)
inv.save()

print([cls.__name__ for cls in Invoice.__mro__])
print(inv.log)
```

## Sample Output

```text
['Invoice', 'AuditMixin', 'TimestampMixin', 'SoftDeleteMixin', 'Base', 'object']
['audit:begin', 'timestamp:set', 'softdelete:check', 'base:persisted']
```

## How to Run

From this problem folder:

```powershell
python main.py
```
