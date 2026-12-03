"""Build alert dispatch records for one or more recipients."""

import copy

RESERVED_FIELDS = frozenset({"channel", "to", "msg", "priority"})


def _validate_text(value: object, name: str) -> str:
    """Validate and return a non-empty string value.

    Args:
        value: Value supplied by the caller.
        name: Parameter name used in error messages.

    Returns:
        The original string value.

    Raises:
        TypeError: If the value is not a string.
        ValueError: If the value is empty or only whitespace.
    """
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a string.")
    if not value.strip():
        raise ValueError(f"{name} cannot be empty.")
    return value


def notify(
    channel: str,
    message: str,
    *recipients: str,
    priority: str = "normal",
    **metadata: object,
) -> list[dict[str, object]]:
    """Return one dispatch record for each recipient.

    Args:
        channel: Delivery channel such as ``"sms"`` or ``"email"``.
        message: Alert text sent to every recipient.
        *recipients: Recipient identifiers.
        priority: Keyword-only delivery priority, ``"normal"`` by default.
        **metadata: Extra fields copied into every dispatch record.

    Returns:
        A list of dispatch dictionaries, one per recipient.

    Raises:
        TypeError: If a text argument or recipient is not a string.
        ValueError: If a text argument or recipient is empty, or metadata
            tries to override a required record field.
    """
    channel_value = _validate_text(channel, "channel")
    message_value = _validate_text(message, "message")
    priority_value = _validate_text(priority, "priority")

    conflicts = RESERVED_FIELDS.intersection(metadata)
    if conflicts:
        names = ", ".join(sorted(conflicts))
        raise ValueError(f"Metadata cannot override reserved fields: {names}.")

    recipient_values = [
        _validate_text(recipient, "recipient") for recipient in recipients
    ]

    records: list[dict[str, object]] = []
    for recipient in recipient_values:
        record: dict[str, object] = {
            "channel": channel_value,
            "to": recipient,
            "msg": message_value,
            "priority": priority_value,
        }
        record.update(copy.deepcopy(metadata))
        records.append(record)

    return records


def main() -> None:
    """Run a sample dispatch and print the records."""
    print(
        notify(
            "sms",
            "Server down",
            "ops1",
            "ops2",
            priority="high",
            region="south",
        )
    )


if __name__ == "__main__":
    main()
