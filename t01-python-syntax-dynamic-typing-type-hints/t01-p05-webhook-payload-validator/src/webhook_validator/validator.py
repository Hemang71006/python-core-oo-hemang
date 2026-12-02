"""Validate payment webhook payloads from TypedDict annotations at runtime."""

from typing import (
    Any,
    Literal,
    NotRequired,
    TypedDict,
    get_args,
    get_origin,
    get_type_hints,
)


class PaymentEvent(TypedDict):
    """Schema for a payment provider's webhook payload."""

    event_id: str
    amount: int
    currency: Literal["INR", "USD"]
    metadata: NotRequired[dict[str, str]]


def _type_name(annotation: object) -> str:
    """Return a readable name for an expected or observed type."""
    if not isinstance(annotation, type):
        # Parameterized types such as dict[str, str] are not plain classes.
        origin = get_origin(annotation)
        if origin is not None:
            arguments = get_args(annotation)
            if arguments:
                argument_names = ", ".join(_type_name(item) for item in arguments)
                return f"{getattr(origin, '__name__', str(origin))}[{argument_names}]"
        return str(annotation)

    return annotation.__name__


def _matches_type(value: object, annotation: object) -> bool:
    """Check a value against an annotation using origin and argument data."""
    if annotation is Any:
        return True

    origin = get_origin(annotation)

    # Literal stores its allowed values as annotation arguments.
    if origin is Literal:
        return value in get_args(annotation)

    # A dict annotation can be checked recursively: dict[str, str] means
    # every key and every value must itself match its declared type.
    if origin is dict:
        if not isinstance(value, dict):
            return False

        arguments = get_args(annotation)
        if len(arguments) != 2:
            return False

        key_type, value_type = arguments
        return all(
            _matches_type(key, key_type) and _matches_type(item, value_type)
            for key, item in value.items()
        )

    if isinstance(annotation, type):
        # bool is a subclass of int, but True/False are not integer amounts.
        # The explicit guard leaves bool annotations able to accept booleans.
        if annotation is int and isinstance(value, bool):
            return False
        return isinstance(value, annotation)

    return False


def _field_annotation(annotation: object) -> tuple[bool, object]:
    """Unwrap NotRequired and report whether the field may be omitted."""
    if get_origin(annotation) is NotRequired:
        arguments = get_args(annotation)
        if arguments:
            return True, arguments[0]
    return False, annotation


def validate(payload: dict[str, object], schema: type[Any]) -> list[str]:
    """Validate a webhook payload against a TypedDict schema.

    Every problem is reported, in schema field order, instead of stopping at
    the first mismatch. The supplied payload is never modified.

    Args:
        payload: Decoded webhook data to check.
        schema: A TypedDict class whose annotations describe the payload.

    Returns:
        A list of human-readable validation errors. An empty list means the
        payload is valid.
    """
    errors: list[str] = []

    # include_extras=True keeps NotRequired wrappers visible so optional
    # fields can be recognized from the annotation itself.
    annotations = get_type_hints(schema, include_extras=True)

    for field, annotation in annotations.items():
        is_optional, field_type = _field_annotation(annotation)

        if field not in payload:
            if not is_optional:
                errors.append(f"{field}: missing required field")
            continue

        value = payload[field]

        if get_origin(field_type) is Literal:
            allowed_values = get_args(field_type)
            if not _matches_type(value, field_type):
                allowed_text = ", ".join(str(item) for item in allowed_values)
                errors.append(f"{field}: expected one of {allowed_text}, got {value}")
            continue

        if not _matches_type(value, field_type):
            errors.append(
                f"{field}: expected {_type_name(field_type)}, "
                f"got {_type_name(type(value))}"
            )

    return errors


def main() -> None:
    """Validate the workbook sample payload and display the errors."""
    sample_payload: dict[str, object] = {
        "event_id": 123,
        "amount": "500",
        "currency": "EUR",
    }

    print(validate(sample_payload, PaymentEvent))


if __name__ == "__main__":
    main()
