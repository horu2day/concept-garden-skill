# CLAUDE.md - ConceptGarden Skill Repository

**AI Assistant Context for ConceptGarden Methodology Skill**

## Repository Overview

This repository contains the **ConceptGarden Skill** for Claude Code - a comprehensive methodology for AI-assisted software development based on:
- **Concept Design** (Daniel Jackson) - Independent units with single purpose
- **Additive Programming** (Gerald Jay Sussman) - Grow by adding, never modifying
- **Context Engineering** - Optimized for AI collaboration

**Current Version**: 2.0.0
**Language**: Primarily Korean documentation with English structure
**License**: Free to use
**Platform**: Claude Code skill system

---

## Repository Structure

```
concept-garden-skill/
├── SKILL.md                          # Core skill definition for Claude Code
├── README.md                         # Installation guide (Korean)
├── CLAUDE.md                         # This file - AI assistant context
├── CHANGELOG.md                      # Version history
├── Gemini-RAG-Integration.md        # Gemini integration docs
│
├── templates/
│   └── SPEC_TEMPLATE.md              # Template for concept specifications
│
├── resources/                        # Complete methodology documentation
│   ├── 00-START-HERE.md              # Learning paths and navigation
│   ├── 01-Methodology-Overview.md    # Philosophy and principles
│   ├── 02-Concept-Design-Guide.md    # How to design concepts
│   ├── 03-Additive-Programming.md    # How to grow code
│   ├── 04-Synchronization-Layer.md   # How concepts interact
│   ├── Project-Type-Patterns.md      # Real-world project patterns
│   ├── AI-Performance-Evaluation.md  # AI tool benchmarking
│   ├── QUICKSTART.md                 # 30-minute tutorial
│   ├── README.md                     # Resources overview
│   └── SPEC_TEMPLATE.md              # Duplicate template
│
├── examples/
│   └── TodoItem-example.md           # Complete working example
│
├── upload_docs.py                    # Gemini file upload script
└── gemini_files.json                 # Gemini file tracking
```

---

## Core Methodology: The 5 Absolute Rules

### Rule #1: Concepts NEVER Import Other Concepts

```python
# ❌ FORBIDDEN
from concepts.user import User
from concepts.post import Post

class Comment:
    def create(self):
        user = User().get_user()  # BREAKS INDEPENDENCE

# ✅ CORRECT - Store only IDs
class Comment:
    def create(self, comment_id, author_id, post_id):
        self._comments[comment_id] = {
            'author_id': author_id,  # Just ID, no import
            'post_id': post_id
        }
```

**Why**: Maintains concept independence, enables parallel development, reduces AI context size.

### Rule #2: State is ALWAYS Private

```python
# ❌ WRONG
class TodoItem:
    def __init__(self):
        self.todos = {}  # Public - anyone can modify

# ✅ CORRECT
class TodoItem:
    def __init__(self):
        self._todos = {}  # Private with _ prefix
```

**Why**: Encapsulation, controlled access, prevents external state corruption.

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

**Why**: Prevents external code from corrupting internal state.

### Rule #4: Add, Don't Modify

```python
# ❌ WRONG - Modifying existing function
def calculate_price(items, with_tax=False):  # Changed signature!
    # This breaks existing callers

# ✅ CORRECT - Add new function
def calculate_price(items):
    return sum(i.price for i in items)

def calculate_price_with_tax(items, tax_rate):
    return calculate_price(items) * (1 + tax_rate)  # Extends, doesn't modify
```

**Why**: Preserves existing functionality, prevents cascading breakage, maintains test stability.

### Rule #5: Single Purpose per Concept

```python
# ❌ WRONG - Multiple purposes
PURPOSE: Manage users and posts and comments and notifications

# ✅ CORRECT - One purpose each
User:         Manage user accounts
Post:         Represent blog posts
Comment:      Enable discussion
Notification: Alert users of events
```

**Why**: Clear boundaries, focused testing, better reusability, simpler AI context.

---

## Development Workflow for AI Assistants

