# Real-World Project Patterns for ConceptGarden

**How to apply ConceptGarden methodology to different project types**

## Project Type Classification

Different project types require different concept decomposition strategies.

### Type 1: CRUD + Business Logic (Data-Centric)
Examples: Todo apps, Blog platforms, E-commerce
**Key characteristic**: Rich data models with relationships

### Type 2: API Aggregation (Integration-Centric)
Examples: Weather dashboard, News aggregator, Multi-API services
**Key characteristic**: External data integration and normalization

### Type 3: Algorithm-Centric (Computation-Focused)
Examples: Search engines, Data processors, Analytics tools
**Key characteristic**: Complex algorithms and data structures

---

## Pattern 1: Todo + Tags + Search + Persistence

### Concept Decomposition

```
Core Concepts (Independent):
1. TodoItem - Represent individual tasks
2. Tag - Organize items by labels
3. Search - Find items by criteria
4. Storage - Persist data to disk/database

Synchronization Patterns:
- TodoItem.delete → Tag.removeFromItem
- Search indexes TodoItem.create/update
- Storage observes all concept changes
```

### Detailed Concept Breakdown

#### 1. TodoItem Concept
```
PURPOSE: Represent and manage individual todo tasks

STATE:
{
  "_todos": Dict[str, dict],
  "_next_id": int
}

ACTIONS:
- create_todo(text, due_date)
- complete_todo(todo_id)
- update_todo(todo_id, text)
- delete_todo(todo_id)
- list_todos(filter)

SYNCHRONIZATIONS:
Triggers:
- TodoItem.create → Search.index, Storage.save
- TodoItem.delete → Tag.cleanup, Search.remove, Storage.delete
```

#### 2. Tag Concept
```
PURPOSE: Organize todos by labeled categories

STATE:
{
  "_tags": Dict[str, Tag],
  "_item_tags": Dict[str, Set[str]]  # item_id → tag_ids
}

ACTIONS:
- create_tag(name, color)
- add_to_item(tag_id, item_id)
- remove_from_item(tag_id, item_id)
- get_items_by_tag(tag_id)

SYNCHRONIZATIONS:
Listens To:
- TodoItem.delete(item_id) → remove from all tags
```

#### 3. Search Concept
```
PURPOSE: Find todos by text/tag/date criteria

STATE:
{
  "_index": Dict[str, Set[str]],  # word → item_ids
  "_metadata": Dict[str, dict]     # item_id → searchable fields
}

ACTIONS:
- index_item(item_id, text, tags, date)
- search(query, filters)
- remove_from_index(item_id)

SYNCHRONIZATIONS:
Listens To:
- TodoItem.create/update → rebuild index
- TodoItem.delete → remove from index
```

#### 4. Storage Concept
```
PURPOSE: Persist all data to SQLite/JSON

STATE:
{
  "_db_connection": Connection,
  "_sync_queue": Queue
}

ACTIONS:
- save(concept_name, data)
- load(concept_name)
- backup()

SYNCHRONIZATIONS:
Listens To:
- ALL concepts → save on changes
```

### AI Collaboration Strategy

```
Phase 1: Concept Design (Human-led)
"ConceptGarden으로 Todo+Tag+Search 앱을 만들 거야.
4개 concept이 필요해: TodoItem, Tag, Search, Storage
각각의 SPEC.md를 작성해줘"

Phase 2: Implementation (AI-parallel)
"TodoItem concept 구현해줘 (no imports!)"
"Tag concept 구현해줘 (independent!)"
"Search concept 구현해줘"
"Storage concept 구현해줘"

Phase 3: Synchronization (Explicit)
"TodoItem 삭제 시 Tag에서도 제거하는 sync 만들어줘"
"Search가 TodoItem 변경사항 index하도록 sync 만들어줘"
```

---

## Pattern 2: API Aggregation Service

### Concept Decomposition

```
Core Concepts:
1. WeatherProvider - Fetch weather data
2. NewsProvider - Fetch news data
3. CurrencyProvider - Fetch currency rates
4. DataNormalizer - Convert to common format
5. Cache - Store API responses
6. RateLimiter - Control API call frequency

Synchronizations:
- All Providers → Cache on successful fetch
- RateLimiter guards all Provider calls
- DataNormalizer transforms Provider outputs
```

### Detailed Breakdown

#### 1. Provider Concept (Pattern)
```
PURPOSE: Fetch data from external API

STATE:
{
  "_api_key": str,
  "_base_url": str,
  "_timeout": int
}

ACTIONS:
- fetch(query)
- validate_response(data)
- handle_error(error)

SYNCHRONIZATIONS:
Triggers:
- fetch_success → Cache.store
- fetch_failure → RateLimiter.backoff
```

