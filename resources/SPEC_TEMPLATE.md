# [ConceptName] Concept Specification

**Version**: 1.0
**Created**: YYYY-MM-DD
**Domain**: [Your Domain - e.g., Blog, E-commerce, Healthcare, Finance]

---

## PURPOSE

**[Single, clear sentence explaining why this concept exists]**

Examples:
- "To represent a user's vote of approval on content"
- "To ensure a table is available when customer arrives"
- "To organize tasks into labeled categories"

---

## OPERATIONAL PRINCIPLE

**[Archetypal usage scenario - tell a short story of this concept in action]**

This should be a concrete, typical use case that anyone can understand.

Example:
```
A User sees a Post they like and clicks the 'upvote' button.
The Post's upvote count increases by one.
If the User clicks 'upvote' again, the upvote is removed and the count decreases by one.
The User cannot upvote the same Post multiple times.
```

---

## STATE

Define the data this concept maintains internally.

### State Variables

```python
{
  "_variable_name": type,  # Description
  "_another_variable": type,  # Description
}
```

Example:
```python
{
  "_upvotes": Dict[str, Upvote],  # All upvotes by upvote_id
  "_user_upvotes": Dict[str, Set[str]],  # Track which users upvoted which posts
  "_next_id": int,  # Next upvote ID
}
```

### Invariants

**[Rules that must ALWAYS be true about the state]**

Examples:
- `upvote_count >= 0` (cannot be negative)
- `A user can have at most one upvote per post`
- `All upvote IDs are unique`

---

## ACTIONS

Define the operations this concept provides. Each action should serve the concept's purpose.

### `action_name(parameter1: type, parameter2: type) -> return_type`

**Description**: [What this action does in one sentence]

**Pre-conditions**:
- [What must be true before this action can execute]
- Example: User must be authenticated
- Example: Post must exist

**Post-conditions**:
- [What will be true after this action completes successfully]
- Example: User's upvote is recorded
- Example: Post's upvote_count increases by 1

**Raises**:
- [When does this action fail and how?]
- Example: `ValueError` if post does not exist
- Example: `ValueError` if user already upvoted

**Returns**:
- [Description of return value]
- Example: Dictionary with upvote details

---

### Example Actions

### `create_upvote(user_id: str, post_id: str) -> dict`

**Description**: Record a user's upvote on a post

**Pre-conditions**:
- user_id must be non-empty
- post_id must be non-empty
- User must not have already upvoted this post

**Post-conditions**:
- New upvote is created
- User-post mapping is recorded
- Upvote count for post increases by 1

**Raises**:
- `ValueError` if user_id or post_id is empty
- `ValueError` if user already upvoted this post

**Returns**:
- Dictionary: `{'upvote_id': str, 'user_id': str, 'post_id': str, 'created_at': datetime}`

---

### `remove_upvote(user_id: str, post_id: str) -> bool`

**Description**: Remove a user's upvote from a post

**Pre-conditions**:
- user_id must be non-empty
- post_id must be non-empty
- User must have previously upvoted this post

**Post-conditions**:
- Upvote is removed
- User-post mapping is removed
- Upvote count for post decreases by 1

**Raises**:
- `ValueError` if upvote does not exist

**Returns**:
- Boolean: `True` if upvote was removed

---

## SYNCHRONIZATIONS

Define how this concept interacts with others through the synchronization layer.

### Triggers (Events this concept emits)

Actions in this concept that other concepts might want to observe:

