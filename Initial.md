# Context Engineering 템플릿 테스트 프로그램 가이드

## 개요

Context Engineering 템플릿이 제대로 적용되었는지 확인하기 위한 테스트 프로그램 예시들입니다.
각 예시는 난이도별로 구성되어 있으며, 핵심 원칙들이 올바르게 구현되었는지 검증할 수 있습니다.

---

## 검증 기준 (Validation Criteria)

Context Engineering 템플릿이 제대로 적용되었는지 확인하는 핵심 기준:

### 1. Concept 독립성
- [ ] 다른 concept를 import하지 않음
- [ ] 외부 의존성 없이 단독 테스트 가능
- [ ] 재사용 가능한 단위로 분리

### 2. State 캡슐화
- [ ] 모든 state 변수가 `_` prefix로 private
- [ ] 모든 메서드가 `copy.deepcopy()` 반환
- [ ] 외부에서 직접 state 수정 불가

### 3. Single Purpose
- [ ] PURPOSE가 한 문장으로 명확히 정의
- [ ] Operational Principle이 구체적 시나리오로 서술
- [ ] "and also..." 없이 단일 책임

### 4. Additive Programming
- [ ] 기존 코드 수정 없이 기능 추가
- [ ] 새 함수/클래스로 확장
- [ ] Checkpoint 기반 안전한 변경

### 5. Synchronization
- [ ] concept 간 상호작용이 `/synchronizations`에 명시
- [ ] 암묵적 의존성 없음
- [ ] Event-driven 통신

### 6. Test Coverage
- [ ] Operational Principle 테스트 존재
- [ ] Pre-condition 테스트 존재
- [ ] Invariant 테스트 존재
- [ ] 90% 이상 커버리지

---

## 테스트 프로그램 예시

### Level 1: 초급 (Beginner) - 단일 Concept

#### 1-1. Counter 앱
```
Concepts: Counter
Synchronizations: 없음
예상 소요 시간: 30분
```

**PURPOSE**: 숫자를 증가/감소시키며 추적하는 것

**Operational Principle**:
```
사용자가 카운터를 생성한다.
'증가' 버튼을 누르면 값이 1 올라간다.
'감소' 버튼을 누르면 값이 1 내려간다.
값은 0 미만으로 내려갈 수 없다.
```

**검증 포인트**:
- State 캡슐화가 제대로 되었는지
- Pre-condition (0 미만 방지) 처리
- Deep copy 반환

---

#### 1-2. Note 앱
```
Concepts: Note
Synchronizations: 없음
예상 소요 시간: 45분
```

**PURPOSE**: 텍스트 노트를 생성하고 관리하는 것

**Operational Principle**:
```
사용자가 새 노트를 작성한다.
노트에 제목과 내용을 입력한다.
노트를 저장하면 목록에 나타난다.
노트를 수정하거나 삭제할 수 있다.
```

**검증 포인트**:
- CRUD 작업의 독립성
- 빈 텍스트 검증 (Pre-condition)
- ID 유일성 (Invariant)

---

### Level 2: 중급 (Intermediate) - 다중 Concept + Synchronization

#### 2-1. TodoList with Categories
```
Concepts: TodoItem, Category
Synchronizations: category_todo_sync
예상 소요 시간: 2시간
```

**Concepts**:

| Concept | PURPOSE |
|---------|---------|
| TodoItem | 개별 할 일 항목을 관리 |
| Category | 할 일을 분류하는 카테고리 관리 |

**Synchronizations**:
```python
# Category 삭제 시 해당 카테고리의 todo에서 category_id 제거
category_todo_sync: Category.delete() → TodoItem.remove_category()
```

**검증 포인트**:
- TodoItem이 Category를 import하지 않음
- Synchronization이 명시적으로 정의됨
- 각 concept이 독립적으로 테스트 가능

---

#### 2-2. 도서관 관리 시스템 (Library System)
```
Concepts: Book, Member, Loan
Synchronizations: member_loan_sync, book_loan_sync
예상 소요 시간: 3시간
```

**Concepts**:

| Concept | PURPOSE |
|---------|---------|
| Book | 도서 정보를 관리 |
| Member | 도서관 회원을 관리 |
| Loan | 도서 대출 기록을 관리 |

**Synchronizations**:
```python
# 회원 삭제 시 대출 기록 처리
member_loan_sync: Member.delete() → Loan.return_all_by_member()

# 도서 삭제 시 대출 기록 처리
book_loan_sync: Book.delete() → Loan.cancel_by_book()
```

**검증 포인트**:
- Loan이 Book, Member를 직접 참조하지 않음 (ID만 저장)
- 대출 가능 여부 검증 (Pre-condition)
- 동시 대출 방지 (Invariant)

---

### Level 3: 고급 (Advanced) - 복잡한 도메인

#### 3-1. 블로그 플랫폼 (Blog Platform)
```
Concepts: User, Post, Comment, Tag, Like
Synchronizations: 5개
예상 소요 시간: 1일
```

**Concepts**:

| Concept | PURPOSE |
|---------|---------|
| User | 사용자 계정을 관리 |
| Post | 블로그 포스트를 관리 |
| Comment | 포스트에 대한 댓글을 관리 |
| Tag | 포스트를 분류하는 태그 관리 |
| Like | 콘텐츠에 대한 좋아요를 추적 |

