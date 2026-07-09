# 조사 노트: Loop Engineering (2026-07)

- 상태: 조사 완료, 적용 제안 포함 (결정 아님 — 채택 시 별도 ADR로)
- 관련: `AGENTS.md` §5(워크플로우)·§6(테스트 전략), `evals/run_offline_eval.py`

## 1. 정의

**Loop Engineering** = 에이전트에게 프롬프트를 손으로 입력하는 대신, **에이전트를
스스로 돌리는 루프(하네스)를 설계하는 것**. 프롬프트 엔지니어링의 다음 단계로
2026년 들어 널리 쓰이는 용어다.

기본 단위는 에이전트 루프다: LLM이 ① 컨텍스트 조립 → ② 추론·행동 선택 →
③ 도구 실행 → ④ 결과 관찰 → ⑤ 관찰을 다음 반복에 피드백, 종료 조건까지 반복.
"LLM 호출 → 도구 호출 있으면 실행 → 없으면 종료"라는 6줄 while 루프 추상화가
프레임워크 불문 살아남았다는 것이 요점.

## 2. 실현 방안

### 2.1 신뢰성 있는 루프의 구성 요소 (5+1)
1. 명확한 목표 + **테스트 가능한(binary pass/fail) 종료 조건**
2. 유용한 도구 집합
3. 컨텍스트 관리(토큰 오버플로우 방지)
4. **명시적 실패 탈출구**(max iterations, 무진전 반복 감지)
5. 진짜 적응을 만드는 에러 처리
6. (+) 메모리 — 세션 지속성·외부 메모리

### 2.2 4개의 중첩 루프 (LangChain 프레임)
| 루프 | 역할 |
|---|---|
| ① Agent Loop | 모델이 도구를 반복 호출해 일을 완수 |
| ② Verification Loop | grader가 루브릭으로 채점, 미달이면 피드백과 함께 재시도 |
| ③ Optimization Loop | trace 분석으로 하네스(프롬프트·도구·grader)를 개선 |
| ④ Hill-Climbing Loop | trace/eval 결과를 학습 신호로 모델 자체를 개선(RL) |

①~③은 "일"을, ④는 "개선"을 자동화한다.

### 2.3 내부 추론 패턴 (① 구현 선택지)
| 패턴 | 강점 | 감수할 실패모드 |
|---|---|---|
| ReAct | 단순·동적 작업에 적응적 | 근시안적 단일 스텝, 토큰 낭비 |
| Plan-and-Execute | 호출 수·비용↓, 장기 작업 정확도↑ | 도구 출력 전에 고정되는 취약한 계획 |
| ReWOO | 효율적 | 경직성 |
| Reflexion | 자기비평 기반 반복 개선 | 지연 |

## 3. 신뢰성 — 실패모드와 통제

대부분의 루프는 시시한 이유로 실패한다: 영원히 돌거나, 돈을 태우거나,
"다 됐다" 주장하며 쓰레기를 낸다.

- **무한 루프·비용 폭주**: pass/fail 지표가 없으면 정지점 계산 불가.
  에이전트는 일반 챗 대비 ~4배, 멀티에이전트는 ~15배 토큰 소비.
- **Loopmaxxing**: 루프 자체를 위한 무의미 반복(토큰 지출 부풀리기).
- **과적합/자기부정행위**: 감사 가드 없는 hill-climbing은 평가셋을 암기한다.
- **인지적 항복**: 루프가 신뢰될수록 사람이 출력을 안 읽어, 새로운 방식의
  고장을 아무도 못 알아챈다. (comprehension debt)
- **디버깅 복잡성**: 중첩 루프에서 오류 원인(reflect/rubric/도구/상태) 추적이 어렵다.
- **약한 검증**: grader·관찰가능성이 부실하면 자신감만 남는다.

통제 원리: **측정 가능한 종료 조건 + 독립적·강한 검증자(작업자 ≠ 채점자) +
관찰가능성·롤백 기준 + trace 기반 탐지→진단→개선 피드백.**

## 4. 이 템플릿과의 대응

이 레포는 이미 ①·② 루프를 구현하고 있다.

| 루프 엔지니어링 원리 | 이 레포의 구현 |
|---|---|
| binary pass/fail 종료 조건 | 4대 게이트(format·lint·type·test) + eval 게이트(`THRESHOLD`) |
| 독립적 검증자 (작업자 ≠ 채점자) | reviewer 서브에이전트, `with-codex` 교차모델 리뷰 |
| Verification loop 자동화 | hooks(PostToolUse)·CI 강제 |
| 명시적 실패 탈출구 | `AGENTS.md` 에스컬레이션 트리거 |

### 다음 단계 후보 (채택 시 ADR 필요)
- **③ Optimization Loop 도입**: 에이전트 실행 trace를 주기적으로 분석해
  `AGENTS.md`·스킬·프롬프트 개선안을 **제안(비차단, 사람 검토 필수)**.
  자동 반영은 과적합·인지적 항복 위험 때문에 금지.
- eval 지표 확장(per-label F1, confusion matrix)과 결합해 ② 루프의 grader를 강화.

## 5. 출처

- LangChain, [The Art of Loop Engineering](https://www.langchain.com/blog/the-art-of-loop-engineering)
- TechTalks, [Demystifying loop engineering / loopmaxxing](https://bdtechtalks.com/2026/06/22/ai-loop-engineering/)
- Requesty, [Loop Engineering: Build AI Agent Loops That Run Themselves](https://www.requesty.ai/blog/loop-engineering-how-to-build-ai-agent-loops-that-run-themselves)
- Oracle Developers, [The Agent Loop Decoded](https://blogs.oracle.com/developers/the-agent-loop-decoded-three-levels-every-agent-engineer-must-know)
- Data Science Dojo, [Agentic Loops: From ReAct to Loop Engineering](https://datasciencedojo.com/blog/agentic-loops-explained-from-react-to-loop-engineering-2026-guide/)
- The AI Engineer, [ReAct vs Plan-and-Execute vs ReWOO vs Reflexion](https://theaiengineer.substack.com/p/the-4-single-agent-patterns)
- Datadog, [Closing the verification loop: harness-first agents](https://www.datadoghq.com/blog/ai/harness-first-agents/)
- Steve Kinney, [The Anatomy of an Agent Loop](https://stevekinney.com/writing/agent-loops)
- Flexcompute, [The Agent Control Loop](https://engineering.flexcompute.com/articles/agent-control-loop/)
