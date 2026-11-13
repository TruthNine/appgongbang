---
name: game-studio
description: 게임 프로젝트에서 지금 무엇을 할지 모르거나 스킬 지도가 필요할 때. /game-studio, "다음 뭐 하지?", "게임 스튜디오", "어느 스킬 써?". 기획 → 제작 → 검토 → 출시 단계를 보고 다음 스킬 하나를 골라 준다. 직접 만들거나 고치지 않는다.
---

# 우리 게임 스튜디오

모든 game-* 스킬의 입구다. 안내는 한국어, 짧게. **고르기만 하고 일은 그 스킬이 한다.**

**작업 방식:** 작업은 항목마다 새 세션으로 나눈다. 각 세션은 자기 작업을 `/game-ship`으로 머지 · 푸시하고 자기 브랜치 · worktree와 남은 머지 브랜치까지 정리한 뒤 「정리 끝, 이 세션 삭제해도 됨」을 남긴다. 세션은 스스로 지울 수 없으니 그 세션을 연 부모 세션이 삭제한다.

## 1. 프로젝트 보기 (직접, 읽기만)
- 저장소 루트의 `game-project.md`를 읽는다. 없으면 `/game-setup`을 권하고 끝낸다(slime-life는 아직 `slime-*` 스킬을 쓴다. 아래 표의 오른쪽 칸).
- `git status -sb`, 최근 `git log --oneline -10`, 「현재 상태 문서」, 「기획서」 · 「플레이테스트」 · 「밸런스 점검」 폴더의 가장 새 파일 이름만 본다.

## 2. 단계 지도

| 단계 | 할 일 | 스킬 | slime-life |
|---|---|---|---|
| 0 준비 | 프로젝트 값 채우기 | `/game-setup` | — |
| 1 기획 | 기능 · 이벤트 기획서 | `/game-plan` | `/slime-plan` |
| 1 기획 | 범위 점검 · 덜어내기 · 출시일 | `/game-cut` | 같음 |
| 1 기획 | 광고 · 결제 수익 모델 | `/game-bm` | 같음 |
| 1 기획 | 출시 뒤 볼 분석 이벤트 | `/game-analytics` | 같음 |
| 2 제작 | 화면 방향(처음 · 전면 개편) | `/game-ui-style` | docs/UI-STYLE.md |
| 2 제작 | 공용 부품 · 아이콘 시트 | `/game-ui-kit` | Tools/kit_cut.py |
| 2 제작 | 화면을 시안대로 | `/game-ui` (안에서 `/game-ui-review`) | `/slime-ui` |
| 2 제작 | 새 캐릭터 · 옷 · 적 | `/game-new-character` | `/slime-new-character` |
| 2 제작 | 타격감 · 손맛 | `/game-feel` | 같음 |
| 2 제작 | 대사 말투 점검 · 새 대사 | `/game-dialogue` | 같음 |
| 3 검토 | 기능 하나 머지 전 | `/game-feature-review` | `/slime-feature-review` |
| 3 검토 | 수치 · 경제 · 성장 | `/game-balance-check` | 같음 |
| 3 검토 | 폰으로 해 본 메모 정리 | `/game-playtest-report` | 같음 |
| 3 검토 | 게임 전체 여러 분야 | `/game-full-review` | `/slime-full-review` |
| 3 검토 | 실제 화면 구석구석 · 버튼 반응 | `/game-screen-review` | 같음 |
| 3 검토 | 폰 성능 · 메모리 · APK 용량 | `/game-perf` | 같음 |
| 3 검토 | 그림 압축 · 크기 · 해제 · 아틀라스 | `/game-image-opt` | 같음 |
| 3 검토 | 버그 적기 · 모아서 우선순위 | `/game-bug` | 같음 |
| 3 검토 | 고친 버그 테스트로 지키기 | `/game-regression` | 같음 |
| 3 검토 | 처음 하는 사람의 첫 5분 | `/game-onboarding` | 같음 |
| 3 검토 | 업데이트 뒤 세이브 호환 | `/game-save` | 같음 |
| 4 출시 | 테스트 → 커밋 → 머지 | `/game-ship` | `/slime-ship` |
| 4 출시 | 끝낸 작업 정리 | `/game-done` | `/slime-done` |
| 4 출시 | 폰에 APK 설치 | `/game-apk` | `/slime-apk` |
| 4 출시 | 스토어 출시 전 점검표 | `/game-launch` | 같음 |
| 4 출시 | 업데이트 문구(패치 노트) | `/game-patch-notes` | 같음 |
| 4 출시 | 다른 언어판 문구 · 번역표 | `/game-localize` | 같음 |
| 4 출시 | 스토어 스크린숏 · 설명 문구 | `/game-store-assets` | 같음 |

한 기능의 보통 순서: `plan` → 만들기(`ui` · `new-character` · `feel`) → `feature-review` → `ship` → `done` → `apk` → 폰으로 해 보고 `playtest-report`.
가끔: 기능이 쌓이면 `cut`, 숫자가 이상하면 `balance-check`, 출시 전 · 큰 개편 뒤 `full-review`, 폰이 느리거나 뜨거우면 `perf`, APK · 그림 메모리가 크면 `image-opt`, 버그가 나오면 `bug` → 고친 뒤 `regression`, 스토어 올리기 전 `launch` · `store-assets` · `bm` · `analytics` · `patch-notes`, 세이브 구조를 바꿨으면 `save`, 대사를 늘렸으면 `dialogue`, 새로 온 사람이 떠나면 `onboarding`, 해외판은 `localize`.

## 3. 다음 하나 고르기
1단계에서 본 것으로 고른다(위에서부터 먼저 맞는 것):
- 커밋 안 한 작업이 있다 → 다 됐으면 `/game-feature-review`, 문서만이면 `/game-ship`
- 막 머지했는데 완료 정리가 없다 → `/game-done`
- 버그 목록에 열린 치명 · 높음이 있다 → 그 버그를 고칠 기능으로(고친 뒤 `/game-regression`)
- 「다듬을 목록」 · 플레이테스트 우선 3개가 남았다 → 그 줄을 고칠 기능으로
- 기획서 상태가 `초안`인 것이 있다 → 구현할지 묻기
- 「현재 상태 문서」의 다음 할 일

보여 줄 것: 지금 단계 한 줄, 추천 스킬 하나와 이유 한 줄, 다른 후보 하나. 그다음 AskUserQuestion으로 어느 것을 할지 묻는다(추천안 맨 앞). 고르면 그 스킬을 Skill 도구로 부른다.
