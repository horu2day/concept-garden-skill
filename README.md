# ConceptGarden Skill for Claude Code

**공식 ConceptGarden 방법론을 Claude Code에서 사용하기 위한 스킬**

## 📦 설치 방법

### 방법 1: 직접 설치 (추천)

```bash
# Claude Code 스킬 디렉토리에 복사
cp -r concept-garden-skill ~/.claude/skills/

# 또는 특정 이름으로 설치
cp -r concept-garden-skill ~/.claude/skills/concept-garden
```

### 방법 2: 심볼릭 링크

```bash
# 개발 중인 스킬을 연결 (수정사항 즉시 반영)
ln -s $(pwd)/concept-garden-skill ~/.claude/skills/concept-garden
```

## ✅ 설치 확인

Claude Code를 실행하고 물어보세요:

```
"ConceptGarden 방법론을 사용해서 블로그 시스템을 만들고 싶어"
```

Claude가 이 스킬을 자동으로 로드하고 방법론에 따라 안내할 것입니다.

## 📚 포함된 내용

```
concept-garden-skill/
├── SKILL.md                          # 핵심 스킬 가이드
├── README.md                         # 설치 및 사용법
├── templates/
│   └── SPEC_TEMPLATE.md              # Concept 명세 템플릿
├── resources/                        # 원본 방법론 문서들
│   ├── 00-START-HERE.md
│   ├── 01-Methodology-Overview.md
│   ├── 02-Concept-Design-Guide.md
│   ├── 03-Additive-Programming.md
│   ├── 04-Synchronization-Layer.md
│   ├── Project-Type-Patterns.md     # ⭐ 실전 프로젝트 패턴
│   ├── AI-Performance-Evaluation.md # ⭐ AI 성능 평가 프레임워크
│   ├── QUICKSTART.md
│   ├── README.md
│   └── SPEC_TEMPLATE.md
└── examples/
    └── TodoItem-example.md           # 완전한 예제
```

## 🚀 빠른 시작

### 1. 새 프로젝트 시작

```bash
# 프로젝트 구조 생성
mkdir my-project
cd my-project
mkdir -p concepts synchronizations tests
```

### 2. Claude Code에서 물어보기

```
"ConceptGarden 방법론으로 TodoList 앱을 만들고 싶어.
먼저 필요한 concepts를 식별해줘."
```

### 3. Concept 설계

```
"TodoItem concept의 SPEC.md를 작성해줘.
PURPOSE: 개인 할일 작업을 관리
SPEC_TEMPLATE.md를 사용해서."
```

### 4. 구현

```
"TodoItem SPEC.md를 기반으로 todoitem.py를 구현해줘.
규칙:
- Private state (_prefix)
- Deep copy 반환
- Pre/Post-conditions
- No imports of other concepts"
```

### 5. 테스트

```
"TodoItem의 test_todoitem.py를 작성해줘.
Operational Principle 테스트를 포함해서."
```

## 📖 핵심 규칙 (ABSOLUTE RULES)

### ❌ 절대 하지 말 것

1. **다른 concept import 금지**
   ```python
   from concepts.user import User  # NEVER!
   ```

2. **Public state 금지**
   ```python
   self.data = {}  # WRONG - use self._data
   ```

3. **내부 상태 직접 반환 금지**
   ```python
   return self._todos[id]  # WRONG - use deepcopy
   ```

4. **기존 코드 수정 금지**
   ```python
   def existing_func():
       # 이 코드 변경 금지 - 새 함수 추가!
   ```

5. **Multiple purpose 금지**
   ```python
   PURPOSE: Manage users and posts  # WRONG - split!
   ```

### ✅ 반드시 할 것

1. **Deep copy 반환**
   ```python
   return copy.deepcopy(self._data)
   ```

2. **Private state**
   ```python
   self._todos = {}  # Always _prefix
   ```

3. **Single purpose**
   ```python
   PURPOSE: Represent individual todo tasks  # One thing!
   ```

4. **Pre/Post-conditions 명시**
   ```python
   def action(self):
       """
       Pre-conditions: what must be true
       Post-conditions: what will be true
       """
   ```

5. **Synchronization으로 연결**
   ```python
   # synchronizations/user_todo_sync.py
   user.on_delete(lambda e: todo.delete_by_user(e['user_id']))
   ```

## 💡 사용 예제

### Concept 식별
```
Q: "블로그 시스템에 필요한 concepts를 식별해줘"

A: ConceptGarden 방법론에 따라 다음 concepts를 제안합니다:
   1. User - 사용자 계정 관리
   2. Post - 블로그 글 표현
   3. Comment - 댓글 기능
   4. Tag - 글 분류
   5. Like - 좋아요 추적
```

### 프로젝트 타입별 접근법 ⭐

**CRUD 프로젝트** (Todo, Blog)
```
Q: "Todo + Tag + Search 앱을 ConceptGarden으로 만들어줘"

A: [4-8 concepts 식별]
   - TodoItem, Tag, Search, Storage
   - resources/Project-Type-Patterns.md#Pattern-1 참고
```

**API Aggregation** (Dashboard)
```
Q: "Weather + News 대시보드를 만들고 싶어"

A: [Provider 패턴 사용]
   - WeatherProvider, NewsProvider, Cache, DataNormalizer
   - resources/Project-Type-Patterns.md#Pattern-2 참고
```

**Algorithm-Centric** (Search Engine)
```
Q: "Mini 검색엔진을 만들어줘"

A: [Pipeline 구조]
   - FileScanner → Tokenizer → InvertedIndex → Scorer
   - resources/Project-Type-Patterns.md#Pattern-3 참고
```

