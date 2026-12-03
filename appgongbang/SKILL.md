---
name: appgongbang
description: 게임 프로젝트에서 지금 무엇을 할지 모르거나 스킬 지도가 필요할 때. /appgongbang, "다음 뭐 하지?", "게임 스튜디오", "어느 스킬 써?". 기획 → 제작 → 검토 → 출시 단계를 보고 다음 스킬 하나를 골라 준다. 직접 만들거나 고치지 않는다.
---

# 우리 게임 스튜디오

모든 appgongbang-* 스킬의 입구다. 안내는 한국어, 짧게. **고르기만 하고 일은 그 스킬이 한다.**

**작업 폴더:** 새 worktree를 만들기 전에 `git worktree list`에서 머지가 끝나 깨끗하고 엔진 잠금 파일(Unity `Temp/UnityLockfile`)이 없는 폴더를 찾아 `git checkout -b <브랜치> origin/main`으로 다시 쓴다(엔진 캐시 복사 시간을 아낀다). 없을 때만 새로 만든다. 「브랜치 정리」는 머지된 로컬 브랜치 · 끝난 세션 폴더만 지우고, 남의 세션이 쓰는 폴더 · 커밋 안 한 코드가 있는 폴더는 남긴다(미커밋 수정이 이미 main에 있으면 지워도 된다).

**작업 방식:** 작업은 항목마다 새 세션으로 나눈다. 각 세션은 자기 작업을 `/appgongbang-ship`으로 머지 · 푸시하고 자기 브랜치 · worktree와 남은 머지 브랜치까지 정리한 뒤 「정리 끝, 이 세션 삭제해도 됨」을 남긴다. 세션은 스스로 지울 수 없으니 그 세션을 연 부모 세션이 삭제한다.

## 1. 프로젝트 보기 (직접, 읽기만)
- 저장소 루트의 `appgongbang.md`를 읽는다. 없으면 `/appgongbang-setup`을 권하고 끝낸다.
- `git status -sb`, 최근 `git log --oneline -10`, 「현재 상태 문서」, 「기획서」 · 「플레이테스트」 · 「밸런스 점검」 폴더의 가장 새 파일 이름만 본다.

## 2. 단계 지도

| 단계 | 할 일 | 스킬 |
|---|---|---|
| 0 준비 | 프로젝트 값 채우기 | `/appgongbang-setup` |
| 1 기획 | 기능 · 이벤트 기획서 | `/appgongbang-plan` |
| 1 기획 | 범위 점검 · 덜어내기 · 출시일 | `/appgongbang-cut` |
| 1 기획 | 광고 · 결제 수익 모델 | `/appgongbang-bm` |
| 1 기획 | 출시 뒤 볼 분석 이벤트 | `/appgongbang-analytics` |
| 2 제작 | 화면 방향(처음 · 전면 개편) | `/appgongbang-ui-style` |
| 2 제작 | 공용 부품 · 아이콘 시트 | `/appgongbang-ui-kit` |
| 2 제작 | 화면을 시안대로 | `/appgongbang-ui` (안에서 `/appgongbang-ui-review`) |
| 2 제작 | 새 캐릭터 · 옷 · 적 | `/appgongbang-new-character` |
| 2 제작 | 타격감 · 손맛 | `/appgongbang-feel` |
| 2 제작 | 대사 말투 점검 · 새 대사 | `/appgongbang-dialogue` |
| 3 검토 | 기능 하나 머지 전 | `/appgongbang-feature-review` |
| 3 검토 | 수치 · 경제 · 성장 | `/appgongbang-balance-check` |
| 3 검토 | 폰으로 해 본 메모 정리 | `/appgongbang-playtest-report` |
| 3 검토 | 게임 전체 여러 분야 | `/appgongbang-full-review` |
| 3 검토 | 실제 화면 구석구석 · 버튼 반응 | `/appgongbang-screen-review` |
| 3 검토 | 폰 성능 · 메모리 · APK 용량 | `/appgongbang-perf` |
| 3 검토 | 그림 압축 · 크기 · 해제 · 아틀라스 | `/appgongbang-image-opt` |
| 3 검토 | 버그 적기 · 모아서 우선순위 | `/appgongbang-bug` |
| 3 검토 | 고친 버그 테스트로 지키기 | `/appgongbang-regression` |
| 3 검토 | 처음 하는 사람의 첫 5분 | `/appgongbang-onboarding` |
| 3 검토 | 업데이트 뒤 세이브 호환 | `/appgongbang-save` |
| 4 출시 | 테스트 → 커밋 → 머지 | `/appgongbang-ship` |
| 4 출시 | 끝낸 작업 정리 | `/appgongbang-done` |
| 4 출시 | 폰에 APK 설치 | `/appgongbang-apk` |
| 4 출시 | 스토어 출시 전 점검표 | `/appgongbang-launch` |
| 4 출시 | 업데이트 문구(패치 노트) | `/appgongbang-patch-notes` |
| 4 출시 | 다른 언어판 문구 · 번역표 | `/appgongbang-localize` |
| 4 출시 | 스토어 스크린숏 · 설명 문구 | `/appgongbang-store-assets` |
| 4 출시 | 스토어 심사 거절 회신 · 고친 빌드 다시 제출 | `/appgongbang-launch` (아래 4절) |
| 5 운영 | 카페 · 커뮤니티 글(업데이트 소식 · 이벤트 · 답글) | `/appgongbang-patch-notes` + 아래 4절 |
| 5 운영 | 환불 · 청약철회 · 결제 문의 | `/appgongbang-bm` (아래 4절) |

