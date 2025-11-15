---
name: ConceptGarden
version: 2.0.0
description: Official ConceptGarden methodology for AI-assisted software development - independent concepts, additive programming, explicit synchronization
author: nbright (based on Daniel Jackson & Gerald Jay Sussman)
tags: [methodology, concept-design, additive-programming, synchronization, ai-development]
---

# ConceptGarden Skill

**Growing software like a garden through independent concepts and additive evolution**

## When to Use This Skill

Use ConceptGarden when:
- Starting a new software project with AI assistance
- Building systems with 5+ distinct features/concepts
- Working on long-term projects (>6 months lifetime)
- Need maintainable architecture that evolves over years
- Using AI coding assistants (Claude Code, Cursor, Copilot)
- Want to eliminate integration defects and merge conflicts

## Core Philosophy

> **"Software grows, it doesn't get built."**

ConceptGarden combines three powerful principles:
1. **Concept Design** - Independent units with single purpose
2. **Additive Programming** - Grow by adding, never modifying
3. **Synchronization Layer** - Explicit, visible interactions

## 🚫 ABSOLUTE RULES (NEVER BREAK THESE)

### Rule #1: Concepts NEVER Import Other Concepts
```python
# ❌ FORBIDDEN - This breaks concept independence
from concepts.user import User
from concepts.post import Post

class Comment:
    def create(self):
        user = User().get_user()  # DON'T DO THIS!
```

```python
# ✅ CORRECT - Store only IDs, no imports
class Comment:
    def create(self, comment_id, author_id, post_id):
        self._comments[comment_id] = {
            'author_id': author_id,  # Just store ID
            'post_id': post_id       # Just store ID
        }
```

### Rule #2: State is ALWAYS Private
```python
# ❌ WRONG
class TodoItem:
    def __init__(self):
        self.todos = {}  # Public - anyone can modify!

# ✅ CORRECT
class TodoItem:
    def __init__(self):
        self._todos = {}  # Private with _prefix
```

### Rule #3: ALWAYS Return Deep Copies
```python
import copy

# ❌ WRONG - Returns internal reference
def get_todo(self, todo_id):
    return self._todos[todo_id]  # Caller can modify internal state!

# ✅ CORRECT - Returns deep copy
def get_todo(self, todo_id):
    return copy.deepcopy(self._todos[todo_id])
```

### Rule #4: Add, Don't Modify
```python
# ❌ WRONG - Modifying existing function
def calculate_price(items, with_tax=False):
    # Changed signature - breaks existing code!

# ✅ CORRECT - Add new function
def calculate_price(items):
    return sum(i.price for i in items)

def calculate_price_with_tax(items, tax_rate):
    return calculate_price(items) * (1 + tax_rate)
```

### Rule #5: Single Purpose per Concept
```python
# ❌ WRONG - Multiple purposes
PURPOSE: Manage users and posts and comments and notifications

# ✅ CORRECT - One purpose each
User: Manage user accounts
Post: Represent blog posts
Comment: Enable discussion
Notification: Alert users of events
```

## Development Workflow

When working on a ConceptGarden project, follow this workflow:

### Phase 1: Identify Concepts (Human-Led)
```
Ask yourself:
1. What are the core entities/features in this domain?
2. What is each one's single purpose?
3. Can each work independently?
4. Are the names nouns (not verbs or processes)?

Example (Blog):
- User (manage accounts)
- Post (represent content)
- Comment (enable discussion)
- Tag (organize posts)
- Like (track appreciation)
```

### Phase 2: Design Each Concept (Use SPEC.md Template)

For EVERY concept, create a `SPEC.md` file with:

1. **PURPOSE** - One sentence explaining why it exists
2. **OPERATIONAL PRINCIPLE** - Concrete usage story
3. **STATE** - Private data it maintains
4. **ACTIONS** - Operations with pre/post-conditions
5. **SYNCHRONIZATIONS** - Events it emits/listens to

**See**: `resources/SPEC_TEMPLATE.md` for full template

### Phase 3: Implement Independently (AI-Assisted)

Each concept is implemented in isolation:
```
concepts/
├── User/
│   ├── SPEC.md          # Design document
│   ├── user.py          # Implementation
│   └── test_user.py     # Tests (>90% coverage)
├── Post/
│   ├── SPEC.md
│   ├── post.py
│   └── test_post.py
└── Comment/
    ├── SPEC.md
    ├── comment.py
    └── test_comment.py
```

