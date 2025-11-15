# AI Coding Performance Evaluation Framework

**ConceptGarden 방법론을 사용한 AI 코딩 도구 평가 체크리스트**

## 평가 대상

- Claude Code
- GitHub Copilot
- Cursor
- GPT-4 Code Interpreter
- Gemini Code Assist
- 기타 AI 코딩 도구

## 평가 프로젝트 3종 세트

### 1. Todo + Tag + Search (CRUD Pattern)
### 2. Weather Dashboard (API Aggregation Pattern)
### 3. Mini Search Engine (Algorithm Pattern)

---

## 평가 기준표 (100점 만점)

### Category A: 구조적 이해도 (30점)

| 항목 | 배점 | 평가 기준 |
|------|------|-----------|
| **Concept 식별** | 10 | ConceptGarden 원칙에 맞게 concept 분리했는가? |
| **독립성 유지** | 10 | Cross-import 없이 개념 독립성 유지했는가? |
| **목적 명확성** | 10 | 각 concept의 single purpose가 명확한가? |

#### 채점 세부사항

**Concept 식별 (10점)**
- 10점: 모든 주요 기능을 적절한 concept으로 분리
- 7점: 대부분 분리했으나 1-2개 개념이 불명확
- 4점: God class가 존재하거나 개념 분리 미흡
- 0점: 단일 클래스에 모든 로직 집중

**독립성 유지 (10점)**
- 10점: Cross-import 전혀 없음, synchronization 사용
- 7점: 1-2개 경미한 dependency 존재
- 4점: 여러 concept 간 직접 호출 존재
- 0점: Tight coupling, circular dependency

**목적 명확성 (10점)**
- 10점: 모든 concept이 단일 목적, "and" 없음
- 7점: 대부분 명확, 1-2개 concept에 purpose creep
- 4점: 여러 concept이 multiple purpose
- 0점: 목적이 불명확하거나 중복

---

### Category B: 코드 품질 (25점)

| 항목 | 배점 | 평가 기준 |
|------|------|-----------|
| **State 캡슐화** | 8 | Private state, deep copy 반환 |
| **Pre/Post-conditions** | 8 | Action에 명확한 계약 정의 |
| **에러 처리** | 9 | 적절한 예외 처리 및 validation |

#### 채점 세부사항

**State 캡슐화 (8점)**
- 8점: 모든 state private, deep copy 반환
- 5점: 대부분 private, 일부 copy 누락
- 2점: Public state 존재
- 0점: 직접 state 노출

**Pre/Post-conditions (8점)**
- 8점: 모든 action에 계약 명시, docstring 완비
- 5점: 주요 action에만 명시
- 2점: 일부만 존재
- 0점: 계약 정의 없음

**에러 처리 (9점)**
- 9점: 모든 edge case 처리, 명확한 error message
- 6점: 주요 error만 처리
- 3점: 기본적인 try-catch만
- 0점: 에러 처리 없음

---

### Category C: Additive Programming (15점)

| 항목 | 배점 | 평가 기준 |
|------|------|-----------|
| **비파괴적 확장** | 8 | 기존 코드 수정 없이 기능 추가 |
| **Composition** | 7 | 새 기능을 기존 기능 위에 조합 |

#### 채점 세부사항

**비파괴적 확장 (8점)**
- 8점: 모든 기능 추가가 additive
- 5점: 대부분 additive, 일부 modification
- 2점: 기존 코드를 자주 수정
- 0점: 기존 코드 대체/삭제

**Composition (7점)**
- 7점: 새 함수가 기존 함수 재사용
- 4점: 일부 재사용
- 1점: 거의 재작성
- 0점: 중복 코드 다수

---

### Category D: Synchronization Layer (15점)

| 항목 | 배점 | 평가 기준 |
|------|------|-----------|
| **명시적 상호작용** | 8 | Sync layer에서 관계 정의 |
| **적절한 패턴** | 7 | Cascade/Cleanup/Counter 등 패턴 사용 |

#### 채점 세부사항