### Phase 1: Identify Concepts (Human-Led)

When a user requests a new project:

1. **Ask about domain**: "What is the main purpose of this application?"
2. **Identify 5-8 core entities**: Things (nouns), not processes (verbs)
3. **Verify single purpose**: Each concept answers "What is its ONE job?"
4. **Check independence**: Can each work without knowing about others?

**Example Prompts**:
```
"I'm building a blog platform"
→ Suggest: User, Post, Comment, Tag, Like concepts

"I need a Todo app with tags and search"
→ Suggest: TodoItem, Tag, Search, Storage concepts
```

### Phase 2: Design Each Concept (Use SPEC.md Template)

For EVERY concept, create `concepts/[ConceptName]/SPEC.md`:

1. **PURPOSE**: One sentence, no "and"
2. **OPERATIONAL PRINCIPLE**: Concrete usage story
3. **STATE**: Private data structures (_prefix)
4. **ACTIONS**: Methods with pre/post-conditions
5. **SYNCHRONIZATIONS**: Events emitted/listened to

**Reference**: Use `/templates/SPEC_TEMPLATE.md` as the template.

### Phase 3: Implement Independently (AI-Assisted)

Each concept in isolation:

```python
# concepts/User/user.py
import copy
from typing import Dict

class User:
    """User concept - manages user accounts"""

    def __init__(self):
        self._users: Dict[str, dict] = {}
        self._next_id: int = 1

    def create_user(self, email: str, name: str) -> dict:
        """
        Pre-conditions:
        - email must be valid format
        - email must not already exist

        Post-conditions:
        - New user created
        - User count increases by 1
        """
        # Validation
        if not email or '@' not in email:
            raise ValueError("Invalid email")

        # Check uniqueness
        for user in self._users.values():
            if user['email'] == email:
                raise ValueError("Email already exists")

        # Create user
        user_id = str(self._next_id)
        self._next_id += 1

        self._users[user_id] = {
            'id': user_id,
            'email': email,
            'name': name
        }

        # Return deep copy
        return copy.deepcopy(self._users[user_id])
```

**Key Points**:
- No imports of other concepts
- All state private (_prefix)
- All returns use copy.deepcopy()
- Pre/post-conditions documented
- Validation explicit

### Phase 4: Define Synchronizations (Explicit Layer)

Create `synchronizations/[concept1]_[concept2]_sync.py`:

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

**Common Patterns**:
1. **Cascade Delete**: Parent deletion triggers child deletion
2. **Cleanup**: Item deletion removes relationships
3. **Counter Update**: Action triggers count update
4. **Notification**: Event triggers user notification
5. **State Transition**: One state change triggers another

### Phase 5: Test Everything (>90% Coverage)

```python
# concepts/User/test_user.py
def test_operational_principle():
    """
    This test NEVER changes - it defines the concept
    Tests the archetypal usage scenario from SPEC.md
    """
    user = User()

    # User signs up
    result = user.create_user("test@example.com", "Test User")
    assert result['email'] == "test@example.com"
    assert result['name'] == "Test User"

    # User can be retrieved
    retrieved = user.get_user(result['id'])
    assert retrieved['email'] == "test@example.com"
```

**Test Categories**:
1. **Operational Principle**: The archetypal scenario (never changes)
2. **Pre-conditions**: Verify actions fail when pre-conditions not met
3. **Invariants**: State rules always hold
4. **Edge Cases**: Boundary conditions
5. **Encapsulation**: Deep copies prevent external mutation

---

## Project Structure Template

When creating a new ConceptGarden project:

```
my-project/
├── ARCHITECTURE.md              # Concept catalog and dependencies
│   # Lists all concepts, their purposes, and synchronizations
│
├── concepts/
│   ├── User/
│   │   ├── SPEC.md              # Design specification
│   │   ├── user.py              # Implementation
│   │   └── test_user.py         # Tests (>90% coverage)
│   │
│   ├── Post/
│   │   ├── SPEC.md
│   │   ├── post.py
│   │   └── test_post.py
│   │
│   └── Comment/
│       ├── SPEC.md
│       ├── comment.py
│       └── test_comment.py
│
├── synchronizations/
│   ├── user_post_sync.py
│   ├── post_comment_sync.py
│   └── setup.py                 # Initialize all synchronizations
│
└── tests/
    └── test_integration.py      # End-to-end tests
```