한 기능의 보통 순서: `plan` → 만들기(`ui` · `new-character` · `feel`) → `feature-review` → `ship` → `done` → `apk` → 폰으로 해 보고 `playtest-report`.
가끔: 기능이 쌓이면 `cut`, 숫자가 이상하면 `balance-check`, 출시 전 · 큰 개편 뒤 `full-review`, 폰이 느리거나 뜨거우면 `perf`, APK · 그림 메모리가 크면 `image-opt`, 버그가 나오면 `bug` → 고친 뒤 `regression`, 스토어 올리기 전 `launch` · `store-assets` · `bm` · `analytics` · `patch-notes`, 세이브 구조를 바꿨으면 `save`, 대사를 늘렸으면 `dialogue`, 새로 온 사람이 떠나면 `onboarding`, 해외판은 `localize`.

## 3. 다음 하나 고르기
1단계에서 본 것으로 고른다(위에서부터 먼저 맞는 것):
- 커밋 안 한 작업이 있다 → 다 됐으면 `/appgongbang-feature-review`, 문서만이면 `/appgongbang-ship`
- 막 머지했는데 완료 정리가 없다 → `/appgongbang-done`
- 버그 목록에 열린 치명 · 높음이 있다 → 그 버그를 고칠 기능으로(고친 뒤 `/appgongbang-regression`)
- 「다듬을 목록」 · 플레이테스트 우선 3개가 남았다 → 그 줄을 고칠 기능으로
- 기획서 상태가 `초안`인 것이 있다 → 구현할지 묻기
- 「현재 상태 문서」의 다음 할 일

보여 줄 것: 지금 단계 한 줄, 추천 스킬 하나와 이유 한 줄, 다른 후보 하나. 그다음 AskUserQuestion으로 어느 것을 할지 묻는다(추천안 맨 앞). 고르면 그 스킬을 Skill 도구로 부른다.

## 4. 여러 게임에 쓰는 요령
스킬로 따로 만들 만큼 크지 않은 것. 해당 스킬을 쓸 때 같이 본다.

- **리뷰 돌리기**: 큰 리뷰(`/appgongbang-full-review`)는 별도 세션으로 띄우고, 그 세션이 고침 → 머지 → 재채점을 돌게 둔다. 부모 세션은 보고가 올 때마다 「분야 · 전 → 후 · 남은 높음」 한 줄로 사용자에게 전하고, **「머지했다」는 보고는 `gh pr view`로 확인한 뒤** 말한다. 점수 올리기 재채점은 지난 리뷰어 + 처음 보는 리뷰어 둘(`/appgongbang-feature-review` 4-1절), 고친 게 실제로 도는지 먼저 본다. 밸런스 봇처럼 오래 걸리는 검사는 엔진 없이 도는 실행기(예: dotnet)로 옮기면 몇십 분 → 몇 분이 된다(머지 전 기준은 엔진 테스트).
- **스토어 이미지 다시 찍기**(`/appgongbang-store-assets`): UI를 크게 바꾸면 지난번과 **같은 명령 · 같은 가짜 저장 · 같은 지갑 값**으로 다시 찍어 전후가 숫자만 달라지지 않게 한다. 찍은 6장을 한 장에 모아 지난번 묶음과 나란히 보고, 화면에 안 보여야 할 것(가려진 탭을 짚는 안내 테두리 등)이 있으면 게임 버그로 고친 뒤 다시 찍는다. 첫 장 일러스트는 그대로 두고 홍보판 · 기기별 크기는 스크립트로 다시 만든다.
- **스토어 문구**: Play 설명과 App Store 설명 · 프로모션 텍스트는 따로 적어 둔다. **App Store에는 쿠폰 번호 · 앱 밖에서 받는 보상을 쓰지 않는다**(3.1.1). 프로모션 텍스트는 심사 없이 바꿀 수 있다. 첫 버전에는 「새로운 기능」 칸을 안 써도 된다.
- **Apple 3.1.1 거절**(`/appgongbang-launch`): ① iOS 앱 안 쿠폰 입력을 없앤다(무료 · 할인은 Apple 오퍼 코드) ② 눌러야 도는 「구매 복원」 버튼을 둔다(실행 때 자동 복원은 인정 안 됨). 회신은 영어로, 무엇을 없앴고 버튼이 어디 있는지(화면 경로 · 버튼 글자)를 적고, **고친 새 빌드를 골라 함께 다시 제출**한다. 웹 쿠폰이 iOS 계정에도 보상을 주면 다시 걸릴 수 있다고 사용자에게 알린다.
- **청약철회 · 환불**(`/appgongbang-bm`): 한국은 결제 뒤 7일. 받기 전(우편함에 있는 동안)이면 전부, 받은 뒤엔 쓰지 않은 만큼만. 바로 지급되는 상품(패스 · 축제 · 월정액)은 **처음 사기 전에 「철회 불가」 동의를 한 번** 받고, 약관에도 같은 문장을 넣는다. 환불되면 서버가 주문을 회수 · 표시하고 클라는 받은 만큼 되돌린다(돌려받을 것이 없으면 0 아래로 빼지 않는다).
- **카페 · 커뮤니티 글**: Claude는 네이버 카페에 못 들어간다. 글은 사용자가 캡처 · 복사로 가져오고, 쓴 글은 붙여 넣을 본문 상자로 준다. 업데이트 소식은 지난 버전 뒤 머지된 PR 중 **플레이어가 느끼는 것만** 「새로 · 바뀐 점 · 고친 점」, 한 플랫폼만 나왔으면 첫 줄에 그 스토어를 적는다. 그 빌드에 안 들어간 PR은 빼라고 알린다.
- **덮는 화면 소리**: 전체 화면 페이지(상점 등)가 전투를 덮는 동안 전투 효과음을 끄되 배경 음악 · 팝업은 그대로 — 소리 호출을 한 곳(`Sfx` 같은 통로)으로 모아 끈다.