#### 2. Cache Concept
```
PURPOSE: Store API responses to reduce calls

STATE:
{
  "_cache": Dict[str, CacheEntry],
  "_ttl": Dict[str, datetime]
}

ACTIONS:
- get(key)
- set(key, value, ttl)
- invalidate(key)
- cleanup_expired()

SYNCHRONIZATIONS:
Listens To:
- Provider.fetch_success → store result
```

#### 3. DataNormalizer Concept
```
PURPOSE: Convert various API formats to common DTO

STATE:
{
  "_schema": Dict[str, Schema]
}

ACTIONS:
- normalize_weather(raw_data)
- normalize_news(raw_data)
- normalize_currency(raw_data)

SYNCHRONIZATIONS:
Listens To:
- Provider.fetch_success → normalize before cache
```

### Why This Decomposition Works

✅ **Each provider is independent** - Can work in isolation
✅ **Cache doesn't know about providers** - Generic storage
✅ **Normalizer is pure logic** - No state, just transformation
✅ **RateLimiter is reusable** - Works with any provider
✅ **Easy to add new API** - Just implement Provider pattern

### AI Collaboration Strategy

```
Phase 1: Pattern Design
"API aggregator를 ConceptGarden으로 만들어.
Provider pattern으로 각 API를 concept으로 분리해줘"

Phase 2: Implement One Provider First
"WeatherProvider SPEC.md 작성 + 구현해줘"

Phase 3: Replicate Pattern
"WeatherProvider와 같은 패턴으로 NewsProvider 만들어줘"

Phase 4: Add Cross-Cutting Concerns
"모든 Provider 호출을 Cache하는 sync 만들어줘"
"RateLimiter로 모든 Provider를 감싸는 sync 만들어줘"
```

---

## Pattern 3: Mini Search Engine

### Concept Decomposition

```
Core Concepts:
1. FileScanner - Find and read text files
2. Tokenizer - Break text into searchable tokens
3. InvertedIndex - Map words to documents
4. Scorer - Calculate relevance scores
5. QueryParser - Parse search queries
6. ResultRanker - Order results by score

Synchronizations:
- FileScanner → Tokenizer → InvertedIndex (pipeline)
- QueryParser → InvertedIndex → Scorer → ResultRanker (query flow)
```

### Detailed Breakdown

#### 1. FileScanner Concept
```
PURPOSE: Find and read text files from directory

STATE:
{
  "_watch_paths": List[str],
  "_file_index": Dict[str, FileMetadata]
}

ACTIONS:
- scan_directory(path)
- get_file_content(file_id)
- watch_for_changes()

SYNCHRONIZATIONS:
Triggers:
- file_found → Tokenizer.process
- file_deleted → InvertedIndex.remove
```

#### 2. Tokenizer Concept
```
PURPOSE: Break text into searchable tokens

STATE:
{
  "_stopwords": Set[str],
  "_stemmer": Stemmer
}

ACTIONS:
- tokenize(text)
- normalize(token)
- filter_stopwords(tokens)

SYNCHRONIZATIONS:
Listens To:
- FileScanner.file_found → tokenize content
```

#### 3. InvertedIndex Concept
```
PURPOSE: Map words to document IDs

STATE:
{
  "_index": Dict[str, Set[str]],  # word → doc_ids
  "_doc_metadata": Dict[str, dict]
}

ACTIONS:
- add_document(doc_id, tokens)
- remove_document(doc_id)
- search(word)
- search_phrase(words)

SYNCHRONIZATIONS:
Listens To:
- Tokenizer.processed → build index
```

#### 4. QueryParser Concept
```
PURPOSE: Parse search queries (AND/OR/phrase)

STATE:
{
  "_operators": Set[str],
  "_quote_mode": bool
}

ACTIONS:
- parse(query_string)
- extract_terms()
- extract_operators()

SYNCHRONIZATIONS:
Independent - just parses, doesn't execute
```

### Why Algorithm-Centric Projects Need ConceptGarden

❌ **Common mistake**: Put everything in one big class
```python
class SearchEngine:  # God class - does everything!
    def scan_files(self):
    def tokenize(self):
    def build_index(self):
    def search(self):
    def rank(self):
```

✅ **ConceptGarden approach**: Each algorithm is a concept
```python
# Each is independent, testable, reusable
FileScanner - scan logic only
Tokenizer - tokenization only
InvertedIndex - indexing only
QueryParser - parsing only
Scorer - scoring only
```

### AI Collaboration Strategy

```
Phase 1: Pipeline Design
"Search engine을 pipeline으로 설계해.
FileScanner → Tokenizer → InvertedIndex"

Phase 2: Implement Each Stage
"FileScanner SPEC + 구현 (독립적으로)"
"Tokenizer SPEC + 구현 (FileScanner 모름)"
"InvertedIndex SPEC + 구현 (Tokenizer 모름)"

Phase 3: Connect Pipeline
"FileScanner가 파일 찾으면 Tokenizer 호출하는 sync"
"Tokenizer 완료하면 InvertedIndex 업데이트하는 sync"

Phase 4: Add Query Flow
"QueryParser → InvertedIndex 연결"
"Scorer concept 추가해서 결과 랭킹"
```