---

## Common Patterns by Project Type

### Pattern 1: CRUD + Business Logic (Todo, Blog, E-commerce)

**Concepts**: 4-8 data-centric concepts
**Best For**: Python CLI, TypeScript Web
**AI Difficulty**: ⭐ Easy

```
Example: Todo + Tag + Search
Concepts:
- TodoItem: Represent individual tasks
- Tag: Organize items by labels
- Search: Find items by criteria
- Storage: Persist data

Synchronizations:
- TodoItem.delete → Tag.removeFromItem
- TodoItem.create → Search.index
- All changes → Storage.save
```

**Reference**: `resources/Project-Type-Patterns.md#Pattern-1`

### Pattern 2: API Aggregation (Dashboards, Multi-API Services)

**Concepts**: 5-10 provider-based concepts
**Best For**: Python FastAPI, Node.js
**AI Difficulty**: ⭐⭐⭐ Medium

```
Example: Weather + News Dashboard
Concepts:
- WeatherProvider: Fetch weather data
- NewsProvider: Fetch news data
- Cache: Store API responses
- DataNormalizer: Unify formats
- Dashboard: Aggregate display

Synchronizations:
- Provider.fetch → Cache.store
- Cache.expire → Provider.refetch
```

**Reference**: `resources/Project-Type-Patterns.md#Pattern-2`

### Pattern 3: Algorithm-Centric (Search Engine, Processors)

**Concepts**: 6-12 pipeline concepts
**Best For**: Python, Rust
**AI Difficulty**: ⭐⭐⭐⭐ Hard

```
Example: Mini Search Engine
Concepts:
- FileScanner: Discover files
- Tokenizer: Break into tokens
- InvertedIndex: Map words to docs
- Scorer: Rank results
- QueryParser: Parse search queries

Synchronizations:
- FileScanner.found → Tokenizer.process
- Tokenizer.done → InvertedIndex.build
```

**Reference**: `resources/Project-Type-Patterns.md#Pattern-3`

---

## AI Assistant Collaboration Guidelines

### Effective Prompts

```
✅ "ConceptGarden 방법론으로 [기능] 구현해줘"
✅ "SPEC_TEMPLATE.md 사용해서 [Concept] 설계해줘"
✅ "Additive 방식으로 [기능] 추가해줘"
✅ "Synchronization 패턴으로 [상호작용] 구현해줘"
```

### Prompts to Avoid

```
❌ "User와 Post를 연결해줘" (직접 연결 금지 - use sync)
❌ "이 코드 수정해줘" (additive로 접근)
❌ "빠르게 만들어줘" (규칙 무시 가능성)
```

### Progressive Disclosure Strategy

**Level 1 (Always Reference)**:
- Core rules and workflow (this CLAUDE.md)
- SPEC_TEMPLATE.md for new concepts
- Common patterns

**Level 2 (Load on Request)**:
```
"resources/01-Methodology-Overview.md 읽고 설명해줘"
"resources/02-Concept-Design-Guide.md 참고해서 설계해줘"
"resources/03-Additive-Programming.md 패턴 보여줘"
```

**Level 3 (Deep Dives)**:
```
"resources/04-Synchronization-Layer.md의 고급 패턴 적용해줘"
"resources/Project-Type-Patterns.md에서 API Aggregation 패턴 사용해줘"
```

---

## Quality Checklist

Before marking any concept complete, verify:

