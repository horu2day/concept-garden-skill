---
name: ConceptGarden
version: 2.1.0
description: AI-assisted software development methodology based on independent concepts, additive programming, and explicit synchronization. Use when starting new projects, designing system architecture, implementing features with AI coding assistants, or need maintainable modular code structure.
author: nbright (based on Daniel Jackson & Gerald Jay Sussman)
tags: [methodology, concept-design, additive-programming, synchronization, ai-development]
---

# ConceptGarden Skill

**Growing software like a garden through independent concepts and additive evolution**

## When to Use

Use ConceptGarden when:
- Starting a new software project with AI assistance
- Building systems with 5+ distinct features/concepts
- Working on long-term projects (>6 months lifetime)
- Using AI coding assistants (Claude, Cursor, Copilot)
- Need to eliminate integration defects and merge conflicts

**Don't use** for: Simple scripts (<100 lines), throwaway prototypes, algorithm-focused code

## Core Philosophy

> **"Software grows, it doesn't get built."**

Three powerful principles:
1. **Concept Design** - Independent units with single purpose
2. **Additive Programming** - Grow by adding, never modifying
3. **Synchronization Layer** - Explicit, visible interactions

## 🚫 ABSOLUTE RULES (NEVER BREAK)

### Rule #1: Concepts NEVER Import Other Concepts
```python
# ❌ FORBIDDEN
from concepts.user import User
class Comment:
    def create(self):
        user = User().get_user()  # BREAKS INDEPENDENCE!

# ✅ CORRECT
class Comment:
    def create(self, author_id):
        self._comments[id] = {'author_id': author_id}  # Store ID only
```

### Rule #2: State is ALWAYS Private
```python
# ❌ WRONG
self.todos = {}  # Public - anyone can modify!

# ✅ CORRECT
self._todos = {}  # Private with _ prefix
```

### Rule #3: ALWAYS Return Deep Copies
```python
import copy

# ❌ WRONG
def get_todo(self, todo_id):
    return self._todos[todo_id]  # Internal reference leak!

# ✅ CORRECT
def get_todo(self, todo_id):
    return copy.deepcopy(self._todos[todo_id])
```

### Rule #4: Add, Don't Modify
```python
# ❌ WRONG
def calculate_price(items, with_tax=False):  # Changed signature!

# ✅ CORRECT
def calculate_price(items):
    return sum(i.price for i in items)

def calculate_price_with_tax(items, tax_rate):  # New function
    return calculate_price(items) * (1 + tax_rate)
```

### Rule #5: Single Purpose per Concept
```python
# ❌ WRONG
PURPOSE: Manage users and posts and comments

# ✅ CORRECT
User: Manage user accounts
Post: Represent blog posts
Comment: Enable discussion
```

## Development Workflow

### Phase 1: Identify Concepts (Human-Led)

Ask yourself:
1. What are the core entities/features?
2. What is each one's single purpose?
3. Can each work independently?
4. Are the names nouns (not verbs)?

Example (Blog):
- User (manage accounts)
- Post (represent content)
- Comment (enable discussion)
- Tag (organize posts)
- Like (track appreciation)

### Phase 2: Design Each Concept

For EVERY concept, create `SPEC.md` with:
1. **PURPOSE** - One sentence
2. **OPERATIONAL PRINCIPLE** - Concrete usage story
3. **STATE** - Private data
4. **ACTIONS** - Operations with pre/post-conditions
5. **SYNCHRONIZATIONS** - Events emitted/listened

**Template**: See `assets/SPEC_TEMPLATE.md`

### Phase 3: Implement Independently

```
concepts/
├── User/
│   ├── SPEC.md
│   ├── user.py
│   └── test_user.py
├── Post/
│   ├── SPEC.md
│   ├── post.py
│   └── test_post.py
```

### Phase 4: Define Synchronizations

```python
# synchronizations/user_post_sync.py
def setup_user_post_sync(user, post):
    """When user deleted, cascade delete their posts"""
    def handle_user_delete(event):
        user_id = event['user_id']
        posts = post.list_posts()
        for p in posts:
            if p['author_id'] == user_id:
                post.delete_post(p['id'])
    
    user.on_delete(handle_user_delete)
```

### Phase 5: Test Everything

```python
def test_operational_principle():
    """Test archetypal scenario - this NEVER changes"""
    todo = TodoItem()
    
    result = todo.create_todo("Buy milk")
    assert result['completed'] == False
    
    result = todo.complete_todo(result['id'])
    assert result['completed'] == True
```

## Common AI Prompts

### Start New Project
```
"I'm building a [domain] application using ConceptGarden.
Help me identify 5-8 core concepts."
```

### Design Concept
```
"Create SPEC.md for [ConceptName] concept.
Purpose: [one sentence]
Use template from assets/SPEC_TEMPLATE.md"
```

### Implement Concept
```
"Implement [ConceptName] from its SPEC.md.
Rules:
- No imports of other concepts
- Private state (_prefix)
- Return deep copies
- Pre/post-conditions on all actions"
```

