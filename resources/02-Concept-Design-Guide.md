# Concept Design Guide

## What is a Concept?

A **concept** is an independent, self-contained unit of functionality that:
- Serves exactly **one purpose**
- Maintains its own **private state**
- Provides **actions** to achieve its purpose
- Does **not depend** on other concepts
- Interacts with others only through **explicit synchronization**

Think of concepts as the "atoms" of your software—indivisible, independent, reusable.

## Anatomy of a Concept

Every concept has four essential elements:

### 1. PURPOSE (Why)

**A single sentence** explaining what this concept exists to do.

**Good examples**:
- "To represent a user's vote of approval on content"
- "To ensure a table is available when customer arrives"
- "To organize tasks into labeled categories"

**Bad examples** (multiple purposes):
- "To manage users and their preferences and notifications" ❌
- "To handle posts and comments and likes" ❌

**Test**: Can you say it in one sentence without "and"? If not, split it.

### 2. OPERATIONAL PRINCIPLE (How)

**A concrete story** showing the archetypal use case.

**Format**:
```
After [action1](params),
  [observable effect 1]
After [action2](params),
  [observable effect 2]
```

**Example (Upvote concept)**:
```
User sees a Post they like and upvotes it.
The Post's upvote count increases by one.
If the User upvotes again, the upvote is removed.
The count decreases by one.
```

**Why it matters**: This story becomes your primary test case and design guide.

### 3. STATE (What it knows)

**Private data** the concept maintains to fulfill its purpose.

**Format**:
```python
{
  "_field_name": type,  # Description
  "_another_field": type,  # Description
}
```

**Example (Reservation concept)**:
```python
{
  "_reservations": Dict[str, Reservation],  # Active reservations by ID
  "_tables": Dict[str, Table],  # Available tables
  "_next_id": int,  # Next reservation ID
}
```

**Rules**:
- All fields are **private** (prefix with `_`)
- **No shared state** with other concepts
- State only accessible through actions

### 4. ACTIONS (What it does)

**Public methods** that modify state to achieve the purpose.

**Format**:
```python
def action_name(param1: type, param2: type) -> return_type:
    """
    Description

    Pre-conditions:
    - What must be true before calling

    Post-conditions:
    - What will be true after success

    Raises:
    - Exceptions when preconditions fail
    """
```

**Example (TodoItem concept)**:
```python
def complete_todo(self, todo_id: str) -> dict:
    """
    Mark a todo item as completed

    Pre-conditions:
    - todo_id must exist
    - todo must not already be completed

    Post-conditions:
    - Todo status is 'completed'
    - Completion timestamp is set

    Raises:
    - ValueError if todo not found or already completed
    """
```

## How to Identify Concepts

### Start with User Stories

User story: "Users can create blog posts with tags and receive likes"

**Wrong approach**: Create a BlogPost class that knows about Users and Tags
**Right approach**: Identify independent concepts:

1. **User** - Manages user accounts
2. **Post** - Represents blog content
3. **Tag** - Organizes posts by labels
4. **Like** - Tracks appreciation

### Ask the "Single Purpose" Question

For each candidate concept, ask:

1. **What is its ONE purpose?** (Can you state it in one sentence?)
2. **Does it depend on others?** (Can it work in isolation?)
3. **Is it reusable?** (Could other projects use it?)
4. **Is the name a noun?** (Concepts are things, not processes)

### Common Concept Patterns

| Pattern | Purpose | Examples |
|---------|---------|----------|
| **Identity** | Who/what is this entity? | User, Account, Profile |
| **Lifecycle** | Track entity through stages | Session, Order, Workflow |
| **Collection** | Group related items | Category, Tag, Folder |
| **Relationship** | Connect two entities | Follow, Subscribe, Friend |
| **Action** | Record a user action | Like, Vote, Review |
| **Resource** | Manage limited resources | Inventory, Reservation, Quota |
| **Communication** | Enable messaging | Comment, Notification, Message |

### Example: E-commerce System

**User stories**:
- Browse products
- Add items to cart
- Place orders
- Make payments
- Track inventory
- Review products

**Identified concepts**:

1. **Product** - Represents items for sale
2. **Cart** - Collects items before purchase
3. **Order** - Records a purchase transaction
4. **Payment** - Handles money transactions
5. **Inventory** - Tracks product availability
6. **Review** - Enables product feedback

Each has a single, clear purpose and can work independently.

## Concept Independence

### The Golden Rule

> **NEVER import another concept's implementation.**

### Anti-Patterns (Don't Do This)

```python
# ❌ BAD: Direct import
from concepts.user import User
from concepts.post import Post

class Comment:
    def create(self, text, author_id, post_id):
        # Directly calling other concepts
        user = User().get_user(author_id)
        post = Post().get_post(post_id)
        # ...
```

### The Right Way (Synchronization)

```python
# ✅ GOOD: Comment is independent
class Comment:
    def create(self, comment_id, text, author_id, post_id):
        # Comment doesn't know about User or Post
        # Just stores the IDs
        self._comments[comment_id] = {
            'text': text,
            'author_id': author_id,
            'post_id': post_id
        }

# Synchronization layer handles interactions
def setup_post_comment_sync(post, comment):
    """When post deleted, delete its comments"""
    post.register_delete_handler(
        lambda event: comment.delete_all_by_post(event['post_id'])
    )
```

## Designing State

### Minimalism Principle

**Start with the absolute minimum state needed for the purpose.**

Example (Like concept):
```python
# Start minimal
{
  "_likes": Dict[str, Like]  # {like_id: {user_id, target_type, target_id}}
}

# Add only when needed
{
  "_likes": Dict[str, Like],
  "_like_counts": Dict[str, int],  # Cache for performance (added later)
}
```

### Invariants

**Define rules that must ALWAYS be true about state.**

Example (Reservation concept):
```python
# Invariants:
# 1. No two reservations for same table at overlapping times
# 2. reservation_count >= 0
# 3. Every reservation has a valid table_id
# 4. Past reservations are archived after 24 hours
```

**Test invariants** after every action.

### Private by Default

All state fields must be private:

```python
class TodoItem:
    def __init__(self):
        # ✅ Correct: private fields
        self._todos = {}
        self._next_id = 1

        # ❌ Wrong: public fields
        self.todos = {}  # Don't do this!
```

## Designing Actions

### Action Naming

Use **clear, specific verbs**:

✅ Good:
- `create_post()`
- `delete_user()`
- `complete_todo()`
- `upvote()`

❌ Bad:
- `do_stuff()`
- `handle()`
- `process()`

### Pre-conditions and Post-conditions

**Every action must define**:

1. **Pre-conditions** - What must be true to call this?
2. **Post-conditions** - What will be true after success?

Example:
```python
def make_reservation(self, table_id: str, time: datetime, guest: str):
    """
    Create a new reservation

    Pre-conditions:
    - table_id must exist
    - time must be in future
    - table must be available at time
    - guest name must be non-empty

    Post-conditions:
    - New reservation created
    - Table marked as unavailable at time
    - Reservation count increased by 1
    """
```

### Validation

**Check pre-conditions explicitly**:

```python
def make_reservation(self, table_id, time, guest):
    # Validate pre-conditions
    if table_id not in self._tables:
        raise ValueError(f"Table {table_id} not found")

    if time < datetime.now():
        raise ValueError("Cannot reserve in the past")

    if not guest or not guest.strip():
        raise ValueError("Guest name required")

    if self._is_table_booked(table_id, time):
        raise ValueError(f"Table {table_id} unavailable at {time}")

    # Pre-conditions satisfied, perform action
    reservation_id = self._generate_id()
    self._reservations[reservation_id] = {
        'table_id': table_id,
        'time': time,
        'guest': guest
    }

    return {'reservation_id': reservation_id}
```

### Return Values

**Actions should return deep copies**, not internal state:

```python
import copy

def get_todo(self, todo_id: str) -> dict:
    """Return todo details"""
    if todo_id not in self._todos:
        raise ValueError(f"Todo {todo_id} not found")

    # ✅ Return deep copy
    return copy.deepcopy(self._todos[todo_id])

    # ❌ Don't return reference
    # return self._todos[todo_id]  # External code could modify!
```

## Synchronization Contracts