### SPEC.md 작성
```
Q: "Post concept의 SPEC.md를 작성해줘"

A: [SPEC_TEMPLATE.md 기반으로 작성]
   - PURPOSE: 블로그 게시글을 표현하고 관리
   - OPERATIONAL PRINCIPLE: 사용자가 글 작성 -> 발행 -> 수정/삭제
   - STATE: _posts, _next_id
   - ACTIONS: create_post(), publish_post(), delete_post()
```

### Additive Feature 추가
```
Q: "Post에 draft/publish 기능을 추가하고 싶은데 기존 코드를 안 바꾸고 싶어"

A: Additive Programming 방식으로:
   1. 기존 create_post()는 그대로 유지
   2. 새 함수 create_draft_post() 추가
   3. 새 함수 publish_draft() 추가
   기존 코드는 절대 수정하지 않음!
```

## 🎯 프로젝트 구조

```
my-project/
├── ARCHITECTURE.md              # Concept 카탈로그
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

## 📊 체크리스트

### Concept 완성 체크리스트

- [ ] PURPOSE 한 문장으로 명확히 작성
- [ ] OPERATIONAL PRINCIPLE 구체적 시나리오
- [ ] 모든 state 변수가 _prefix로 private
- [ ] 다른 concept import 없음
- [ ] 모든 action에 pre/post-conditions
- [ ] Deep copy 반환 (copy.deepcopy)
- [ ] 테스트 커버리지 >90%
- [ ] SYNCHRONIZATIONS 문서화
- [ ] 이름이 명사 (동사 아님)

## 🔍 더 알아보기

### Progressive Disclosure

필요할 때 Claude에게 요청하세요:

```
"02-Concept-Design-Guide.md를 읽고 자세히 설명해줘"
"03-Additive-Programming.md의 패턴들을 보여줘"
"QUICKSTART.md를 따라 TodoList를 만들어줘"
"Project-Type-Patterns.md에서 API Aggregation 패턴 설명해줘"
```

### 주요 문서

**필수 읽기:**
- **00-START-HERE.md** - 학습 경로 안내
- **01-Methodology-Overview.md** - 전체 철학
- **02-Concept-Design-Guide.md** - 설계 방법
- **QUICKSTART.md** - 30분 튜토리얼

**실전 적용:**
- **Project-Type-Patterns.md** - ⭐ CRUD/API/Algorithm 프로젝트 패턴
- **AI-Performance-Evaluation.md** - ⭐ AI 도구 성능 평가 체크리스트
- **03-Additive-Programming.md** - 성장 기법
- **04-Synchronization-Layer.md** - 상호작용

**평가 및 벤치마킹:**
- **AI-Performance-Evaluation.md** - AI 코딩 도구 비교 프레임워크
  - 100점 만점 평가표
  - 프로젝트/언어/플랫폼별 성능 예측
  - 컨텍스트 유지 능력 테스트

## 🤝 AI 협업 팁

### 효과적인 프롬프트

```
✅ "ConceptGarden 방법론으로 [기능] 구현해줘"
✅ "SPEC_TEMPLATE.md 사용해서 [Concept] 설계해줘"
✅ "Additive 방식으로 [기능] 추가해줘"
✅ "Synchronization 패턴으로 [상호작용] 구현해줘"
```

### 피해야 할 프롬프트

```
❌ "User와 Post를 연결해줘" (직접 연결 금지)
❌ "이 코드 수정해줘" (additive로)
❌ "빠르게 만들어줘" (규칙 무시 가능)
```

## ⚡ 성능 지표

ConceptGarden 방법론 사용 시:
- **26-40% 빠른 기능 배포**
- **50-70% 통합 오류 감소**
- **3-5× 코드 재사용 증가**
- **90%+ 테스트 커버리지 유지**

### AI 코딩 도구 성능 비교 ⭐

**프로젝트 난이도별 AI 성능** (100점 만점)

| 프로젝트 타입 | Claude Sonnet 4 | GPT-4 | Cursor | Copilot |
|--------------|-----------------|-------|--------|---------|
| Todo + Search (CRUD) | 92 | 85 | 78 | 72 |
| API Aggregator | 88 | 82 | 73 | 67 |
| Search Engine | 84 | 77 | 65 | 59 |

**언어/플랫폼별 AI 난이도**

| 조합 | 난이도 | AI 성능 |
|------|--------|---------|
| Python CLI | ⭐ | Excellent |
| TypeScript Web | ⭐⭐⭐ | Good |
| Rust CLI | ⭐⭐⭐⭐ | Fair |
| Desktop Native | ⭐⭐⭐⭐⭐ | Poor |

**중요**: ConceptGarden은 복잡한 프로젝트일수록 AI 성능 향상에 더 큰 도움!

상세한 평가 기준은 `resources/AI-Performance-Evaluation.md` 참고

## 🆘 문제 해결

### "Concept가 다른 concept 데이터가 필요해요"

❌ Import하지 마세요
✅ ID만 저장하고 synchronization 사용

### "기존 코드를 수정해야 해요"

❌ 수정하지 마세요
✅ 새 함수를 추가해서 확장

### "Concept가 너무 많은 일을 해요"

❌ 그대로 두지 마세요
✅ 여러 concept로 분리

## 📝 라이선스

ConceptGarden 방법론과 이 스킬은 자유롭게 사용 가능합니다.

## 버전

- **Version**: 2.0.0
- **Based on**: nbright의 공식 ConceptGarden 방법론
- **Date**: 2025-11-15

---

**Happy Gardening! 🌱**

더 자세한 내용은 `resources/` 디렉토리의 문서들을 참고하세요.
