# ADR 0001: 헥사고날 + Functional Core / Imperative Shell

- 상태: 채택
- 일자: 2026-06-21
- 관련: `요구사항_정의서.md` (§6 아키텍처, OQ-1~OQ-10)

## 맥락
외부 연동(LLM Provider, 큐, 저장소, 프로토콜)이 많고, 코드를 정독하지 않고 테스트로 리뷰
가능해야 하며, 여러 Provider를 교체할 수 있어야 한다.

## 결정
- 거시 구조: **Hexagonal(Ports & Adapters)**. 미시 원칙: **Functional Core / Imperative Shell**.
- `core/`=FP(순수), `adapters/`=OOP(SOLID), `application/`=유스케이스 조율.
- 의존성 방향 `core ← application ← adapters`. 코어는 어댑터를 import하지 않는다.
- Provider는 자체 `LLMProvider` 포트 + **LiteLLM 어댑터(기본, Gateway 경유)**, 네이티브 SDK는 선택.
- 큐는 선택(P2). 기본 실행은 단일 프로세스 async + tenacity. 대용량은 Batch API/분산 프레임워크.

## 결과
- 장점: 교체성·테스트 용이성, 코어 순수성 → 결정론적 테스트.
- 비용: 포트/어댑터 보일러플레이트. (재사용성으로 상쇄)