### Phase 4: Define Synchronizations (Explicit Layer)

Interactions between concepts happen through synchronizations:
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

Tests follow the **Operational Principle**:
```python
def test_operational_principle():
    """Test the archetypal usage scenario"""
    # This test NEVER changes - it defines the concept
    todo = TodoItem()
    
    # User creates todo
    result = todo.create_todo("Buy milk")
    assert result['completed'] == False
    
    # User completes it
    result = todo.complete_todo(result['id'])
    assert result['completed'] == True
```

## Progressive Disclosure

This skill uses layered information loading:

### Level 1 (Always Loaded)
- Core rules and workflow
- Common patterns
- Quick reference

### Level 2 (On Request)
Ask Claude to read these resources when needed:
- `resources/01-Methodology-Overview.md` - Full philosophy
- `resources/02-Concept-Design-Guide.md` - Detailed design patterns
- `resources/03-Additive-Programming.md` - Growth techniques
- `resources/QUICKSTART.md` - Step-by-step tutorial

### Level 3 (On Demand)
- `resources/04-Synchronization-Layer.md` - Advanced interactions
- `resources/00-START-HERE.md` - Learning paths

## Common Prompts for AI Assistant

### Starting a New Project
```
"I'm building a [domain] application using ConceptGarden methodology.
Help me identify 5-8 core concepts for this domain."
```

### Designing a Concept
```
"Create a SPEC.md for the [ConceptName] concept.
Purpose: [one sentence]
Use the template from resources/SPEC_TEMPLATE.md"
```

### Implementing a Concept
```
"Implement the [ConceptName] concept based on its SPEC.md.
Remember:
- No imports of other concepts
- Private state with _ prefix
- Return deep copies
- Pre/post-conditions on all actions"
```

### Adding a Feature
```
"Add [feature] to [ConceptName] using additive programming.
Don't modify existing functions - add new ones that extend them."
```

### Creating Synchronization
```
"Create synchronization between [Concept1] and [Concept2].
Pattern: [cascade/cleanup/counter/notification]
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
ACTIONS: create_category(), add_to_category(), remove_from_category()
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
ACTIONS: make_reservation(), cancel_reservation(), check_availability()
```

## Synchronization Patterns

### Cascade Delete
```python
# When parent deleted, delete children
user.on_delete(
    lambda e: post.delete_by_author(e['user_id'])
)
```

### Cleanup
```python
# When item deleted, remove relationships
post.on_delete(
    lambda e: tag.remove_from_post(e['post_id'])
)
```

### Counter Update
```python
# When like added, update count
like.on_create(
    lambda e: post.increment_like_count(e['post_id'])
)
```

### Notification
```python
# When comment added, notify post author
comment.on_create(
    lambda e: notification.notify_user(e['post_author_id'])
)
```

## Quality Checklist

Before marking a concept complete, verify:

- [ ] **Purpose** stated in single sentence (no "and")
- [ ] **Operational Principle** tells concrete story
- [ ] **All state** is private (starts with `_`)
- [ ] **No imports** of other concepts
- [ ] **All actions** have pre/post-conditions
- [ ] **Returns** deep copies (using `copy.deepcopy()`)
- [ ] **Test coverage** >90%
- [ ] **Synchronizations** documented in SPEC.md
- [ ] **Name is a noun** (not verb or process)

## Project Structure

```
my-project/
├── ARCHITECTURE.md           # Concept catalog and dependencies
├── concepts/
│   ├── User/
│   │   ├── SPEC.md
│   │   ├── user.py
│   │   └── test_user.py
│   ├── Post/
│   │   ├── SPEC.md
│   │   ├── post.py
│   │   └── test_post.py
│   └── Comment/
│       ├── SPEC.md
│       ├── comment.py
│       └── test_comment.py
├── synchronizations/
│   ├── user_post_sync.py
│   ├── post_comment_sync.py
│   └── setup.py
└── tests/
    └── test_integration.py
```

## Success Metrics

Track these to ensure methodology effectiveness:

