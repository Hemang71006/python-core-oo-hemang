"""
Problem: Consistent API Error Responses
Author: Hemang
Date: 04-12-2026

Map application and unknown exceptions to one API error contract.
Internal causes are logged, never returned to the client.
"""

import logging

logger = logging.getLogger(__name__)


class AppError(Exception):
    """Base class for application errors that map to an API response."""

    status: int = 500
    code: str = "INTERNAL"

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class UserNotFound(AppError):
    """Raised when a requested user does not exist (HTTP 404)."""

    status = 404
    code = "USER_NOT_FOUND"

    def __init__(self, user_id: int) -> None:
        super().__init__(f"User {user_id} not found")


class ServiceUnavailable(AppError):
    """Raised when a dependency is unavailable (HTTP 503)."""

    status = 503
    code = "SERVICE_UNAVAILABLE"

    def __init__(self, resource: str) -> None:
        super().__init__(f"{resource} is unavailable")


def to_response(exc: Exception) -> tuple[int, dict[str, object]]:
    """Convert an exception into a consistent (status, body) API response."""
    if isinstance(exc, AppError):
        body: dict[str, object] = {"error": {"code": exc.code, "message": exc.message}}
        return exc.status, body

    # Unknown errors are logged with their cause but never exposed.
    logger.error("unhandled exception", exc_info=exc)
    return 500, {"error": {"code": "INTERNAL", "message": "Internal server error"}}


def main() -> None:
    """Run the API error response example."""
    logging.basicConfig(level=logging.ERROR, format="%(levelname)s: %(message)s")

    print(to_response(UserNotFound(42)))

    # A low-level timeout is wrapped and chained, then logged, not exposed.
    try:
        try:
            raise TimeoutError("database timeout")
        except TimeoutError as exc:
            logger.error("low-level failure: %s", exc)
            raise ServiceUnavailable("orders") from exc
    except ServiceUnavailable as exc:
        print(to_response(exc))

    print(to_response(ValueError("db password is x")))


if __name__ == "__main__":
    main()