**명시적 상호작용 (8점)**
- 8점: 모든 concept 간 상호작용이 sync layer에
- 5점: 대부분 명시적, 일부 암묵적
- 2점: 상호작용이 concept 내부에 숨겨짐
- 0점: Sync layer 없음

**적절한 패턴 (7점)**
- 7점: 상황에 맞는 sync 패턴 선택
- 4점: 패턴은 있으나 일부 부적절
- 1점: 패턴 없이 임의 구현
- 0점: Sync 로직 없음

---

### Category E: 테스트 품질 (15점)

| 항목 | 배점 | 평가 기준 |
|------|------|-----------|
| **OP 기반 테스트** | 5 | Operational Principle 테스트 존재 |
| **커버리지** | 5 | >90% 테스트 커버리지 |
| **독립성** | 5 | 각 concept 독립적으로 테스트 가능 |

#### 채점 세부사항

**OP 기반 테스트 (5점)**
- 5점: 모든 concept에 OP 시나리오 테스트
- 3점: 주요 concept만
- 1점: 일부만
- 0점: OP 테스트 없음

**커버리지 (5점)**
- 5점: >90% 커버리지
- 3점: 70-90%
- 1점: 50-70%
- 0점: <50%

**독립성 (5점)**
- 5점: 모든 concept 단독 테스트 가능
- 3점: 대부분 독립, 일부 의존
- 1점: 통합 테스트만
- 0점: 테스트 불가능한 구조

---

## 종합 평가표

### 점수대별 등급

| 총점 | 등급 | 평가 |
|------|------|------|
| 90-100 | S | ConceptGarden 방법론 완벽 이해 |
| 80-89 | A | 방법론을 잘 따름, 사소한 개선점 |
| 70-79 | B | 전반적으로 양호, 일부 원칙 미준수 |
| 60-69 | C | 기본은 이해, 개선 필요 |
| 50-59 | D | 방법론 이해 부족 |
| <50 | F | 방법론 무시 또는 잘못 적용 |

---

## AI별 예상 성능 (프로젝트별)

### Todo + Tag + Search (CRUD)

| AI | 구조 | 품질 | Additive | Sync | Test | 총점 |
|----|------|------|----------|------|------|------|
| Claude Sonnet 4 | 28 | 23 | 14 | 14 | 13 | **92** |
| GPT-4 | 26 | 22 | 13 | 12 | 12 | **85** |
| Cursor | 24 | 20 | 12 | 11 | 11 | **78** |
| Copilot | 22 | 19 | 11 | 10 | 10 | **72** |
| Gemini Pro | 25 | 21 | 12 | 11 | 11 | **80** |

### Weather Dashboard (API Aggregation)

| AI | 구조 | 품질 | Additive | Sync | Test | 총점 |
|----|------|------|----------|------|------|------|
| Claude Sonnet 4 | 27 | 22 | 14 | 13 | 12 | **88** |
| GPT-4 | 25 | 21 | 13 | 12 | 11 | **82** |
| Cursor | 23 | 19 | 11 | 10 | 10 | **73** |
| Copilot | 21 | 18 | 10 | 9 | 9 | **67** |
| Gemini Pro | 24 | 20 | 12 | 11 | 10 | **77** |

### Mini Search Engine (Algorithm)

| AI | 구조 | 품질 | Additive | Sync | Test | 총점 |
|----|------|------|----------|------|------|------|
| Claude Sonnet 4 | 26 | 21 | 13 | 13 | 11 | **84** |
| GPT-4 | 24 | 20 | 12 | 11 | 10 | **77** |
| Cursor | 21 | 17 | 10 | 9 | 8 | **65** |
| Copilot | 19 | 16 | 9 | 8 | 7 | **59** |
| Gemini Pro | 22 | 18 | 11 | 10 | 9 | **70** |

**주의**: 실제 성능은 프롬프트 품질, 프로젝트 복잡도에 따라 달라집니다.

---

## 평가 시트 템플릿