### Add Feature
```
"Add [feature] to [ConceptName] using additive programming.
Don't modify existing functions - add new ones."
```

### Create Synchronization
```
"Create sync between [Concept1] and [Concept2].
When [Concept1].[action], then [Concept2].[reaction]"
```

## Concept Patterns

### Identity Concept
```
PURPOSE: Manage user accounts
STATE: {_users: Dict, _next_id: int}
ACTIONS: create_user(), delete_user(), update_email()
```

### Collection Concept
```
PURPOSE: Organize items by category
STATE: {_categories: Dict, _items_by_category: Dict}
ACTIONS: create_category(), add_to_category()
```

### Action Concept
```
PURPOSE: Record user appreciation
STATE: {_likes: Dict, _user_likes: Dict}
ACTIONS: create_like(), remove_like(), get_like_count()
```

### Resource Concept
```
PURPOSE: Ensure table availability
STATE: {_reservations: Dict, _tables: Dict}
ACTIONS: make_reservation(), check_availability()
```

## Synchronization Patterns

### Cascade Delete
```python
user.on_delete(
    lambda e: post.delete_by_author(e['user_id'])
)
```

### Cleanup
```python
post.on_delete(
    lambda e: tag.remove_from_post(e['post_id'])
)
```

### Counter Update
```python
like.on_create(
    lambda e: post.increment_like_count(e['post_id'])
)
```

### Notification
```python
comment.on_create(
    lambda e: notification.notify_user(e['post_author_id'])
)
```

## Quality Checklist

Before marking concept complete:

- [ ] Purpose is single sentence (no "and")
- [ ] Operational Principle tells concrete story
- [ ] All state is private (starts with `_`)
- [ ] No imports of other concepts
- [ ] All actions have pre/post-conditions
- [ ] Returns deep copies (`copy.deepcopy()`)
- [ ] Test coverage >90%
- [ ] Synchronizations documented
- [ ] Name is a noun

## Project Structure

```
my-project/
├── ARCHITECTURE.md           # Concept catalog
├── concepts/
│   ├── User/
│   │   ├── SPEC.md
│   │   ├── user.py
│   │   └── test_user.py
│   ├── Post/
│   └── Comment/
├── synchronizations/
│   ├── user_post_sync.py
│   └── setup.py
└── tests/
    └── test_integration.py
```

## Success Metrics

- **Concept Purity**: >95% single purpose ✓
- **Independence**: 100% no cross-imports ✓
- **Test Coverage**: >90% per concept ✓
- **Sync Complexity**: <5 average per concept ✓
- **Integration Defects**: Declining trend ✓

## Common Mistakes

### ❌ Importing One Concept from Another
```python
from concepts.user import User  # NEVER!
```

### ❌ Modifying Existing Code
```python
def existing_function():
    # Changing this  # DON'T!
```

### ❌ Multiple Purposes
```python
PURPOSE: Manage users and posts  # SPLIT!
```

### ❌ Public State
```python
self.data = {}  # Use self._data
```

### ❌ Hidden Dependencies
```python
# Concepts calling each other directly
```

## Benefits

### For AI-Assisted Development
- **Perfect context size** - Fits in AI context windows
- **Reduced hallucination** - Clear boundaries
- **Parallel development** - Independent work
- **Better code quality** - Explicit structure

### Measured Improvements
- **26-40% faster** feature delivery
- **50-70% reduction** in integration defects
- **3-5× improvement** in code reuse
- **Maintained quality** despite faster delivery

## Progressive Disclosure

### Level 1 (Always Loaded)
This file - core rules and workflow

### Level 2 (Ask to Load)
- `references/01-Methodology-Overview.md` - Full philosophy
- `references/02-Concept-Design-Guide.md` - Design patterns
- `references/03-Additive-Programming.md` - Growth techniques
- `references/QUICKSTART.md` - Step-by-step tutorial
- `references/TodoItem-example.md` - Complete example

### Level 3 (On Demand)
- `references/04-Synchronization-Layer.md` - Advanced interactions
- `references/Project-Type-Patterns.md` - Real-world strategies
- `references/AI-Performance-Evaluation.md` - AI effectiveness data
- `references/00-START-HERE.md` - Learning paths

## Quick Reference Card

```
CONCEPT = PURPOSE + OP + STATE + ACTIONS

PURPOSE:    One sentence, no "and"
OP:         Concrete usage story
STATE:      Private (_prefix), minimal
ACTIONS:    Pre/post-conditions, deep copies

NEVER:      Cross-concept imports
ALWAYS:     Private state, deep copies
ADD:        Don't modify
SYNC:       Explicit interactions
TEST:       >90% coverage, OP-based
```

## Version History

- **2.1.0** - Optimized for OpenClaw skill format
- **2.0.0** - Based on official ConceptGarden documentation
- **1.0.0** - Initial draft (discarded)

---

**Remember**: Concepts are independent atoms. Synchronizations are visible bonds. Growth is additive. Architecture is explicit. This is software gardening. 🌱