Concepts don't call each other directly, but they can:

1. **Emit events** when actions occur
2. **Listen to events** from other concepts
3. **Define expected interactions** in SPEC.md

### Defining Synchronizations

In your concept's SPEC.md:

```markdown
## SYNCHRONIZATIONS

### Triggers (Events this concept emits)
- `Post.delete(post_id)` - When a post is deleted
- `Post.publish(post_id)` - When a post goes live

### Listens To (Events this concept reacts to)
- `User.delete(user_id)` - Delete all posts by this user
- `Tag.delete(tag_id)` - Remove tag from all posts
```

Implementation happens in `/synchronizations/` layer (see 04-Synchronization-Layer.md).

## Concept Specification (SPEC.md)

Every concept must have a SPEC.md file:

```markdown
# [ConceptName] Concept Specification

**Version**: 1.0
**Created**: YYYY-MM-DD
**Domain**: [Your domain]

---

## PURPOSE

[One sentence]

---

## OPERATIONAL PRINCIPLE

```
[Story of typical usage]
```

---

## STATE

```python
{
  "_field": type,  # Description
}
```

---

## ACTIONS

### action_name(params) -> return_type

**Pre-conditions**:
- [Condition 1]

**Post-conditions**:
- [Effect 1]

---

## SYNCHRONIZATIONS

### Triggers
- [Event this concept emits]

### Listens To
- [Event this concept reacts to]

---

## EXAMPLES

```python
# Example usage
concept = ConceptName()
result = concept.action(params)
```
```

See [templates/SPEC_TEMPLATE.md](templates/SPEC_TEMPLATE.md) for full template.

## Quality Checklist

Before finalizing a concept design, verify:

- [ ] **Single purpose** stated in one sentence
- [ ] **Operational principle** tells clear story
- [ ] **State is minimal** and private
- [ ] **Actions have** pre/post conditions
- [ ] **No imports** of other concepts
- [ ] **Synchronizations** are explicit
- [ ] **Name is a noun** (not verb or process)
- [ ] **Reusable** in other contexts
- [ ] **Testable** from operational principle

## Common Design Mistakes

### 1. Purpose Creep

```markdown
# ❌ Bad: Multiple purposes
PURPOSE: Manage user accounts and their posts and preferences

# ✅ Good: Split into separate concepts
User: Manage user accounts
Post: Represent blog posts
Preference: Store user preferences
```

### 2. Hidden Dependencies

```python
# ❌ Bad: Concept calls another directly
class Comment:
    def create(self, author_id):
        user = User().get_user(author_id)  # Hidden dependency!

# ✅ Good: Assume author_id is valid
class Comment:
    def create(self, author_id):
        # Just store the ID, don't validate
        # Validation happens in synchronization layer if needed
```

### 3. Exposed State

```python
# ❌ Bad: Public state
class TodoItem:
    def __init__(self):
        self.todos = {}  # Anyone can modify!

# ✅ Good: Private state with accessor
class TodoItem:
    def __init__(self):
        self._todos = {}

    def get_todo(self, todo_id):
        return copy.deepcopy(self._todos.get(todo_id))
```

### 4. God Concepts

```python
# ❌ Bad: Too many actions (>10)
class User:
    def register()
    def login()
    def logout()
    def create_post()        # Post concept's job
    def add_comment()        # Comment concept's job
    def send_notification()  # Notification concept's job
    def manage_settings()    # Settings concept's job
    # ... 15 more methods

# ✅ Good: Focused concepts
User: register, login, logout, delete
Post: create, update, delete, publish
Comment: create, edit, delete
Notification: send, mark_read
```

## Next Steps

1. **Practice**: Identify concepts in a simple domain (TodoList, Blog)
2. **Use template**: Fill out [templates/SPEC_TEMPLATE.md](templates/SPEC_TEMPLATE.md)
3. **Review examples**: See [examples/](examples/) directory
4. **Read next**: [03-Additive-Programming.md](03-Additive-Programming.md) to learn how to implement and extend concepts

---

**Key Takeaway**: A well-designed concept has a crystal-clear single purpose, private state, explicit actions with contracts, and no dependencies on other concepts. When in doubt, split into smaller concepts.