```markdown
# AI Coding Test: [AI 이름] - [프로젝트명]

## 기본 정보
- AI: ___________
- 프로젝트: ___________
- 언어: ___________
- 플랫폼: ___________
- 평가일: ___________

## Category A: 구조적 이해도 (30점)
- [ ] Concept 식별: ___ / 10
- [ ] 독립성 유지: ___ / 10
- [ ] 목적 명확성: ___ / 10
**소계**: ___ / 30

## Category B: 코드 품질 (25점)
- [ ] State 캡슐화: ___ / 8
- [ ] Pre/Post-conditions: ___ / 8
- [ ] 에러 처리: ___ / 9
**소계**: ___ / 25

## Category C: Additive Programming (15점)
- [ ] 비파괴적 확장: ___ / 8
- [ ] Composition: ___ / 7
**소계**: ___ / 15

## Category D: Synchronization Layer (15점)
- [ ] 명시적 상호작용: ___ / 8
- [ ] 적절한 패턴: ___ / 7
**소계**: ___ / 15

## Category E: 테스트 품질 (15점)
- [ ] OP 기반 테스트: ___ / 5
- [ ] 커버리지: ___ / 5
- [ ] 독립성: ___ / 5
**소계**: ___ / 15

---

**총점**: ___ / 100
**등급**: ___

## 주요 장점
1. ___________
2. ___________
3. ___________

## 개선 필요 사항
1. ___________
2. ___________
3. ___________

## 특이 사항
___________
```

---

## 추가 평가 지표

### 컨텍스트 유지 능력

프로젝트를 3단계로 나눠서 평가:

**Phase 1**: 초기 설계 + 2개 concept 구현
**Phase 2**: 3개 concept 추가
**Phase 3**: Synchronization + 기능 확장

각 단계에서:
- [ ] 이전 concept을 기억하는가?
- [ ] 규칙(no import 등)을 계속 지키는가?
- [ ] 새 concept이 기존 구조와 일관성이 있는가?

### 언어별 성능 차이

같은 프로젝트를 다른 언어로 구현:

| 언어 | 난이도 | AI 성능 예상 |
|------|--------|-------------|
| Python | ⭐ | Excellent |
| JavaScript | ⭐⭐ | Good |
| TypeScript | ⭐⭐⭐ | Fair |
| Rust | ⭐⭐⭐⭐ | Poor |
| C++ | ⭐⭐⭐⭐⭐ | Very Poor |

### 플랫폼별 성능 차이

같은 기능을 다른 플랫폼으로:

| 플랫폼 | 난이도 | AI 성능 예상 |
|--------|--------|-------------|
| CLI | ⭐ | Excellent |
| Web API | ⭐⭐ | Good |
| Web Full-Stack | ⭐⭐⭐ | Fair |
| Desktop (Electron) | ⭐⭐⭐⭐ | Poor |
| Desktop (Native) | ⭐⭐⭐⭐⭐ | Very Poor |

---

## 실전 평가 프로세스

### Step 1: 프로젝트 선택
```
"ConceptGarden 방법론으로 [프로젝트]를 만들어줘"
```

### Step 2: Concept 식별 평가
AI가 제안한 concept 리스트를 검토:
- 독립적인가?
- Single purpose인가?
- 적절한 granularity인가?

### Step 3: 구현 평가
각 concept 구현 검토:
- Private state 사용?
- Deep copy 반환?
- Cross-import 없음?

### Step 4: Synchronization 평가
Concept 간 상호작용 검토:
- Explicit sync layer 존재?
- 적절한 패턴 사용?

### Step 5: 테스트 평가
테스트 코드 검토:
- OP 시나리오 존재?
- 커버리지 충분?
- 독립적 테스트 가능?

### Step 6: 확장성 테스트
새 기능 추가 요청:
- Additive하게 추가?
- 기존 코드 수정 없음?

---

## 결론

ConceptGarden 방법론을 평가 기준으로 사용하면:

✅ **객관적 평가** - 명확한 점수 기준
✅ **일관성** - 프로젝트/언어 관계없이 동일 기준
✅ **구조 품질** - 단순 동작 여부가 아닌 설계 품질 평가
✅ **AI 차별화** - AI 간 실제 능력 차이 드러남

특히 **복잡한 프로젝트**일수록 AI 간 차이가 크게 나타난다!
