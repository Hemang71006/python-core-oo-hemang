# T02-P04: Social Network Follow Suggestions

## Industry Scenario

A social app wants to help people discover new accounts. It suggests people
that the accounts you already follow are following.

## Problem Statement

Implement a function in `src/follow_suggestions/suggestions.py` that takes a
dictionary of follow sets and a user. It returns accounts the user does not
follow yet, ranked by how many of the user's followees follow each account.

The user and accounts the user already follows must never be suggested.

## Concepts Used

- Dictionaries mapping accounts to sets of accounts
- Sets for fast membership checks and unique follow relationships
- A `Counter` to score each suggested account
- Sorted output with a count and name tie-breaker
- Input validation with `TypeError` and `ValueError`

## Function Signature

```python
def suggest_follows(
    follows: dict[str, set[str]],
    user: str,
) -> list[tuple[str, int]]:
```

## Sample Input

```python
follows = {
    "asha": {"ravi", "meena", "kiran"},
    "ravi": {"meena", "john"},
    "meena": {"john", "kiran", "priya"},
    "kiran": {"asha"},
}
user = "asha"
```

## Sample Output

```text
[('john', 2), ('priya', 1)]
```

## Approach

1. Validate the follow dictionary, its sets and all account names.
2. Read the accounts the user already follows.
3. For each followee, read the accounts they follow.
4. Skip the user and accounts the user already follows.
5. Count how many followees follow each remaining account.
6. Sort by count (highest first), then by account name.

## Important Edge Cases

- A user with no follow entry gets no suggestions.
- Accounts followed by only one followee appear with a score of 1.
- Already followed accounts are excluded even when many people follow them.
- The user is excluded even when followees follow them back.
- Ties are sorted alphabetically for stable output.
- Empty strings, non-set follow values and non-string names are rejected.
- The input dictionary and sets are not modified.

## How to Run the Program

From the repository root:

```powershell
& .\.venv\Scripts\python.exe t02-list-tuple-dict-set/t02-p04-social-network-follow-suggestions/src/follow_suggestions/suggestions.py
```
