# Concept Garden Quick Start

Get started with Concept Garden methodology in 30 minutes.

## What You'll Build

A simple **TodoList application** with 3 concepts:
- **User** - Manages user accounts
- **TodoItem** - Represents tasks
- **Category** - Organizes todos

## Prerequisites

- Basic programming knowledge (Python, JavaScript, or similar)
- Understanding of functions and classes
- Optional: AI assistant (Claude, Cursor, GitHub Copilot)

## Step 1: Project Structure (5 min)

Create this directory structure:

```
my-todo-app/
├── concepts/
│   ├── User/
│   ├── TodoItem/
│   └── Category/
├── synchronizations/
├── tests/
└── ARCHITECTURE.md
```

```bash
mkdir -p my-todo-app/{concepts/{User,TodoItem,Category},synchronizations,tests}
cd my-todo-app
```

## Step 2: Design Your First Concept (10 min)

Create `concepts/TodoItem/SPEC.md`:

```markdown
# TodoItem Concept Specification

## PURPOSE
To represent and manage individual todo tasks

## OPERATIONAL PRINCIPLE
```
User creates a todo with text "Buy milk".
Todo appears in their list as incomplete.
User marks it complete.
Todo shows as completed with timestamp.
```

## STATE
```python
{
  "_todos": Dict[str, dict],  # {todo_id: {text, completed, created_at}}
  "_next_id": int  # Auto-increment ID
}
```

## ACTIONS

### create_todo(text: str) -> dict
Creates a new todo item

**Pre-conditions**: text must be non-empty
**Post-conditions**: Todo added to list with completed=False
**Returns**: {'todo_id': str, 'text': str, 'completed': bool}

### complete_todo(todo_id: str) -> dict
Marks a todo as completed

**Pre-conditions**: todo_id must exist
**Post-conditions**: Todo completed=True, completed_at timestamp set
**Returns**: Updated todo dict
```

## Step 3: Implement the Concept (10 min)

Create `concepts/TodoItem/todoitem.py`:

```python
"""
TodoItem Concept

PURPOSE: To represent and manage individual todo tasks
"""
import copy
from datetime import datetime

class TodoItem:
    def __init__(self):
        self._todos = {}
        self._next_id = 1

    def create_todo(self, text: str) -> dict:
        """Create a new todo item"""
        if not text or not text.strip():
            raise ValueError("Todo text cannot be empty")

        todo_id = str(self._next_id)
        self._next_id += 1

        self._todos[todo_id] = {
            'id': todo_id,
            'text': text,
            'completed': False,
            'created_at': datetime.now()
        }

        return copy.deepcopy(self._todos[todo_id])

    def complete_todo(self, todo_id: str) -> dict:
        """Mark todo as completed"""
        if todo_id not in self._todos:
            raise ValueError(f"Todo {todo_id} not found")

        self._todos[todo_id]['completed'] = True
        self._todos[todo_id]['completed_at'] = datetime.now()

        return copy.deepcopy(self._todos[todo_id])

    def list_todos(self) -> list:
        """List all todos"""
        return copy.deepcopy(list(self._todos.values()))
```

## Step 4: Test the Concept (5 min)

Create `concepts/TodoItem/test_todoitem.py`:

```python
"""Tests for TodoItem concept"""
import pytest
from .todoitem import TodoItem

class TestTodoItemOperationalPrinciple:
    """Test the main success scenario"""

    def test_operational_principle(self):
        """User creates todo, marks it complete"""
        # Create concept
        todo = TodoItem()

        # Create a todo
        result = todo.create_todo("Buy milk")
        assert result['text'] == "Buy milk"
        assert result['completed'] == False
        todo_id = result['id']

        # Mark complete
        result = todo.complete_todo(todo_id)
        assert result['completed'] == True
        assert 'completed_at' in result

class TestTodoItemPreconditions:
    """Test that actions fail when preconditions aren't met"""

    def test_create_empty_text_fails(self):
        todo = TodoItem()
        with pytest.raises(ValueError):
            todo.create_todo("")

    def test_complete_nonexistent_fails(self):
        todo = TodoItem()
        with pytest.raises(ValueError):
            todo.complete_todo("999")
```

Run tests:
```bash
pytest concepts/TodoItem/test_todoitem.py -v
```

## Step 5: Add a Synchronization (Optional)

If you have multiple concepts, connect them via synchronizations.

Example: `synchronizations/user_todo_sync.py`:

