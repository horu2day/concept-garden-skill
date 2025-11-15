# Additive Programming Guide

## Core Philosophy

> **"Never modify working code. Only add to it."**

Additive Programming is a development approach where you grow systems by **adding** new code rather than **changing** existing code. This creates more stable, flexible, and maintainable systems.

## Why Additive Programming?

### The Problem with Modification

Traditional development:
```python
# Working function
def calculate_price(items):
    return sum(item.price for item in items)

# Later: Need to add tax
# ❌ Modify existing function (risky!)
def calculate_price(items, include_tax=False, tax_rate=0.1):
    total = sum(item.price for item in items)
    if include_tax:
        total *= (1 + tax_rate)
    return total
    # Now we broke all existing code that expects old signature!
```

**Problems**:
- Breaks existing callers
- Tests need updating
- Introduces bugs
- Creates cascading changes

### The Additive Approach

```python
# Original function (unchanged)
def calculate_price(items):
    return sum(item.price for item in items)

# ✅ Add new function
def calculate_price_with_tax(items, tax_rate=0.1):
    subtotal = calculate_price(items)  # Reuse!
    return subtotal * (1 + tax_rate)

# ✅ Add another variant
def calculate_price_with_discount(items, discount_rate):
    subtotal = calculate_price(items)
    return subtotal * (1 - discount_rate)

# ✅ Combine additions
def calculate_final_price(items, tax_rate=0.1, discount_rate=0):
    subtotal = calculate_price(items)
    discounted = subtotal * (1 - discount_rate)
    final = discounted * (1 + tax_rate)
    return final
```

**Benefits**:
- Old code still works
- Tests don't break
- No cascading changes
- Clear evolution history

## Core Techniques

### 1. Composition Over Modification

**Build new behavior by combining existing functions.**

```python
# Base functions (stable)
def validate_email(email: str) -> bool:
    return '@' in email and '.' in email.split('@')[1]

def validate_password(password: str) -> bool:
    return len(password) >= 8

# Add new validation by composing
def validate_user_input(email: str, password: str) -> tuple[bool, str]:
    """Additive: combines existing validators"""
    if not validate_email(email):
        return False, "Invalid email"
    if not validate_password(password):
        return False, "Password too short"
    return True, "Valid"

# Add more validation later
def validate_user_input_strict(email: str, password: str, username: str) -> tuple[bool, str]:
    """Extends validation without modifying existing"""
    valid, msg = validate_user_input(email, password)
    if not valid:
        return valid, msg

    # Additional validation
    if len(username) < 3:
        return False, "Username too short"

    return True, "Valid"
```

### 2. Extension Functions

**Add capabilities without modifying original class.**

```python
# Original concept (stable)
class TodoItem:
    def __init__(self):
        self._todos = {}

    def create_todo(self, todo_id, text):
        self._todos[todo_id] = {'text': text, 'completed': False}

    def complete_todo(self, todo_id):
        self._todos[todo_id]['completed'] = True

# ✅ Add new capabilities through extension
class TodoItemWithPriority(TodoItem):
    """Additive: extends without modifying base"""

    def create_todo_with_priority(self, todo_id, text, priority):
        # Reuse base functionality
        self.create_todo(todo_id, text)
        # Add new state
        self._todos[todo_id]['priority'] = priority

    def get_high_priority_todos(self):
        return [t for t in self._todos.values()
                if t.get('priority') == 'high']

# Or use composition
class TodoPriorityManager:
    """Additive: adds priority tracking as separate concern"""

    def __init__(self, todo_item: TodoItem):
        self._todo_item = todo_item
        self._priorities = {}

    def set_priority(self, todo_id, priority):
        self._priorities[todo_id] = priority

    def get_by_priority(self, priority):
        # Works with existing TodoItem
        todos = self._todo_item.list_todos()
        return [t for t in todos
                if self._priorities.get(t['id']) == priority]
```

### 3. Generic Operations

**Add behavior to existing types without modifying them.**

```python
# Base implementation
class NumberCalculator:
    @staticmethod
    def add(a, b):
        return a + b

# ✅ Add support for new types generically
def add_with_type_support(a, b):
    """Generic operation that handles multiple types"""

    # Delegate to appropriate handler
    handlers = {
        (int, int): lambda x, y: x + y,
        (str, str): lambda x, y: x + y,
        (list, list): lambda x, y: x + y,
        (dict, dict): lambda x, y: {**x, **y},
    }

    key = (type(a), type(b))
    handler = handlers.get(key)

    if handler:
        return handler(a, b)

    # Fall back to original
    return NumberCalculator.add(a, b)

# Later: Add support for custom types
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

# ✅ Extend generic operation
original_add = add_with_type_support

def add_with_vector_support(a, b):
    """Additive: extends generic operation"""

    if isinstance(a, Vector) and isinstance(b, Vector):
        return Vector(a.x + b.x, a.y + b.y)

    # Delegate to previous implementation
    return original_add(a, b)
```