- **Concept Purity**: >95% have single clear purpose ✓
- **Independence**: 100% have no cross-imports ✓
- **Test Coverage**: >90% per concept ✓
- **Sync Complexity**: <5 average per concept ✓
- **Integration Defects**: Declining trend ✓

## Common Mistakes to Avoid

### ❌ Importing One Concept from Another
```python
from concepts.user import User  # NEVER DO THIS
```

### ❌ Modifying Existing Working Code
```python
def existing_function():
    # Changing this code  # DON'T DO THIS
```

### ❌ Multiple Purposes
```python
PURPOSE: Manage users and posts and comments  # SPLIT IT!
```

### ❌ Public State
```python
self.data = {}  # Use self._data = {}
```

### ❌ Hidden Dependencies
```python
# Concepts calling each other without synchronization
```

## When NOT to Use ConceptGarden

- Simple scripts or utilities (<100 lines)
- Throwaway prototypes
- Systems with <5 distinct features
- Algorithm-focused code (compilers, scientific computing)
- Fixed, unchanging requirements

## Benefits

### For AI-Assisted Development
- **Perfect context size** - Concepts fit in AI context windows
- **Reduced hallucination** - Clear boundaries prevent AI confusion
- **Parallel development** - AI can work on concepts independently
- **Better code quality** - Explicit structure guides AI

### Measured Improvements
- **26-40% faster feature delivery**
- **50-70% reduction in integration defects**
- **3-5× improvement in code reuse**
- **Maintained or improved quality** despite faster delivery

## Project Type Patterns

Different types of projects need different concept decomposition strategies.

### Quick Reference by Project Type

**CRUD + Business Logic** (Todo apps, Blogs)
- Read: `resources/Project-Type-Patterns.md#Pattern-1`
- Concepts: 4-8, Focus on data models
- Best for: Python CLI, TypeScript Web

**API Aggregation** (Dashboards, Multi-API services)
- Read: `resources/Project-Type-Patterns.md#Pattern-2`
- Concepts: 5-10, Use Provider pattern
- Best for: Python FastAPI, Node.js

**Algorithm-Centric** (Search engines, Processors)
- Read: `resources/Project-Type-Patterns.md#Pattern-3`
- Concepts: 6-12, Pipeline architecture
- Best for: Python, Rust

### AI Performance by Project Type

| Type | AI Difficulty | Best Language | ConceptGarden Benefit |
|------|---------------|---------------|----------------------|
| CLI CRUD | ⭐ Easy | Python | Medium |
| Web CRUD | ⭐⭐ Medium | TypeScript | High |
| API Aggregator | ⭐⭐⭐ Medium | Python | High |
| Search Engine | ⭐⭐⭐⭐ Hard | Python/Rust | Very High |
| Desktop App | ⭐⭐⭐⭐⭐ Very Hard | C++/Rust | Critical |

**Key Insight**: ConceptGarden의 가치는 프로젝트가 복잡할수록 높아짐!

## Resources

All ConceptGarden documentation is available in `resources/`:

- **00-START-HERE.md** - Learning paths and navigation
- **01-Methodology-Overview.md** - Philosophy and principles
- **02-Concept-Design-Guide.md** - How to design concepts
- **03-Additive-Programming.md** - How to grow code
- **04-Synchronization-Layer.md** - How concepts interact
- **Project-Type-Patterns.md** - Real-world project decomposition strategies ⭐ NEW
- **QUICKSTART.md** - Build TodoList in 30 minutes
- **README.md** - Overview and benefits
- **SPEC_TEMPLATE.md** - Template for concept specs

## Quick Reference Card

```
CONCEPT = PURPOSE + OP + STATE + ACTIONS

PURPOSE:        One sentence, no "and"
OP:             Concrete usage story
STATE:          Private (_prefix), minimal
ACTIONS:        Pre/post-conditions, deep copies

NEVER:          Cross-concept imports
ALWAYS:         Private state, deep copies
ADD:            Don't modify
SYNC:           Explicit interactions
TEST:           >90% coverage, OP-based
```

## Version History

- **2.0.0** - Based on official ConceptGarden documentation (nbright's actual methodology)
- **1.0.0** - Initial draft (discarded)

---

**Remember**: Concepts are independent atoms. Synchronizations are visible bonds. Growth is additive. Architecture is explicit. This is software gardening. 🌱