- `[ConceptName].[action_name]`: [When it's triggered and what information it carries]
- Example: `Upvote.create(user_id, post_id)` - Triggered when a new upvote is created
- Example: `Upvote.remove(user_id, post_id)` - Triggered when an upvote is removed

### Listens To (Events this concept reacts to)

Actions in OTHER concepts that this concept needs to respond to:

- `[OtherConcept].[action_name]`: [What this concept does in response]
- Example: `Post.delete(post_id)` - Remove all upvotes associated with the deleted post
- Example: `User.delete(user_id)` - Remove all upvotes by the deleted user

**Important**: Do NOT implement these interactions in the concept code. They will be implemented in `/synchronizations/`.

---

## EXAMPLES

### Basic Usage

```python
# Create concept instance
upvote = Upvote()

# User upvotes a post
result = upvote.create_upvote(user_id='u123', post_id='p456')
print(result)
# {'upvote_id': '1', 'user_id': 'u123', 'post_id': 'p456', 'created_at': ...}

# Get upvote count for post
count = upvote.get_upvote_count(post_id='p456')
print(count)  # 1

# User removes upvote
upvote.remove_upvote(user_id='u123', post_id='p456')

# Count is now zero
count = upvote.get_upvote_count(post_id='p456')
print(count)  # 0
```

### Edge Cases

```python
# Attempting to upvote twice
upvote.create_upvote(user_id='u123', post_id='p456')
upvote.create_upvote(user_id='u123', post_id='p456')
# Raises ValueError: User u123 already upvoted post p456

# Removing non-existent upvote
upvote.remove_upvote(user_id='u999', post_id='p456')
# Raises ValueError: Upvote not found
```

---

## REFERENCE IMPLEMENTATION

Point to similar concepts that can serve as implementation patterns:

- **Similar concept**: [Link or description]
- **Code style reference**: [Link or description]

Example:
```
Follow the pattern in existing Like concept - similar state/action structure.
Use pure functions wherever possible.
Keep external dependencies minimal (standard library preferred).
```

---

## TESTS TO IMPLEMENT

List the key scenarios that must be verified with tests:

### 1. Operational Principle Test
- [ ] Test the main success scenario described in the OP section
- Example: User upvotes a post, count increases; user upvotes again, count decreases

### 2. Pre-condition Tests
- [ ] Test that actions fail appropriately when pre-conditions are not met
- Example: Cannot upvote a non-existent post
- Example: Cannot upvote with empty user_id

### 3. Invariant Tests
- [ ] Verify that state invariants hold after every action
- Example: Upvote count never becomes negative
- Example: User cannot have duplicate upvotes on same post

### 4. Edge Cases
- [ ] [List specific edge cases for this concept]
- Example: Concurrent upvotes from the same user
- Example: Upvoting immediately after un-upvoting
- Example: Very large number of upvotes (performance)

### 5. Synchronization Tests
- [ ] Test that triggers emit correct events
- [ ] Test response to events from other concepts
- Example: When Post is deleted, all upvotes are removed

---

## CONSTRAINTS & DO-NOTS

### Implementation Constraints

- [ ] **Do NOT import other concepts**: No `from concepts.post import Post`
- [ ] **Do NOT add features unrelated to the PURPOSE**: Stay focused on the single purpose
- [ ] **Do NOT expose internal state directly**: All access through actions
- [ ] **Do NOT create implicit dependencies**: Use synchronization layer for interactions

### Domain Constraints

[Any business rules or domain-specific constraints]

Examples:
- Users cannot upvote their own posts
- Upvote count has a maximum limit of 1,000,000
- Upvotes are permanent (cannot be deleted, only removed)

---

## IMPLEMENTATION NOTES

[Optional: Any additional context, design decisions, or clarifications for the implementer]

Example:
```
Performance consideration: For high-traffic posts, consider caching upvote counts.
Security consideration: Rate-limit upvote actions to prevent abuse.
Future extension: May need to support different types of votes (upvote, downvote, super-vote).
```

---

## VALIDATION CHECKLIST

Before marking this concept as complete, verify:

- [ ] Purpose is stated in a single, clear sentence
- [ ] Operational Principle tells a concrete, understandable story
- [ ] All state variables and invariants are documented
- [ ] Every action has pre-conditions, post-conditions, and error cases defined
- [ ] Synchronization triggers and listeners are identified
- [ ] Test scenarios cover OP, pre-conditions, invariants, and edge cases
- [ ] Implementation has NO direct dependencies on other concepts
- [ ] Test coverage is >90%
- [ ] All state fields are private (start with `_`)
- [ ] All methods return deep copies (using `copy.deepcopy()`)

---

**Template Version**: 1.0
**Last Updated**: 2025-11-06

---

## Quick Reference

**Fill out these sections in order**:
1. PURPOSE (1 sentence)
2. OPERATIONAL PRINCIPLE (short story)
3. STATE (data structures)
4. ACTIONS (operations with contracts)
5. SYNCHRONIZATIONS (interactions)
6. EXAMPLES (usage examples)
7. TESTS (scenarios to verify)
8. CONSTRAINTS (what NOT to do)

**Remember**: A concept should be **independent**, **focused**, and **reusable**. If you find yourself saying "and also..." you probably need two concepts.
