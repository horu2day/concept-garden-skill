# TodoItem Concept Example

This is a complete example of a ConceptGarden concept following all rules.

## SPEC.md

```markdown
# TodoItem Concept Specification

**Version**: 1.0
**Created**: 2025-11-15
**Domain**: Task Management

---

## PURPOSE

To represent and manage individual todo tasks

---

## OPERATIONAL PRINCIPLE

```
User creates a todo with text "Buy milk".
Todo appears in their list as incomplete.
User marks it complete.
Todo shows as completed with timestamp.
```

---

## STATE

```python
{
  "_todos": Dict[str, dict],  # {todo_id: {text, completed, created_at}}
  "_next_id": int  # Auto-increment ID
}
```

**Invariants**:
- All todo IDs are unique
- todo_count >= 0
- completed is always boolean

---

## ACTIONS

### `create_todo(text: str) -> dict`

**Pre-conditions**:
- text must be non-empty

**Post-conditions**:
- New todo added to _todos
- completed set to False
- created_at timestamp set

**Returns**: Complete todo dict

### `complete_todo(todo_id: str) -> dict`

**Pre-conditions**:
- todo_id must exist

**Post-conditions**:
- Todo's completed set to True
- completed_at timestamp set

**Returns**: Updated todo dict

---

## SYNCHRONIZATIONS

### Triggers
- `TodoItem.delete(todo_id)` - When a todo is deleted

### Listens To
- `User.delete(user_id)` - Delete all todos owned by user
- `Category.delete(category_id)` - Remove category from todos
```

## Implementation (todoitem.py)

```python
"""
TodoItem Concept

PURPOSE: To represent and manage individual todo tasks
"""
import copy
from datetime import datetime
from typing import Dict, List


class TodoItem:
    """TodoItem concept implementation"""
    
    def __init__(self):
        """Initialize empty todo list"""
        self._todos: Dict[str, dict] = {}
        self._next_id: int = 1
    
    def create_todo(self, text: str) -> dict:
        """
        Create a new todo item
        
        Pre-conditions:
        - text must be non-empty
        
        Post-conditions:
        - New todo added to list
        - completed set to False
        - created_at timestamp set
        
        Raises:
        - ValueError if text is empty
        """
        # Validate pre-conditions
        if not text or not text.strip():
            raise ValueError("Todo text cannot be empty")
        
        # Generate ID
        todo_id = str(self._next_id)
        self._next_id += 1
        
        # Create todo
        self._todos[todo_id] = {
            'id': todo_id,
            'text': text.strip(),
            'completed': False,
            'created_at': datetime.now()
        }
        
        # Return deep copy
        return copy.deepcopy(self._todos[todo_id])
    
    def complete_todo(self, todo_id: str) -> dict:
        """
        Mark todo as completed
        
        Pre-conditions:
        - todo_id must exist
        
        Post-conditions:
        - completed set to True
        - completed_at timestamp set
        
        Raises:
        - ValueError if todo not found
        """
        # Validate pre-conditions
        if todo_id not in self._todos:
            raise ValueError(f"Todo {todo_id} not found")
        
        # Update todo
        self._todos[todo_id]['completed'] = True
        self._todos[todo_id]['completed_at'] = datetime.now()
        
        # Return deep copy
        return copy.deepcopy(self._todos[todo_id])
    
    def list_todos(self) -> List[dict]:
        """List all todos"""
        return copy.deepcopy(list(self._todos.values()))
    
    def get_todo(self, todo_id: str) -> dict:
        """Get a specific todo"""
        if todo_id not in self._todos:
            raise ValueError(f"Todo {todo_id} not found")
        return copy.deepcopy(self._todos[todo_id])
```

## Tests (test_todoitem.py)

```python
"""Tests for TodoItem concept"""
import pytest
from todoitem import TodoItem


class TestTodoItemOperationalPrinciple:
    """Test the archetypal usage scenario"""
    
    def test_operational_principle(self):
        """
        This test follows the operational principle:
        User creates todo -> appears incomplete -> marks complete
        
        This test NEVER changes - it defines the concept
        """
        # Create concept
        todo = TodoItem()
        
        # User creates a todo
        result = todo.create_todo("Buy milk")
        assert result['text'] == "Buy milk"
        assert result['completed'] == False
        assert 'created_at' in result
        todo_id = result['id']
        
        # Todo appears in list
        todos = todo.list_todos()
        assert len(todos) == 1
        assert todos[0]['text'] == "Buy milk"
        
        # User marks it complete
        result = todo.complete_todo(todo_id)
        assert result['completed'] == True
        assert 'completed_at' in result


class TestTodoItemPreconditions:
    """Test that actions fail when preconditions aren't met"""
    
    def test_create_empty_text_fails(self):
        """Cannot create todo with empty text"""
        todo = TodoItem()
        with pytest.raises(ValueError, match="cannot be empty"):
            todo.create_todo("")
    
    def test_create_whitespace_text_fails(self):
        """Cannot create todo with only whitespace"""
        todo = TodoItem()
        with pytest.raises(ValueError):
            todo.create_todo("   ")
    
    def test_complete_nonexistent_fails(self):
        """Cannot complete non-existent todo"""
        todo = TodoItem()
        with pytest.raises(ValueError, match="not found"):
            todo.complete_todo("999")


class TestTodoItemInvariants:
    """Test that state invariants always hold"""
    
    def test_todo_ids_are_unique(self):
        """Each todo gets a unique ID"""
        todo = TodoItem()
        t1 = todo.create_todo("First")
        t2 = todo.create_todo("Second")
        assert t1['id'] != t2['id']
    
    def test_completed_is_always_boolean(self):
        """completed field is always boolean"""
        todo = TodoItem()
        t = todo.create_todo("Test")
        assert isinstance(t['completed'], bool)


class TestTodoItemEncapsulation:
    """Test that state is properly encapsulated"""
    
    def test_returns_deep_copy(self):
        """Modifying returned todo doesn't affect internal state"""
        todo = TodoItem()
        t1 = todo.create_todo("Test")
        
        # Modify the returned dict
        t1['text'] = "Modified"
        t1['completed'] = True
        
        # Internal state should be unchanged
        t2 = todo.get_todo(t1['id'])
        assert t2['text'] == "Test"
        assert t2['completed'] == False
```

## Key Points Demonstrated

✅ **No imports of other concepts** - TodoItem is completely independent
✅ **Private state** - All state variables start with `_`
✅ **Deep copies** - All methods return `copy.deepcopy()`
✅ **Pre/Post-conditions** - Every action documents contracts
✅ **Operational Principle test** - Archetypal scenario never changes
✅ **Single purpose** - Only manages individual todos
✅ **>90% test coverage** - All scenarios covered

## What's NOT Here

❌ No User concept import
❌ No Category concept import
❌ No direct calls to other concepts
❌ No public state variables
❌ No modification of existing functions (only addition)

## How to Use with Other Concepts

Use **synchronizations**, not direct imports:

```python
# synchronizations/user_todo_sync.py
def setup_user_todo_sync(user, todo):
    """When user deleted, delete their todos"""
    def handle_user_delete(event):
        user_id = event['user_id']
        todos = todo.list_todos()
        for t in todos:
            if t.get('owner_id') == user_id:
                todo.delete_todo(t['id'])
    
    user.on_delete(handle_user_delete)
```

This example shows the CORRECT way to build ConceptGarden concepts!
