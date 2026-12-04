# T08-P04: Escaping Class Explosion: Alerts via Composition

## Difficulty

Hard

## Industry Scenario

An alerting system started with `EmailAlert`, `SmsAlert` and `UrgentEmailAlert`.
Every new channel or priority doubles the number of classes, so the team
refactors the design: an `Alert` now holds a channel object and a priority
object instead of being a subclass of one.

## Problem Statement

Implement the alerting system twice. Part A uses inheritance and needs one
subclass for every channel and priority combination. Part B uses composition:
`Alert(channel, priority)` combines small channel and priority objects. Show
that both designs produce the same messages and explain the trade-off.

## Requirements

- Part A must contain at least six classes covering email, SMS and Slack, each
  with normal and urgent priority.
- Part B must provide `EmailChannel`, `SmsChannel`, `SlackChannel`,
  `Normal` and `Urgent`.
- `Alert(channel, priority)` must combine the two objects with `send(message)`.
- Channels must handle channel-specific formatting.
- Priorities must handle priority-specific formatting.
- Do not create a separate `Alert` subclass for each combination.
- Demonstrate the same scenarios in both implementations.
- Explain inheritance versus composition and its trade-off.

## Concepts Learned

- Class explosion caused by combinatorial inheritance
- Composition as an alternative to deep subclass trees
- Delegating behavior to collaborating objects
- Keeping one class responsible for one concern
- Refactoring between designs while keeping behavior stable

## Implementation Explanation

### Part A - inheritance

`BaseAlert` holds the shared formatting and `send()` logic. Each concrete
subclass only declares its channel and priority:

```text
NormalEmailAlert   NormalSmsAlert   NormalSlackAlert
UrgentEmailAlert   UrgentSmsAlert   UrgentSlackAlert
```

Six subclasses cover three channels times two priorities. Adding a fourth
channel or a third priority multiplies the class count again, which is the
class explosion problem.

### Part B - composition

The design splits the two independent concerns into small objects:

- `EmailChannel`, `SmsChannel` and `SlackChannel` each decorate a message with
  their channel marker.
- `Normal` and `Urgent` each decorate a message with their priority marker.
- `Alert` holds one channel and one priority and combines them.

`Alert.format()` asks the priority to decorate the message first and then asks
the channel to decorate the result, so `SmsChannel` plus `Urgent` produces
`SMS[URGENT]: Disk full`. Three channels and two priorities now need five small
classes instead of six subclasses, and each new channel or priority adds only
one class.

### Trade-off note

Inheritance is a good fit when behavior genuinely specializes a parent and the
number of combinations is small. It gives a clear "is-a" relationship and
shares code through `super()`. Composition is a better fit when two dimensions
vary independently, because it keeps classes small, avoids the combinatorial
explosion and lets behavior change at runtime by swapping an object. The cost
is that the relationship is "has-a": readers must look at the composed parts
to understand the whole, and simple cases may need a little more wiring.

## Sample Input

```python
Alert(channel=SmsChannel(), priority=Urgent()).send("Disk full")
Alert(channel=EmailChannel(), priority=Normal()).send("Weekly report")

print("Inheritance equivalent:")
UrgentSmsAlert().send("Disk full")
NormalEmailAlert().send("Weekly report")
```

## Sample Output

```text
SMS[URGENT]: Disk full
EMAIL[NORMAL]: Weekly report
Inheritance equivalent:
SMS[URGENT]: Disk full
EMAIL[NORMAL]: Weekly report
```

The first two lines are produced by the composition design and match the
expected assignment output. The last two lines show that the inheritance
design produces exactly the same messages.

## How to Run

From this problem folder:

```powershell
python main.py
```
