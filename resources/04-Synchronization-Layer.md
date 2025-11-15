# Synchronization Layer Guide

## What is the Synchronization Layer?

The synchronization layer is where **concepts interact** without directly depending on each other. It's the "glue" that connects independent concepts while maintaining their independence.

Think of it as a **switchboard**: concepts don't call each other directly; they connect through explicit, visible synchronizations.

## Core Principles

### 1. Synchronizations are Observers

Synchronizations **watch** concept actions and trigger appropriate responses:

```python
# Synchronization observes and responds
def setup_user_post_sync(user, post):
    """When user deleted, delete their posts"""

    # Observe user deletion
    user.on_delete(
        # Respond by triggering post action
        lambda event: post.delete_all_by_author(event['user_id'])
    )
```

### 2. Synchronizations are Stateless

Synchronizations have **NO state** of their own:

```python
# ✅ Good: Stateless
def setup_post_comment_sync(post, comment):
    post.on_delete(
        lambda event: comment.delete_all_by_post(event['post_id'])
    )

# ❌ Bad: Has state
class PostCommentSync:
    def __init__(self):
        self.pending_deletions = []  # State! Don't do this

    def sync(self, post, comment):
        # ...
```

### 3. Synchronizations are Side-Effect-Free

Synchronizations only **trigger concept actions**, they don't modify state directly:

```python
# ✅ Good: Uses concept actions
def setup_category_todo_sync(category, todo):
    category.on_delete(
        lambda event: todo.uncategorize_todos(event['category_id'])
    )

# ❌ Bad: Direct state manipulation
def setup_category_todo_sync(category, todo):
    def handler(event):
        cat_id = event['category_id']
        # DON'T do this!
        for tid in todo._todos:  # Direct state access
            if todo._todos[tid]['category'] == cat_id:
                todo._todos[tid]['category'] = None
```

### 4. Synchronizations are Explicit

All concept interactions must be visible in the `/synchronizations` directory:

```
/synchronizations/
  ├── user_post_sync.py
  ├── user_comment_sync.py
  ├── post_comment_sync.py
  ├── post_like_sync.py
  └── README.md  # Documents all synchronizations
```

## Synchronization Patterns

### Pattern 1: Cascade Delete

**When**: Entity A deleted → Delete all related entities in B

```python
def setup_user_todo_sync(user, todo):
    """
    Cascade Pattern: User deletion cascades to todos

    When: User deleted
    Then: All user's todos deleted
    """
    user.on_delete(
        lambda event: todo.delete_all_by_owner(event['user_id'])
    )
```

**Real Examples**:
- User deleted → Delete all their Posts
- Post deleted → Delete all Comments on it
- Community deleted → Delete all CommunityPosts in it

### Pattern 2: Cleanup

