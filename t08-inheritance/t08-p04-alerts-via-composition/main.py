"""
Problem: Escaping Class Explosion: Alerts via Composition
Author: Hemang
Date: 04-12-2026
"""


class BaseAlert:
    """Shared parent for the inheritance-based alert design."""

    channel_name: str = "ALERT"
    priority_name: str = "NORMAL"

    def format(self, message: str) -> str:
        """Decorate the message with the channel and priority markers."""
        return f"{self.channel_name}[{self.priority_name}]: {message}"

    def send(self, message: str) -> None:
        """Print the formatted alert message."""
        print(self.format(message))


# Part A: one subclass for every channel and priority combination.
class NormalEmailAlert(BaseAlert):
    """Email alert with normal priority."""

    channel_name = "EMAIL"
    priority_name = "NORMAL"


class UrgentEmailAlert(BaseAlert):
    """Email alert with urgent priority."""

    channel_name = "EMAIL"
    priority_name = "URGENT"


class NormalSmsAlert(BaseAlert):
    """SMS alert with normal priority."""

    channel_name = "SMS"
    priority_name = "NORMAL"


class UrgentSmsAlert(BaseAlert):
    """SMS alert with urgent priority."""

    channel_name = "SMS"
    priority_name = "URGENT"


class NormalSlackAlert(BaseAlert):
    """Slack alert with normal priority."""

    channel_name = "SLACK"
    priority_name = "NORMAL"


class UrgentSlackAlert(BaseAlert):
    """Slack alert with urgent priority."""

    channel_name = "SLACK"
    priority_name = "URGENT"


# Part B: composition replaces the subclass matrix with two small objects.
class Channel:
    """Base class for alert delivery channels."""

    name: str = "CHANNEL"

    def decorate(self, message: str) -> str:
        """Add the channel-specific prefix to the message."""
        return f"{self.name}{message}"


class EmailChannel(Channel):
    """Deliver alerts as email."""

    name = "EMAIL"


class SmsChannel(Channel):
    """Deliver alerts as SMS."""

    name = "SMS"


class SlackChannel(Channel):
    """Deliver alerts as Slack messages."""

    name = "SLACK"


class Priority:
    """Base class for alert priorities."""

    name: str = "NORMAL"

    def decorate(self, message: str) -> str:
        """Add the priority-specific marker to the message."""
        return f"[{self.name}]: {message}"


class Normal(Priority):
    """Mark an alert as normal priority."""

    name = "NORMAL"


class Urgent(Priority):
    """Mark an alert as urgent priority."""

    name = "URGENT"


class Alert:
    """Combine a channel and a priority through composition."""

    def __init__(self, channel: Channel, priority: Priority) -> None:
        self._channel = channel
        self._priority = priority

    def format(self, message: str) -> str:
        """Let the priority decorate first, then the channel."""
        return self._channel.decorate(self._priority.decorate(message))

    def send(self, message: str) -> None:
        """Print the formatted alert message."""
        print(self.format(message))


def main() -> None:
    """Run the composition sample and the equivalent inheritance alerts."""
    # Part B: one Alert class serves every channel and priority pair.
    Alert(channel=SmsChannel(), priority=Urgent()).send("Disk full")
    Alert(channel=EmailChannel(), priority=Normal()).send("Weekly report")

    # Part A: the same messages need a dedicated subclass for each pair.
    print("Inheritance equivalent:")
    UrgentSmsAlert().send("Disk full")
    NormalEmailAlert().send("Weekly report")


if __name__ == "__main__":
    main()
