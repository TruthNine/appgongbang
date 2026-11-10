---
name: game-launch
description: game-project.md가 있는 모바일 게임 프로젝트에서 스토어 출시 전(Google Play 우선, iOS는 칸만) 빠진 것을 찾아 됨 · 안 됨 · 모름 표로 보여 줄 때. 스토어 정보 · 개인정보 · 데이터 보안 · 광고/결제 SDK · 대상 API · 서명/AAB · 버전 코드 · 크래시 수집 · 성능 · 치명 버그를 본다. /game-launch [android|ios|전체], "출시 점검해줘", "스토어 올리기 전에 뭐 빠졌어?", "런칭 체크리스트". 제출 · 콘솔 조작 · SDK 연동은 하지 않는다. slime-life는 game-project.md 대신 CLAUDE.md · docs/를 읽는다.
---

# 출시 전 점검

먼저 `game-project.md`를 읽는다. 없으면 `/game-setup`부터(slime-life는 `CLAUDE.md`, `docs/`를 대신 읽는다). 칸이 `미정`이면 필요할 때 물어 파일에 채운다. 안내 · 결과는 전부 한국어. **점검과 안내만 한다** — 스토어 제출, Play Console · App Store Connect 조작, SDK 설치 · 연동, PlayerSettings 수정, 빌드는 하지 않는다. 열린 Unity 편집기는 건드리지 않고 파일만 읽는다.

## 1. 범위
인자로 정한다. 없으면 `android`(Google Play). `ios`는 아래 표의 iOS 줄만 `모름`/`해당 없음`으로 채운다.

## 2. 재료 모으기 (직접, 읽기만)
읽은 파일을 모두 적는다. 못 찾은 것은 짐작하지 않고 `모름`으로 둔다.
1. **빌드 설정**: 「작업 폴더」의 `ProjectSettings/ProjectSettings.asset`에서 `bundleVersion`, `AndroidBundleVersionCode`, `AndroidMinSdkVersion`, `AndroidTargetSdkVersion`(0 = 설치된 최고 SDK 자동), `AndroidTargetArchitectures`, `androidUseCustomKeystore`, `AndroidKeystoreName`, `productName`. 「빌드(릴리스)」 명령이 가리키는 빌드 코드에서 앱 id, `.apk`/`.aab`(`buildAppBundle`) 여부.
2. **SDK**: `Packages/manifest.json`, `Assets/Plugins`에서 광고 · 결제 · 크래시 수집 패키지(Ads/LevelPlay/AdMob, Purchasing, Crashlytics/Sentry/Cloud Diagnostics). 「과금」 칸과 그 설계 문서를 함께 본다.
3. **문서**: 「기획서」 폴더와 리뷰 폴더에서 `개인정보`, `처리방침`, `데이터 보안`, `스토어`, `스크린샷`, `아이콘`, `등급`을 찾는다. 「연령 등급」 칸.
4. **성능**: 「전체 리뷰」 최신 날짜 폴더의 `모바일성능*.md`(`/game-perf` 보고서). 없으면 `모름 — /game-perf 먼저`.
5. **버그**: 「버그 목록」 칸(없으면 「기능 리뷰」 폴더의 `버그목록.md`, `/game-bug` 목록)에서 열린 `치명` · `높음` 수.
6. 정책 수치(대상 API 최소 레벨 등)는 해마다 바뀐다. 기억으로 단정하지 말고 "Play Console 정책 페이지에서 확인"으로 적는다.

## 3. 점검표
각 줄을 **됨 / 안 됨 / 모름** 중 하나로. 근거(file:line 또는 문서)를 꼭 단다. 콘솔에서만 알 수 있는 것은 `모름 — 사용자가 콘솔에서 확인`.

| # | 항목 | 확인할 것 |
|---|---|---|
| 1 | 아이콘 | 512×512 스토어 아이콘, 적응형 아이콘(전경 · 배경) |
| 2 | 스크린숏 · 그래픽 | 휴대폰 스크린숏 2장 이상, 1024×500 그래픽 이미지 |
| 3 | 설명 | 앱 이름 · 짧은 설명 · 긴 설명, 다른 게임 이름 · 문구 베낌 없음 |
| 4 | 등급 | 콘텐츠 등급 설문 답안 초안, 「연령 등급」과 맞는지, 대상 연령 |
| 5 | 개인정보 처리방침 | 공개 URL, 광고 · 결제 · 크래시 SDK가 모으는 것까지 적혔는지 |
| 6 | 데이터 보안 양식 | SDK별 수집 데이터 · 목적 · 공유 여부 정리표 |
| 7 | 광고 SDK | 패키지 있음, 시험 광고 id와 실제 id 구분, 동의(UMP) 흐름, 「하지 않는 것」의 광고 금지 자리 |
| 8 | 결제 SDK | 패키지 있음, 상품 id 목록이 설계 문서와 같음, 복원 · 영수증 확인 |
| 9 | 대상 API 레벨 | `AndroidTargetSdkVersion`과 Play 현재 요구치, 최소 SDK |
| 10 | 서명 · AAB | 업로드 키(커스텀 키스토어) 설정, 릴리스 빌드가 `.aab`, 64비트(ARM64) 포함 |
| 11 | 버전 | `bundleVersion` · 버전 코드가 이전 업로드보다 큼, 개발 빌드 플래그 꺼짐 |
| 12 | 크래시 수집 | 수집 SDK 있음, 릴리스 빌드에서 켜짐, 기호 파일 업로드 방법 |
| 13 | 성능 기준 | `/game-perf` 보고서의 판정 · 「기기」에서 기준 통과 여부 |
| 14 | 열린 치명 버그 | `/game-bug` 목록의 치명 0, 높음 수 |
| 15 | iOS (칸만) | 번들 id, 서명 팀, 개인정보 라벨, 추적 동의(ATT) — 범위가 `ios`일 때만 채움 |

## 4. 보고
```
## 출시 점검: <android|ios> (<YYYY-MM-DD>)
판정: 막힘 / 준비 중 / 판정 불가 / 제출 가능
됨 <n> · 안 됨 <n> · 모름 <n>

### 읽은 자료
### 점검표
| # | 항목 | 상태 | 근거 | 할 일 |
### 막는 것 (안 됨 중 제출이 거절 · 정책 위반이 되는 것)
### 사용자가 콘솔에서 확인할 것
```
판정: 5 · 6 · 9 · 10 · 14 중 하나라도 `안 됨`이면 **막힘**, 그 밖의 `안 됨`만 있으면 **준비 중**, `모름`이 절반 넘으면 **판정 불가**, 전부 `됨`이면 **제출 가능**(제출은 사용자가 한다).

## 5. 저장 · 마무리
`<전체 리뷰>/<YYYY-MM-DD>/출시점검.md`(slime-life는 `Review/launch/<YYYY-MM-DD>.md`). 같은 이름이 있으면 `출시점검-2.md`. 칸이 없거나 `미정`이면 문서 폴더의 리뷰 폴더 아래 날짜 폴더를 추천안으로 물어 칸을 채운다. 커밋하지 않는다.
막는 것만 보여 주고 AskUserQuestion: 막는 것부터 고치기 / 저장만 / 여기서 끝.
- 고치기: 설정 · 코드 변경은 `/game-plan` → 구현 → `/game-feature-review`, 성능은 `/game-perf`, 버그는 `/game-bug`. 스토어 · 광고 · 결제 실연동은 사용자가 시킬 때만.

참고: Claude-Code-Game-Studios(MIT)의 launch-checklist · release-checklist · day-one-patch를 바탕으로 모바일용으로 다시 썼다.