**When**: Entity A deleted → Remove references in B (but don't delete B)

```python
def setup_category_todo_sync(category, todo):
    """
    Cleanup Pattern: Category deletion removes category from todos

    When: Category deleted
    Then: Todos uncategorized (not deleted)
    """
    category.on_delete(
        lambda event: todo.uncategorize_todos(event['category_id'])
    )
```

**Real Examples**:
- Tag deleted → Remove tag from all Posts (posts remain)
- User deleted → Leave Communities (communities remain)

### Pattern 3: Counter Update

**When**: Entity created/deleted in A → Update count in B

```python
def setup_post_comment_counter_sync(post, comment):
    """
    Counter Pattern: Track comment count on posts

    When: Comment created/deleted
    Then: Update post's comment count
    """
    comment.on_create(
        lambda event: post.increment_comment_count(event['post_id'])
    )

    comment.on_delete(
        lambda event: post.decrement_comment_count(event['post_id'])
    )
```

**Real Examples**:
- Like created → Increment post's like count
- Vote created → Update post's score
- Member joins → Increment community member count

### Pattern 4: Notification

**When**: Action in A → Notify through B

```python
def setup_comment_notification_sync(comment, notification):
    """
    Notification Pattern: New comment triggers notification

    When: Comment created
    Then: Notify post author
    """
    comment.on_create(
        lambda event: notification.send(
            user_id=event['post_author_id'],
            type='new_comment',
            data=event
        )
    )
```

**Real Examples**:
- User mentioned → Send notification
- Post published → Notify followers
- Order placed → Send confirmation email

### Pattern 5: State Transition

**When**: Action in A triggers state change in B

```python
def setup_payment_order_sync(payment, order):
    """
    State Transition Pattern: Payment success completes order

    When: Payment confirmed
    Then: Order status → 'completed'
    """
    payment.on_success(
        lambda event: order.mark_completed(event['order_id'])
    )

    payment.on_failure(
        lambda event: order.mark_failed(event['order_id'])
    )
```

**Real Examples**:
- Inventory depleted → Order status to 'out_of_stock'
- All tasks completed → Project status to 'done'
- Review submitted → Product status to 'reviewed'

## Event Handler System

### Registering Handlers

Concepts provide handler registration methods:

```python
class User:
    def __init__(self):
        self._delete_handlers = []

    def on_delete(self, handler):
        """Register handler for delete events"""
        self._delete_handlers.append(handler)

    def delete_user(self, user_id):
        """Delete user and trigger handlers"""
        # Perform deletion
        if user_id not in self._users:
            raise ValueError(f"User {user_id} not found")

        # Trigger handlers
        event = {'user_id': user_id}
        for handler in self._delete_handlers:
            handler(event)

        # Complete deletion
        del self._users[user_id]
```

### Event Data Format

Events should be dictionaries with relevant data:

```python
# ✅ Good: Clear event data
event = {
    'user_id': 'u123',
    'timestamp': datetime.now(),
    'reason': 'user_request'
}

# ✅ Good: Minimal but sufficient
event = {'post_id': 'p456'}

# ❌ Bad: Passing entire objects
event = user_object  # Don't pass object references!

# ❌ Bad: Non-dict data (unless documented)
event = 'u123'  # String is unclear
```

## Implementation Structure

### File Structure

Each synchronization gets its own file:

```
/synchronizations/
  ├── user_post_sync.py
  ├── user_comment_sync.py
  ├── post_comment_sync.py
  └── test_synchronizations.py
```

### Standard Template

```python
"""
[Concept1]_[Concept2] Synchronization

PURPOSE: [Why this synchronization exists]
PATTERN: [Cascade|Cleanup|Counter|Notification|StateTransition]
"""

def setup_[concept1]_[concept2]_sync(concept1, concept2):
    """
    Set up synchronization between [Concept1] and [Concept2]

    When: [Concept1].[action]
    Then: [Concept2].[action]

    Args:
        concept1: Instance of [Concept1]
        concept2: Instance of [Concept2]

    Returns:
        dict: Synchronization metadata for documentation
    """

    def handle_[event_name](event):
        """Handle [concept1] [event_name] event"""
        # Extract data from event
        entity_id = event['entity_id']

        # Trigger concept2 action
        concept2.action(entity_id)

    # Register handler
    concept1.on_[event](handle_[event_name])

    # Return metadata
    return {
        'trigger': '[Concept1].[action]',
        'listener': '[Concept2].[action]',
        'pattern': '[pattern_name]',
        'description': '[Brief description]'
    }
```

### Example Implementation

```python
"""
User_Post Synchronization

PURPOSE: When user deleted, delete all their posts
PATTERN: Cascade
"""

def setup_user_post_sync(user, post):
    """
    Set up cascade deletion from User to Post

    When: User.delete_user()
    Then: Post.delete_all_by_author()

    Args:
        user: Instance of User concept
        post: Instance of Post concept

    Returns:
        dict: Synchronization metadata
    """

    def handle_user_delete(event):
        """Handle user deletion event"""
        user_id = event['user_id']
        post.delete_all_by_author(user_id)

    # Register handler
    user.on_delete(handle_user_delete)

    # Return metadata
    return {
        'trigger': 'User.delete_user',
        'listener': 'Post.delete_all_by_author',
        'pattern': 'cascade',
        'description': 'When user deleted, delete all their posts'
    }
```

## Multi-Level Cascades

Some synchronizations trigger other synchronizations:

```python
# Level 1: User deleted
User.delete_user('u1')
  ↓ (triggers)
# Level 2: User's posts deleted
Post.delete_all_by_author('u1')
  ↓ (triggers)
# Level 3: Comments on those posts deleted
Comment.delete_all_by_post(['p1', 'p2', 'p3'])
  ↓ (triggers)
# Level 4: Likes on those comments deleted
Like.delete_all_by_target('comment', ['c1', 'c2', 'c3'])
```

**Document cascade chains** in synchronization README:

```markdown
### User Deletion Cascade

```
User.delete_user()
  ├─→ Delete all Posts (user_post_sync)
  │     ├─→ Delete Comments on posts (post_comment_sync)
  │     │     └─→ Delete Likes on comments (comment_like_sync)
  │     └─→ Delete Likes on posts (post_like_sync)
  ├─→ Delete all Comments (user_comment_sync)
  │     └─→ Delete Likes on comments (comment_like_sync)
  └─→ Delete all Sessions (user_session_sync)
```
```

## Testing Synchronizations

### Test Structure

```python
"""Tests for synchronization layer"""

class TestUserPostSync:
    """Test User-Post synchronization"""

    def test_user_deletion_deletes_posts(self):
        """When user deleted, their posts should be deleted"""
        # Arrange
        user = User()
        post = Post()
        setup_user_post_sync(user, post)

        user.register('u1', 'user@example.com', 'pass')
        post.create_post('p1', 'u1', 'Title', 'Content')
        post.create_post('p2', 'u1', 'Title2', 'Content2')

        # Act
        user.delete_user('u1')

        # Assert
        assert post.list_posts() == []

    def test_sync_metadata(self):
        """Synchronization returns correct metadata"""
        user = User()
        post = Post()

        metadata = setup_user_post_sync(user, post)

        assert metadata['trigger'] == 'User.delete_user'
        assert metadata['pattern'] == 'cascade'
```

### Test Categories

1. **Happy Path Tests**: Verify trigger causes expected response
2. **Cascade Chain Tests**: Verify multi-level cascades work
3. **No Orphan Tests**: Verify cleanup is complete
4. **Metadata Tests**: Verify synchronization configuration

## Application Setup

### Initialization

Set up all synchronizations at application startup:

```python
# app_setup.py
from concepts.User.user import User
from concepts.Post.post import Post
from concepts.Comment.comment import Comment
from concepts.Like.like import Like

from synchronizations.user_post_sync import setup_user_post_sync
from synchronizations.user_comment_sync import setup_user_comment_sync
from synchronizations.post_comment_sync import setup_post_comment_sync
from synchronizations.post_like_sync import setup_post_like_sync
from synchronizations.comment_like_sync import setup_comment_like_sync

def initialize_app():
    """Initialize application with all concepts and synchronizations"""

    # Create concept instances
    user = User()
    post = Post()
    comment = Comment()
    like = Like()

    # Set up synchronizations
    setup_user_post_sync(user, post)
    setup_user_comment_sync(user, comment)
    setup_post_comment_sync(post, comment)
    setup_post_like_sync(post, like)
    setup_comment_like_sync(comment, like)

    # Return concept instances
    return {
        'user': user,
        'post': post,
        'comment': comment,
        'like': like
    }

# Usage
concepts = initialize_app()
user = concepts['user']
post = concepts['post']
```

## Dependency Graph

### Visualizing Dependencies

Track concept dependencies through synchronizations:

```python
def build_dependency_graph(sync_metadata_list):
    """Build dependency graph from synchronization metadata"""

    graph = {}
    for sync in sync_metadata_list:
        trigger_concept = sync['trigger'].split('.')[0]
        listener_concept = sync['listener'].split('.')[0]

        if trigger_concept not in graph:
            graph[trigger_concept] = []

        graph[trigger_concept].append({
            'listens': listener_concept,
            'pattern': sync['pattern']
        })

    return graph
```

### Detecting Cycles

```python
def has_circular_dependency(graph):
    """Detect circular dependencies in synchronization graph"""

    def visit(node, visited, rec_stack):
        visited.add(node)
        rec_stack.add(node)

        for neighbor in graph.get(node, []):
            listener = neighbor['listens']
            if listener not in visited:
                if visit(listener, visited, rec_stack):
                    return True
            elif listener in rec_stack:
                return True  # Cycle detected!

        rec_stack.remove(node)
        return False

    visited = set()
    for node in graph:
        if node not in visited:
            if visit(node, visited, set()):
                return True

    return False
```

## Best Practices

### 1. One File Per Synchronization

```
✅ Good:
/synchronizations/
  ├── user_post_sync.py
  ├── user_comment_sync.py
  └── post_comment_sync.py

❌ Bad:
/synchronizations/
  └── all_syncs.py  # Everything in one file
```

### 2. Clear Naming

```python
# ✅ Good: Clear what it syncs
setup_user_post_sync(user, post)
setup_post_comment_sync(post, comment)

# ❌ Bad: Unclear names
setup_sync1(user, post)
setup_cascade(post, comment)
```

### 3. Document Purpose

Every sync file should have:

```python
"""
[Concept1]_[Concept2] Synchronization

PURPOSE: [One sentence]
PATTERN: [Pattern name]

CASCADE:
```
[Concept1].[action]
  └─→ [Concept2].[action]
```
"""
```

### 4. Return Metadata

```python
def setup_sync(concept1, concept2):
    # ... setup code ...

    return {
        'trigger': 'Concept1.action',
        'listener': 'Concept2.action',
        'pattern': 'cascade',
        'description': 'Brief description'
    }
```

### 5. Test Thoroughly

- Test happy path
- Test cascade chains
- Test no orphaned data
- Test metadata accuracy

## Common Mistakes

### ❌ Synchronizations with State

```python
# Bad: Stateful synchronization
class UserPostSync:
    def __init__(self):
        self.pending = []  # State!

    def setup(self, user, post):
        # ...
```

### ❌ Direct State Access

```python
# Bad: Accessing private state
def setup_sync(user, post):
    def handler(event):
        user_id = event['user_id']
        # DON'T access private state!
        posts_to_delete = [p for p in post._posts.values()
                          if p['author'] == user_id]
```

### ❌ Complex Logic in Handlers

```python
# Bad: Too much logic
def handler(event):
    # 50 lines of business logic
    # Validation, transformation, etc.
    # This should be in the concept!
```

**Better**: Keep handlers simple, push logic to concepts

```python
# Good: Handler just calls concept action
def handler(event):
    post.delete_all_by_author(event['user_id'])
    # Logic lives in delete_all_by_author
```

## Next Steps

1. **Read**: [templates/SYNC_TEMPLATE.py](templates/SYNC_TEMPLATE.py) for implementation template
2. **Practice**: Implement a simple sync (user_todo_sync)
3. **Study**: Review [examples/](examples/) for complete examples
4. **Next**: [05-Project-Setup-Guide.md](05-Project-Setup-Guide.md)

---

**Key Takeaway**: Synchronizations make concept interactions **explicit, visible, and maintainable**. They're the architectural "seams" that let you evolve concepts independently while maintaining system coherence.
