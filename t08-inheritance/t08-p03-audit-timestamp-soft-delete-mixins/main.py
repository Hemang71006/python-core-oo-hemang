"""
Problem: Audit, Timestamp and Soft-Delete Mixins for Hospital Billing
Author: Hemang
Date: 04-12-2026
"""

from datetime import datetime, timezone


class Base:
    """Provide the shared record identity and execution log."""

    def __init__(self, invoice_id: int) -> None:
        if isinstance(invoice_id, bool) or not isinstance(invoice_id, int):
            raise TypeError("invoice_id must be an integer.")
        if invoice_id <= 0:
            raise ValueError("invoice_id must be positive.")

        self.invoice_id = invoice_id
        self.log: list[str] = []

    def save(self) -> None:
        # Persist the record itself at the end of the cooperative chain.
        self.log.append("base:persisted")


class AuditMixin(Base):
    """Record an audit marker before the record is persisted."""

    def save(self) -> None:
        # Record the audit step, then continue along the cooperative chain.
        self.log.append("audit:begin")
        super().save()


class TimestampMixin(Base):
    """Stamp the record with a creation time on its first save."""

    created_at: datetime | None = None

    def save(self) -> None:
        # Set the creation time once so later saves keep the original value.
        if self.created_at is None:
            self.created_at = datetime.now(timezone.utc)
        self.log.append("timestamp:set")
        super().save()


class SoftDeleteMixin(Base):
    """Flag removed records instead of erasing them from storage."""

    deleted: bool = False
    deleted_at: datetime | None = None

    def save(self) -> None:
        # Check the soft-delete flag and keep the moment the record was removed.
        if self.deleted and self.deleted_at is None:
            self.deleted_at = datetime.now(timezone.utc)
        self.log.append("softdelete:check")
        super().save()

    def soft_delete(self) -> None:
        """Mark the record as removed without deleting its stored data."""
        self.deleted = True

    def restore(self) -> None:
        """Undo a soft delete so the record becomes active again."""
        self.deleted = False
        self.deleted_at = None


class Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base):
    """Represent a hospital invoice with audit, timestamp and soft delete."""


def main() -> None:
    """Run the hospital billing mixin example."""
    inv = Invoice(invoice_id=77)
    inv.save()

    print([cls.__name__ for cls in Invoice.__mro__])
    print(inv.log)


if __name__ == "__main__":
    main()