```python
"""User-TodoItem Synchronization"""

def setup_user_todo_sync(user, todo):
    """When user deleted, delete their todos"""

    def handle_user_delete(event):
        user_id = event['user_id']
        # Delete all todos owned by user
        todos = todo.list_todos()
        for t in todos:
            if t.get('owner_id') == user_id:
                todo.delete_todo(t['id'])

    user.on_delete(handle_user_delete)

    return {
        'trigger': 'User.delete_user',
        'listener': 'TodoItem.delete_todo',
        'pattern': 'cascade'
    }
```

## Step 6: Document Architecture

Create `ARCHITECTURE.md`:

```markdown
# My Todo App Architecture

## Concepts

| Concept | Purpose | Status |
|---------|---------|--------|
| TodoItem | Represent and manage todo tasks | ✅ Implemented |
| User | Manage user accounts | 🔄 Planned |
| Category | Organize todos by category | 🔄 Planned |

## Synchronizations

| Sync | Pattern | Description |
|------|---------|-------------|
| user_todo_sync | Cascade | User deletion deletes todos |

## Dependency Graph

```
User (foundational)
  ↓
TodoItem (depends on User via sync)
  ↓
Category (depends on TodoItem via sync)
```
```

## Common Commands

### Using with AI Assistant

Add to `CLAUDE.md` or similar:

```markdown
# Project: My Todo App

## Architecture
We use Concept Garden methodology:
- Concepts are independent (no cross-imports)
- Interactions through /synchronizations layer
- Every concept has SPEC.md and >90% test coverage

## Current Concepts
- TodoItem: Represents todo tasks
- [Others as you add them]

## Development Rules
1. NEVER import one concept from another
2. Add features additively (don't modify existing functions)
3. Write tests following operational principle
4. Document all synchronizations
```

### Testing

```bash
# Test one concept
pytest concepts/TodoItem/ -v

# Test all concepts
pytest concepts/ -v

# Test with coverage
pytest concepts/ --cov=concepts --cov-report=term-missing

# Test synchronizations
pytest synchronizations/ -v
```

### Adding a New Concept

```bash
# 1. Create directory and SPEC
mkdir -p concepts/Category
# Fill out concepts/Category/SPEC.md using template

# 2. Implement
# Create concepts/Category/category.py

# 3. Test
# Create concepts/Category/test_category.py

# 4. Add to ARCHITECTURE.md
```

## What You Learned

✅ **Concepts** - Independent units with single purpose
✅ **SPEC.md** - Documents purpose, operational principle, state, actions
✅ **Implementation** - Private state, pre/post conditions, deep copies
✅ **Tests** - Operational principle, preconditions, edge cases
✅ **Synchronizations** - Explicit interactions between concepts
✅ **Architecture** - Document concepts and their relationships

## Next Steps

### Expand Your App

Add more concepts:
- **User** - User accounts and authentication
- **Category** - Organize todos into categories
- **Tag** - Multi-tag support
- **Priority** - Priority levels for todos
- **Reminder** - Time-based reminders

### Learn More

- Read [01-Methodology-Overview.md](01-Methodology-Overview.md) for full methodology
- Study [02-Concept-Design-Guide.md](02-Concept-Design-Guide.md) for design patterns
- Review [03-Additive-Programming.md](03-Additive-Programming.md) for growth techniques
- Understand [04-Synchronization-Layer.md](04-Synchronization-Layer.md) for interactions

### Apply to Real Projects

1. Identify 5-10 concepts in your domain
2. Design their purposes and operational principles
3. Implement concepts independently
4. Connect through explicit synchronizations
5. Track metrics: concept purity, test coverage, integration defects

## Troubleshooting

### "My concept needs data from another concept"

❌ **Don't**: Import and call the other concept
✅ **Do**: Store just the ID, use synchronization to maintain consistency

### "I need to modify existing code"

❌ **Don't**: Change working functions
✅ **Do**: Add new functions that extend existing ones

### "Tests are failing after adding features"

✅ **Good sign**: Original tests still pass, only new tests fail
❌ **Bad sign**: Original tests now fail (you modified too much)

### "Concept is doing too many things"

✅ **Solution**: Split into multiple concepts, each with single purpose

## Success Checklist

After completing this quickstart, you should be able to:

- [ ] Identify concepts in a domain
- [ ] Write a SPEC.md for a concept
- [ ] Implement a concept with proper encapsulation
- [ ] Write tests following operational principle
- [ ] Create synchronization between concepts
- [ ] Document architecture decisions
- [ ] Use additive programming techniques

## Resources

- **Templates**: [templates/](templates/) directory
- **Examples**: [examples/](examples/) directory
- **Full Guides**: Other markdown files in this directory

---

**Congratulations!** You've built your first Concept Garden application. The patterns you learned scale from small projects to large systems. Keep concepts independent, interactions explicit, and evolution additive.