### 4. Layering

**Add cross-cutting concerns as separate layers.**

```python
# Original concept (stable)
class User:
    def create_user(self, user_id, email):
        self._users[user_id] = {'email': email}
        return {'user_id': user_id}

# ✅ Add logging layer
class LoggedUser(User):
    """Additive: logs all operations"""

    def create_user(self, user_id, email):
        print(f"Creating user {user_id}")
        result = super().create_user(user_id, email)
        print(f"User {user_id} created successfully")
        return result

# ✅ Add validation layer
class ValidatedUser(User):
    """Additive: validates inputs"""

    def create_user(self, user_id, email):
        if not self._validate_email(email):
            raise ValueError("Invalid email")
        return super().create_user(user_id, email)

# ✅ Combine layers
class ProductionUser(LoggedUser, ValidatedUser, User):
    """Additive: combines all enhancements"""
    pass
```

### 5. Checkpointing

**Enable safe experimentation through version control.**

```bash
# Before making changes
git add .
git commit -m "Checkpoint: Working state before adding feature X"

# Experiment with additive approach
# Add new functions, classes, modules

# If it works
git add .
git commit -m "Added feature X additively"

# If it doesn't work
git reset --hard HEAD  # Rewind to checkpoint
# Try different additive approach
```

## Working with Concepts

### Adding State to Concepts

```python
# Original concept
class TodoItem:
    def __init__(self):
        self._todos = {}  # Original state

# ❌ Bad: Modify internal structure
class TodoItem:
    def __init__(self):
        self._todos = {}
        self._priorities = {}  # Modified!

# ✅ Good: Add parallel structure
class TodoItem:
    def __init__(self):
        self._todos = {}  # Unchanged

    def _get_extended_state(self):
        """Additive: extension point for additional state"""
        if not hasattr(self, '_extended'):
            self._extended = {}
        return self._extended

    def set_priority(self, todo_id, priority):
        """Additive: new action uses extended state"""
        extended = self._get_extended_state()
        if 'priorities' not in extended:
            extended['priorities'] = {}
        extended['priorities'][todo_id] = priority
```

### Adding Actions to Concepts

```python
# Original actions (stable)
class TodoItem:
    def create_todo(self, todo_id, text):
        """Original action"""
        self._todos[todo_id] = {'text': text, 'completed': False}

    def complete_todo(self, todo_id):
        """Original action"""
        self._todos[todo_id]['completed'] = True

    # ✅ Add new actions without modifying existing
    def archive_completed_todos(self):
        """Additive: new action, doesn't modify existing ones"""
        if not hasattr(self, '_archived'):
            self._archived = {}

        for tid, todo in list(self._todos.items()):
            if todo['completed']:
                self._archived[tid] = todo
                del self._todos[tid]

    def restore_todo(self, todo_id):
        """Additive: works with new archive feature"""
        if todo_id in self._archived:
            self._todos[todo_id] = self._archived[tid]
            del self._archived[todo_id]
```

### Adding Synchronizations

```python
# Original synchronization
def setup_user_todo_sync(user, todo):
    """When user deleted, delete their todos"""
    user.on_delete(
        lambda event: todo.delete_all_by_owner(event['user_id'])
    )

# ✅ Add new synchronization without modifying existing
def setup_user_todo_archive_sync(user, todo):
    """Additive: When user deleted, archive their todos first"""

    def on_user_delete(event):
        user_id = event['user_id']
        # Archive before deletion
        todos = todo.list_by_owner(user_id)
        for t in todos:
            todo.archive_todo(t['id'])
        # Then delete (original behavior preserved)
        todo.delete_all_by_owner(user_id)

    user.on_delete(on_user_delete)
```

## Patterns for AI-Assisted Development

### 1. Prompt for Addition

```markdown
✅ Good prompt:
"Add a new function calculate_price_with_discount that:
- Takes items and discount_rate parameters
- Calls existing calculate_price function
- Applies discount to the result
- Don't modify calculate_price"

❌ Bad prompt:
"Update calculate_price to support discounts"
```

### 2. Specify Reuse

```markdown
✅ Good prompt:
"Create a new TodoItemWithReminders class that:
- Extends TodoItem
- Reuses all existing actions
- Adds set_reminder() action
- Adds get_due_reminders() action"

❌ Bad prompt:
"Add reminder functionality to TodoItem"
```

### 3. Test Additions Independently

```python
# ✅ Test new code without affecting existing tests
class TestTodoItemPriority:
    """Test new priority features"""

    def test_set_priority(self):
        todo = TodoItem()
        todo.create_todo('1', 'Test')
        todo.set_priority('1', 'high')  # New feature

    def test_get_high_priority(self):
        todo = TodoItem()
        # Uses existing create_todo
        todo.create_todo('1', 'Test')
        # Tests new feature
        todo.set_priority('1', 'high')
        high = todo.get_high_priority_todos()
        assert len(high) == 1

# Original tests remain unchanged and still pass
class TestTodoItem:
    """Original tests (untouched)"""
    def test_create_todo(self):
        # Still works exactly as before
        pass
```