---

## Complexity Matrix by Project Type

| Aspect | CRUD App | API Aggregator | Search Engine |
|--------|----------|----------------|---------------|
| **Concept Count** | 4-8 | 5-10 | 6-12 |
| **Sync Complexity** | Low | Medium | High |
| **Algorithm Focus** | Low | Low | High |
| **External Deps** | DB only | Multiple APIs | File system |
| **State Management** | Complex | Simple | Medium |
| **AI Difficulty** | Easy | Medium | Hard |

### Recommended Approach by Type

#### CRUD Apps (Easy)
- Start with 3-5 core concepts
- Focus on data model purity
- Simple cascade synchronizations
- High test coverage on business logic

#### API Aggregators (Medium)
- Use Provider pattern
- Add cache/retry as cross-cutting concerns
- Normalize early in pipeline
- Test with mock APIs

#### Algorithm-Heavy (Hard)
- Design pipeline flow first
- Each algorithm step = concept
- Test each stage independently
- Compose through synchronizations

---

## AI Coding Assistant Performance by Project Type

Based on real-world testing:

### CRUD Apps
**Best AI Performance**: GPT-4, Claude Sonnet
- Clear data models
- Well-defined CRUD patterns
- Easy to maintain context

### API Aggregators
**Best AI Performance**: Claude (API understanding), GPT-4
- Needs good API spec comprehension
- Error handling complexity
- Async/parallel logic

### Algorithm-Heavy
**Best AI Performance**: Claude (reasoning), GPT-4 (implementation)
- Requires algorithmic thinking
- Complex data structure design
- Logic composition ability

---

## Language/Platform Impact on AI Performance

사용자 질문: "언어나 웹/CLI/desktop이 AI 차이에 영향?"

### Answer: YES, significantly!

#### Language Impact

**Python** (AI performs best)
- Simple syntax
- Less boilerplate
- Clear patterns
- Most training data

**JavaScript/TypeScript** (AI performs well)
- Familiar syntax
- Rich ecosystem
- Some async complexity

**Rust/Go** (AI struggles more)
- Strict type systems
- Memory management
- Less training data
- Ownership concepts

#### Platform Impact

**CLI** (AI performs best)
- Simple I/O
- Clear flow
- Easy testing
- Minimal UI concerns

**Web** (AI performs medium)
- Frontend + Backend split
- State management complexity
- Routing/navigation
- CSS/styling challenges

**Desktop** (AI struggles most)
- Platform-specific APIs
- Complex UI frameworks
- Event handling
- Threading issues

### Recommendation for AI Testing

```
Easiest to Hardest for AI:

1. Python CLI (CRUD)          ⭐⭐⭐⭐⭐ Easy
2. Python Web (FastAPI)       ⭐⭐⭐⭐ Medium-Easy
3. JavaScript CLI             ⭐⭐⭐⭐ Medium-Easy
4. TypeScript Web (React)     ⭐⭐⭐ Medium
5. Python Desktop (Tkinter)   ⭐⭐ Medium-Hard
6. Rust CLI                   ⭐⭐ Medium-Hard
7. Go Web Service             ⭐⭐ Medium-Hard
8. C++ Desktop                ⭐ Hard
```

---

## ConceptGarden Advantage by Platform

### Why ConceptGarden Helps More in Complex Platforms

**Desktop Apps** (Highest benefit)
- UI concepts separate from logic
- Event handling isolated
- Platform-specific code contained

**Web Apps** (High benefit)
- Frontend/Backend as separate concepts
- API layer explicit
- State management clear

**CLI** (Medium benefit)
- Already simple
- But still helps with testing
- Clear separation of concerns

### Example: Todo App Across Platforms

#### CLI Version (Simple)
```
Concepts: TodoItem, Storage, CLI_Interface
Syncs: 2-3
```

#### Web Version (Medium)
```
Concepts: TodoItem, Storage, API, Frontend_State, Authentication
Syncs: 5-7
```

#### Desktop Version (Complex)
```
Concepts: TodoItem, Storage, UI_Window, Event_Handler, 
          Settings, Notifications, System_Tray
Syncs: 10-15
```

ConceptGarden의 **명확한 분리**가 복잡할수록 더 빛난다!

---

## Key Takeaway

**Project Type × Language × Platform = AI Performance**

ConceptGarden은 이 모든 조합에서:
1. **명확한 구조** 제공
2. **AI 컨텍스트** 관리
3. **독립적 구현** 가능
4. **테스트 용이성** 증가

특히 **복잡한 프로젝트**일수록 ConceptGarden의 가치가 높다!