- [ ] **PURPOSE** stated in single sentence (no "and")
- [ ] **OPERATIONAL PRINCIPLE** tells concrete story
- [ ] **All state** is private (starts with `_`)
- [ ] **No imports** of other concepts
- [ ] **All actions** have pre/post-conditions documented
- [ ] **Returns** use `copy.deepcopy()` for all data
- [ ] **Test coverage** >90%
- [ ] **Synchronizations** documented in SPEC.md
- [ ] **Name is a noun** (not verb or process)
- [ ] **SPEC.md exists** in concepts/[Name]/ directory
- [ ] **Tests follow** operational principle

---

## Common Mistakes to Avoid

### 1. Cross-Concept Imports

```python
# ❌ NEVER DO THIS
from concepts.user import User

class Post:
    def create(self, author_id):
        user = User().get_user(author_id)  # WRONG!
```

**Solution**: Store IDs only, validate in synchronization layer if needed.

### 2. Modifying Existing Code

```python
# ❌ NEVER DO THIS
def calculate_price(items, with_tax=False):  # Changed signature
    # This breaks existing callers

# ✅ DO THIS INSTEAD
def calculate_price_with_tax(items, tax_rate):
    subtotal = calculate_price(items)  # Reuse existing
    return subtotal * (1 + tax_rate)   # Add new
```

**Solution**: Add new functions that compose existing ones.

### 3. Multiple Purposes

```python
# ❌ NEVER DO THIS
PURPOSE: Manage users and posts and comments and notifications

# ✅ DO THIS INSTEAD
User:         Manage user accounts
Post:         Represent blog posts
Comment:      Enable discussion
Notification: Alert users of events
```

**Solution**: Split into separate concepts, each with single purpose.

### 4. Public State

```python
# ❌ NEVER DO THIS
class TodoItem:
    def __init__(self):
        self.todos = {}  # Public!

# ✅ DO THIS INSTEAD
class TodoItem:
    def __init__(self):
        self._todos = {}  # Private

    def get_todos(self):
        return copy.deepcopy(list(self._todos.values()))
```

**Solution**: Make all state private, provide accessor methods with deep copies.

### 5. Returning Internal References

```python
# ❌ NEVER DO THIS
def get_todo(self, todo_id):
    return self._todos[todo_id]  # Direct reference!

# ✅ DO THIS INSTEAD
import copy

def get_todo(self, todo_id):
    return copy.deepcopy(self._todos[todo_id])  # Safe copy
```

**Solution**: Always use `copy.deepcopy()` when returning data.

---

## Success Metrics

Track these to ensure methodology effectiveness:

- **Concept Purity**: >95% have single clear purpose ✓
- **Independence**: 100% have no cross-imports ✓
- **Test Coverage**: >90% per concept ✓
- **Sync Complexity**: <5 average per concept ✓
- **Integration Defects**: Declining trend ✓

### Measured Improvements

From real-world ConceptGarden application:

- **26-40% faster feature delivery** vs traditional AI-assisted development
- **50-70% reduction in integration defects** vs feature-branch development
- **3-5× improvement in code reuse** through concept catalog
- **60-80% reduction in architectural debates** (clear framework)
- **Maintained or improved quality** despite faster delivery

---

## Key Files Reference

### For AI Assistants to Read

| File | Purpose | When to Read |
|------|---------|--------------|
| `CLAUDE.md` | AI context (this file) | Always (primary reference) |
| `templates/SPEC_TEMPLATE.md` | Concept specification template | Creating new concepts |
| `examples/TodoItem-example.md` | Complete working example | Learning the pattern |
| `resources/00-START-HERE.md` | Learning paths | User asks for guidance |
| `resources/QUICKSTART.md` | 30-min tutorial | User wants hands-on start |
| `resources/Project-Type-Patterns.md` | Real-world patterns | Specific project type |

### For Users to Read

| File | Purpose | Audience |
|------|---------|----------|
| `README.md` | Installation guide | First-time users |
| `SKILL.md` | Skill definition | Claude Code system |
| `resources/01-Methodology-Overview.md` | Philosophy | Understanding principles |
| `resources/02-Concept-Design-Guide.md` | Design guide | Creating concepts |

---

## Installation & Usage (For Users)

### Installation