## When Modification is Necessary

Sometimes you must modify existing code:

### Acceptable Modifications

1. **Bug fixes** - Fixing incorrect behavior
2. **Security patches** - Closing vulnerabilities
3. **Performance optimization** - IF tests still pass
4. **Refactoring** - Extracting concepts from overloaded code

### Safe Modification Process

```bash
# 1. Create checkpoint
git commit -m "Checkpoint before fixing bug in calculate_price"

# 2. Add comprehensive tests FIRST
def test_bug_reproduction():
    """This test reproduces the bug"""
    result = calculate_price([])
    assert result == 0  # Currently fails!

# 3. Make minimal change to fix
def calculate_price(items):
    if not items:  # Added check
        return 0
    return sum(item.price for item in items)

# 4. Verify tests pass
pytest

# 5. Commit
git commit -m "Fix: calculate_price handles empty list"
```

## Benefits for Concept Garden

### 1. Concept Stability

```python
# Concepts stay stable over time
class User:
    # These core actions NEVER change
    def register(self, email, password): pass
    def login(self, email, password): pass
    def delete_user(self, user_id): pass

    # New features are added, not modified
    def enable_two_factor(self, user_id): pass  # Added later
    def set_avatar(self, user_id, image): pass  # Added later
```

### 2. Parallel Development

```python
# Developer A adds feature 1
def calculate_price_with_tax(items, tax_rate):
    return calculate_price(items) * (1 + tax_rate)

# Developer B adds feature 2 (parallel, no conflict!)
def calculate_price_with_shipping(items, shipping_cost):
    return calculate_price(items) + shipping_cost

# Both merge cleanly because nothing was modified
```

### 3. Easy Testing

```python
# Old tests never break
class TestOriginalFeatures:
    """These tests never need updating"""
    pass

# New tests for new features
class TestTaxCalculation:
    """Tests only new code"""
    pass

class TestShippingCalculation:
    """Tests only new code"""
    pass
```

### 4. Clear Evolution

```bash
git log --oneline
abc123 Add: Shipping cost calculation
def456 Add: Tax calculation
ghi789 Add: Discount calculation
jkl012 Initial: Basic price calculation
```

Every commit adds something new. No "Fix: broke price calculation" commits.

## Anti-Patterns

### ❌ Feature Flags in Core Logic

```python
# Bad: Modifies existing behavior
def calculate_price(items, use_new_algorithm=False):
    if use_new_algorithm:
        return new_calculation(items)
    else:
        return sum(item.price for item in items)
```

**Better**: Create new function
```python
def calculate_price(items):
    """Original - unchanged"""
    return sum(item.price for item in items)

def calculate_price_v2(items):
    """New algorithm - additive"""
    return new_calculation(items)
```

### ❌ "Utility" Functions That Keep Growing

```python
# Bad: One function doing everything
def process_user_data(user, mode='basic'):
    if mode == 'basic':
        # ...
    elif mode == 'advanced':
        # ...
    elif mode == 'premium':
        # ...
    elif mode == 'enterprise':  # Keep adding modes
        # ...
```

**Better**: Separate functions
```python
def process_user_basic(user): pass
def process_user_advanced(user): pass
def process_user_premium(user): pass
def process_user_enterprise(user): pass  # Added, not modified
```

### ❌ Optional Parameters That Change Behavior

```python
# Bad: Optional params change semantics
def save_user(user, encrypt=False, validate=False, notify=False):
    # Different behavior based on flags
```

**Better**: Explicit functions
```python
def save_user(user): pass
def save_user_encrypted(user): pass
def save_user_validated(user): pass
def save_user_with_notification(user): pass
```

## Practical Checklist

Before making a change, ask:

- [ ] Can I add a new function instead of modifying existing?
- [ ] Can I extend a class instead of changing it?
- [ ] Can I create a wrapper/decorator instead of editing?
- [ ] Will existing tests still pass without modification?
- [ ] Am I fixing a bug or adding a feature? (Different rules)
- [ ] Have I created a checkpoint?
- [ ] Does the new code reuse existing code?

## Next Steps

1. **Practice**: Take existing code and practice adding features without modification
2. **Read**: [04-Synchronization-Layer.md](04-Synchronization-Layer.md) to see how concepts interact additively
3. **Apply**: Use additive programming in your next feature

---

**Key Takeaway**: Additive Programming isn't about never changing code—it's about **preferring addition over modification**. When you must modify, do it with checkpoints and comprehensive tests. The result is more stable, maintainable software that AI can help you grow systematically.