**Synchronizations**:
```python
user_post_sync: User.delete() → Post.delete_by_author()
user_comment_sync: User.delete() → Comment.delete_by_author()
user_like_sync: User.delete() → Like.delete_by_user()
post_comment_sync: Post.delete() → Comment.delete_by_post()
post_like_sync: Post.delete() → Like.delete_by_target('post')
```

**검증 포인트**:
- 5개 concept이 모두 독립적
- Cascade 삭제가 synchronization으로 처리됨
- Like concept의 범용성 (Post, Comment 모두 대상 가능)
- Additive: Tag 추가 시 기존 코드 수정 없음

---

#### 3-2. 전자상거래 플랫폼 (E-commerce)
```
Concepts: Product, Cart, Order, Payment, Inventory
Synchronizations: 6개
예상 소요 시간: 2일
```

**Concepts**:

| Concept | PURPOSE |
|---------|---------|
| Product | 상품 정보를 관리 |
| Cart | 장바구니 항목을 관리 |
| Order | 주문을 생성하고 추적 |
| Payment | 결제 처리를 관리 |
| Inventory | 재고 수량을 추적 |

**Synchronizations**:
```python
product_cart_sync: Product.delete() → Cart.remove_product()
cart_order_sync: Order.create() → Cart.clear()
order_payment_sync: Payment.complete() → Order.confirm()
order_inventory_sync: Order.create() → Inventory.reserve()
payment_inventory_sync: Payment.fail() → Inventory.release()
product_inventory_sync: Product.delete() → Inventory.delete()
```

**검증 포인트**:
- 복잡한 비즈니스 로직이 synchronization으로 명확히 표현됨
- 재고 관리의 원자성 (reserve/release)
- 결제 실패 시 롤백 처리
- State machine 패턴 (Order status)

---

#### 3-3. SNS 플랫폼 (Social Network)
```
Concepts: User, Profile, Post, Follow, Feed, Notification
Synchronizations: 8개
예상 소요 시간: 3일
```

**Concepts**:

| Concept | PURPOSE |
|---------|---------|
| User | 사용자 인증을 관리 |
| Profile | 사용자 프로필 정보를 관리 |
| Post | 소셜 포스트를 관리 |
| Follow | 사용자 간 팔로우 관계를 관리 |
| Feed | 사용자별 피드를 구성 |
| Notification | 알림을 생성하고 전달 |

**검증 포인트**:
- 팔로우 관계의 양방향성 처리
- Feed 업데이트의 효율성
- Notification의 범용 이벤트 처리
- 대규모 데이터에서의 성능 고려

---

## 테스트 진행 가이드

### Step 1: Concept Specification 작성
1. `templates/SPEC_TEMPLATE.md` 복사
2. PURPOSE 한 문장으로 작성
3. Operational Principle 시나리오 작성
4. STATE 정의 (private 변수)
5. ACTIONS 정의 (pre/post-condition)

### Step 2: 구현
1. Concept 클래스 생성
2. 모든 state를 `_` prefix로 정의
3. 모든 메서드에서 `copy.deepcopy()` 반환
4. 다른 concept import 금지

### Step 3: 테스트 작성
```python
class TestOperationalPrinciple:
    """Operational Principle 테스트 - 절대 변경 안됨"""

class TestPreconditions:
    """Pre-condition 위반 시 실패 테스트"""

class TestInvariants:
    """State invariant 유지 테스트"""

class TestEncapsulation:
    """Deep copy 반환 테스트"""
```

### Step 4: Synchronization 구현
1. `/synchronizations` 디렉토리에 파일 생성
2. Event handler 함수 작성
3. Concept에서 직접 호출하지 않음

### Step 5: 검증
```bash
# 테스트 실행
pytest --cov=concepts --cov-report=html

# 커버리지 확인 (90% 이상)
# Independence 확인 (import 검사)
grep -r "from concepts" concepts/
```

---

## 추천 학습 순서

| 순서 | 프로그램 | 학습 목표 |
|------|----------|-----------|
| 1 | Counter | State 캡슐화, Deep copy |
| 2 | Note | CRUD, Pre-condition |
| 3 | TodoList + Category | Synchronization 기초 |
| 4 | Library System | 복수 Synchronization |
| 5 | Blog Platform | 복잡한 도메인 모델링 |
| 6 | E-commerce | 비즈니스 로직 분리 |
| 7 | SNS Platform | 대규모 시스템 설계 |

---

## 성공 지표

### Concept당 체크리스트

```markdown
- [ ] PURPOSE가 한 문장으로 명확함
- [ ] Operational Principle이 구체적 시나리오로 작성됨
- [ ] 다른 concept를 import하지 않음
- [ ] 모든 state가 `_` prefix
- [ ] 모든 메서드가 deep copy 반환
- [ ] Pre/Post-condition이 문서화됨
- [ ] 테스트 커버리지 90% 이상
- [ ] Operational Principle 테스트 존재
```

### 프로젝트 전체 체크리스트

```markdown
- [ ] Concept 순수성: 95% 이상이 single purpose
- [ ] Independence: 100% cross-import 없음
- [ ] Synchronization: 모든 상호작용이 명시적
- [ ] Test coverage: 평균 90% 이상
- [ ] Additive: 기능 추가 시 기존 코드 수정 없음
```

---

## 다음 단계

1. **Counter 앱부터 시작** - 가장 단순한 예제로 기본 원칙 학습
2. **TodoList + Category로 확장** - Synchronization 패턴 학습
3. **실제 프로젝트에 적용** - 자신의 도메인에 맞는 concept 설계

---

**Template Version**: 1.0
**Created**: 2025-11-23