```bash
# Method 1: Direct copy (recommended)
cp -r concept-garden-skill ~/.claude/skills/

# Method 2: Symbolic link (for development)
ln -s $(pwd)/concept-garden-skill ~/.claude/skills/concept-garden
```

### Verification

Ask Claude Code:
```
"ConceptGarden 방법론을 사용해서 블로그 시스템을 만들고 싶어"
```

Claude should automatically load this skill and guide according to the methodology.

---

## Example AI Interaction Flow

### Starting a New Project

**User**: "ConceptGarden으로 Todo + Tag + Search 앱을 만들고 싶어"

**AI Response**:
```
ConceptGarden 방법론을 적용하겠습니다. 필요한 concepts를 식별했습니다:

1. TodoItem - 개별 작업 표현 및 관리
2. Tag - 레이블로 항목 조직화
3. Search - 조건별 항목 검색
4. Storage - 데이터 영속화

각 concept의 SPEC.md를 작성할까요?
```

### Designing a Concept

**User**: "TodoItem의 SPEC.md를 작성해줘"

**AI Response**:
```
[Uses templates/SPEC_TEMPLATE.md as template]

# TodoItem Concept Specification

## PURPOSE
개별 할일 작업을 표현하고 관리

## OPERATIONAL PRINCIPLE
사용자가 "우유 사기" 할일을 생성하면
목록에 미완료 상태로 나타남.
사용자가 완료 표시하면
완료 상태로 변경되고 타임스탬프 기록됨.

## STATE
{
  "_todos": Dict[str, dict],  # {todo_id: {text, completed, created_at}}
  "_next_id": int             # 자동 증가 ID
}

[... continues with full SPEC]
```

### Implementing a Concept

**User**: "이 SPEC.md 기반으로 todoitem.py 구현해줘"

**AI Response**:
```python
"""
TodoItem Concept
PURPOSE: 개별 할일 작업을 표현하고 관리
"""
import copy
from datetime import datetime
from typing import Dict, List

class TodoItem:
    def __init__(self):
        self._todos: Dict[str, dict] = {}
        self._next_id: int = 1

    def create_todo(self, text: str) -> dict:
        """
        Pre-conditions:
        - text must be non-empty

        Post-conditions:
        - New todo added
        - completed set to False
        """
        if not text or not text.strip():
            raise ValueError("Todo text cannot be empty")

        todo_id = str(self._next_id)
        self._next_id += 1

        self._todos[todo_id] = {
            'id': todo_id,
            'text': text.strip(),
            'completed': False,
            'created_at': datetime.now()
        }

        return copy.deepcopy(self._todos[todo_id])

    # [... more methods with deep copies]
```

### Adding Features (Additive)

**User**: "TodoItem에 priority 기능을 추가하고 싶은데 기존 코드는 안 바꾸고 싶어"

**AI Response**:
```
Additive Programming 방식으로 추가하겠습니다:

1. 기존 create_todo()는 그대로 유지
2. 새 메서드 create_todo_with_priority() 추가
3. 새 메서드 set_priority() 추가
4. 기존 코드 수정 없음!

[Implements new methods that compose existing ones]
```

---

## When NOT to Use ConceptGarden

Be honest with users:

- Simple scripts or utilities (<100 lines)
- Throwaway prototypes
- Systems with <5 distinct features
- Pure algorithm code (compilers, scientific computing)
- Fixed, unchanging requirements

For these cases, suggest simpler approaches.

---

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

---

## Version History

- **2.0.0** (2025-11-15): Based on official ConceptGarden methodology (nbright)
- **1.0.0**: Initial draft (discarded)

---

## Remember

As an AI assistant working with ConceptGarden:

1. **Concepts are independent atoms** - Never import other concepts
2. **Synchronizations are visible bonds** - Explicit interaction layer
3. **Growth is additive** - Add functions, don't modify
4. **Architecture is explicit** - SPEC.md for every concept
5. **Tests define contracts** - Operational Principle never changes

**This is software gardening, not software construction.** 🌱

Help users grow maintainable, flexible systems through disciplined independence and additive evolution.
