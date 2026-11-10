---
name: game-perf
description: game-project.md가 있는 게임 프로젝트에서 휴대폰(adb) · 편집기 성능을 잴 때 — 대기 · 플레이 CPU, 메모리(그림 · 스프라이트 해제), 프레임 정책, APK 용량(ABI별), 오래 켜 둘 때 메모리 새는지(soak), 고치기 전후 비교. /game-perf [대기|플레이|메모리|용량|soak|전후 <이전 보고서>], "성능 재 줘", "발열 심해", "메모리 새?", "APK 왜 커?". slime-life는 game-project.md 대신 CLAUDE.md · docs/를 읽는다.
---

# 모바일 성능 점검

먼저 `game-project.md`를 읽는다. 없으면 `/game-setup`부터(slime-life는 `CLAUDE.md`, `docs/`를 대신 읽는다). 「엔진」 · 「adb」 · 「기기」 · 「앱 id」 · 「빌드」 · 「전체 리뷰」 칸을 쓴다. 칸이 `미정`이면 필요할 때 물어 파일에 채운다. 안내 · 결과는 전부 한국어. **재고 보고만 한다 — 코드를 고치지 않는다.** 스토어 출시 · 실제 광고 · 결제 연동은 다루지 않는다.

## 1. 범위 정하기
인자로 정한다. 없으면 AskUserQuestion: 한 번 재기(대기+메모리+용량) / soak / 전후 비교.
- `대기` · `플레이`: CPU · 프레임 · 메모리 · 온도. `메모리`: 그림 · 스프라이트 해제 위주. `용량`: APK.
- `soak [30m|1h]`: 4절. `전후 <이전 보고서>`: 이전 표의 같은 항목을 같은 조건으로 다시 재서 5절 표를 만든다.

## 2. 지킬 것
- 기기 잠금 해제는 사용자만 한다. 앱이 맨 앞일 때만 조작한다. 터치 방지 · 잠금 화면이 뜨면 풀지 않고 그 항목을 `미측정(사유)`으로 적는다.
- 열린 편집기를 건드리지 않는다. 편집기 Profiler 수치는 사용자가 열어 둔 것을 읽기만 하고 참고값으로 쓴다. **판정은 폰 수치로.**
- 충전 중이면 배터리 소모는 `미측정`. 비교하는 두 측정은 같은 기기 · 같은 화면 · 같은 충전 상태로.
- 재지 못한 것은 짐작으로 채우지 않는다. 미측정과 문제없음은 다르다.

## 3. 재기 (`ADB`=「adb」 칸, `ID`=「앱 id」)
| 항목 | 방법 |
|---|---|
| 기기 · 화면 | `ADB shell getprop ro.product.model`, `dumpsys display`(주사율, `frameRateOverride` = 시스템이 건 프레임 제한) |
| 시작 시간 | `cmd package resolve-activity --brief ID`로 액티비티를 찾고 `am force-stop ID` 뒤 `am start -W` 3회. 첫 게임 화면은 연속 캡처로 |
| CPU | `top -b -n 1 \| grep ID`의 `TIME+`를 N분 간격 두 번 → (차이 ÷ 경과 시간). 대기는 첫 화면에 10분 이상 그냥 두고 |
| 메모리 | `dumpsys meminfo ID`의 TOTAL PSS · Graphics · Native Heap, 시작 직후 · 2분 · 이후 5분마다 |
| 프레임 | `dumpsys SurfaceFlinger --list`에서 ID 레이어 → `--latency "<레이어>"`로 간격 · 50ms/100ms 넘는 프레임 수 |
| 온도 | `dumpsys battery`의 temperature ÷ 10 |
| APK 용량 | `pm path ID`로 받은 `base.apk`(또는 빌드한 APK)를 zip 목록으로 `lib/<ABI>/` · Resources · sharedassets · 기타로 묶어 압축/원본 크기. 휴대폰에서 안 쓰는 ABI(x86_64 등)는 따로 표시 |

코드 확인(읽기만, `git grep`):
- 프레임 정책: `targetFrameRate`, `OnDemandRendering`, `vSyncCount`가 있는지. 없으면 시스템 제한에 맡겨진 것이다. 턴제 · 텍스트 화면은 연출 없을 때 그리는 횟수를 줄일 수 있는지 본다.
- 해제: `Resources.Load` · `Sprite.Create` · `new Texture2D` 수 대비 `Resources.UnloadUnusedAssets` · `UnloadAsset` · `Destroy`(스프라이트 · 텍스처) 수. 캐시 없이 부를 때마다 새로 만드는 곳을 `file:line`으로.
- 그림 설정: 텍스처 `.meta`의 압축 형식 · 최대 크기 · 밉맵 · 읽기 가능(`isReadable`) 전수. 화면 크기보다 큰 원본은 계산 GPU 메모리(해상도 × bpp)로.
- 빌드 ABI: 빌드 스크립트의 대상 아키텍처 설정(`file:line`).

## 4. soak (오래 켜 두기)
1. 시작에 PSS · Graphics · CPU `TIME+` · 온도를 적는다(T+0).
2. 플레이하며 5분마다(1h면 10분마다) 같은 값을 적는다. 화면 전환 · 해(장) 바뀜 · 백그라운드 복귀를 한 번씩 넣는다. 플레이는 사용자가 하거나, 프로젝트에 자동 진행 명령이 있으면 그것으로.
3. 판정: 전환 뒤에도 내려오지 않고 마지막 세 점이 계속 오르면 **샌다**. 한 번 오르고 평평하면 캐시 · 정상. 프레임 간격이 처음보다 1.5배 넘게 늘면 **느려짐**.
4. 표: `| 시각 | 하던 것 | PSS | Graphics | CPU% | 온도 | 메모 |`

## 5. 보고서
```
# 모바일 성능 (<YYYY-MM-DD>)
점수: <0~10>   빌드: <커밋 · 설치 시각>   기기: <모델 · OS · 해상도 · 주사율>
> 측정 범위: 재지 못한 것과 사유

## 잰 수치            | 항목 | 값 | 방법 |
## 전후 비교 (전후일 때) | 항목 | 전(<날짜 · 커밋>) | 후 | 차이 | 판단 |
## soak (했을 때)
## 문제 Top 3         — 심각도 높음/중간/낮음, 근거(수치 · file:line), 고칠 방향, 작업 크기
## 미측정 — 다음에 잴 것
```
전후 비교는 3회 중앙값끼리 비교한다. 차이가 측정 흔들림(약 5%) 안이면 "변화 없음"으로 적는다.

## 6. 저장 · 마무리
- `<전체 리뷰>/<YYYY-MM-DD>/모바일성능.md`(slime-life는 `Review/perf/<YYYY-MM-DD>.md`). 같은 이름이 있으면 `모바일성능-2.md`, 전후 비교는 `모바일성능-전후-<고친 것>.md`. 칸이 없거나 `미정`이면 문서 폴더의 리뷰 폴더 아래 날짜 폴더를 추천안으로 물어 칸을 채운다. 커밋하지 않는다.
- Top 3만 보여 주고 AskUserQuestion: 가장 급한 것 고치기 / 여기서 끝. 고치기는 `/game-plan` → 구현 → `/game-feature-review` → `/game-apk`로 설치 뒤 `/game-perf 전후 <이 보고서>`.

참고: Claude-Code-Game-Studios(MIT)의 perf-profile · soak-test를 바탕으로 다시 썼다.
