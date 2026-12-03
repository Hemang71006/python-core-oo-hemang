"""Suggest accounts to follow using a dict of follow sets."""

from collections import Counter


def suggest_follows(
    follows: dict[str, set[str]],
    user: str,
) -> list[tuple[str, int]]:
    """Suggest accounts the user does not follow yet.

    A candidate is an account followed by someone the user already follows.
    Candidates are ranked by how many of the user's followees follow them, with
    ties sorted alphabetically. The user and accounts the user already follows
    are never suggested.

    Args:
        follows: Account-to-following-set mapping for the social network.
        user: Account for whom suggestions are generated.

    Returns:
        A list of ``(account, score)`` tuples sorted by score (highest first)
        and then by account name.

    Raises:
        TypeError: If ``follows`` is not a dict or a follow set is not a set.
        ValueError: If an account name is not a non-empty string.
    """
    if not isinstance(follows, dict):
        raise TypeError("follows must be a dict.")
    if not isinstance(user, str) or not user.strip():
        raise ValueError("user must be a non-empty string.")

    for account, following in follows.items():
        if not isinstance(account, str) or not account.strip():
            raise ValueError(f"Invalid account name: {account!r}")
        if not isinstance(following, set):
            raise TypeError(f"Follow set for {account!r} must be a set.")
        for name in following:
            if not isinstance(name, str) or not name.strip():
                raise ValueError(f"Invalid follow name in {account!r}: {name!r}")

    user_follows: set[str] = follows.get(user, set())
    scores: Counter[str] = Counter()
    for followee in user_follows:
        for candidate in follows.get(followee, set()):
            if candidate == user or candidate in user_follows:
                continue
            scores[candidate] += 1

    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


def main() -> None:
    """Run the workbook sample and display the suggestions."""
    follows = {
        "asha": {"ravi", "meena", "kiran"},
        "ravi": {"meena", "john"},
        "meena": {"john", "kiran", "priya"},
        "kiran": {"asha"},
    }
    user = "asha"

    print(suggest_follows(follows, user))


if __name__ == "__main__":
    main()
