# 앱공방 (appgongbang)

혼자 모바일 게임 · 앱을 만들어 스토어에 내는 사람을 위한 **한국어 [Claude Code](https://claude.com/claude-code) 스킬 12개**(할 일 31가지).
기획 → 제작 → 검토 → 출시 → 운영까지, 입구 하나(`/appgongbang`)와 설정 파일 하나(`appgongbang.md`)로 쓴다.

```
나: /appgongbang
Claude: 지금은 「3 검토」 단계예요. 커밋 안 한 기능이 있어서 /appgongbang-review 기능을 추천해요.
        다른 후보: /appgongbang-qa 플레이테스트 (어제 폰 테스트 메모가 정리 안 됐어요)
```

## 왜 이걸 쓰나

- **한국어로 말하면 된다** — 「밸런스 봐줘」, 「폰에서 봐」, 「출시 전에 뭐 빠졌어?」처럼.
- **혼자 하는 사람 크기** — 역할 수십 개 대신, 지금 단계를 보고 다음 할 일 하나만 골라 준다.
- **모바일 출시에 맞춤** — 폰 성능 · APK 용량 · 스토어 자료 · 확률 공개 · 청약철회 · App Store 거절 대응까지.
- **실제로 출시하며 다듬었다** — 직접 Google Play · App Store에 낸 게임들에서 걸린 것을 규칙으로 남겼다.
- **엔진을 고른다** — `/appgongbang-setup`에서 Unity · Godot · Unreal · 엔진 없는 앱(Flutter · React Native 등) 중 고르면 그 명령과 용어로 맞춰 쓴다.
- **절대 먼저 시작하지 않는다** — 스킬을 부르면 할 일을 고르게 하고 계획을 보여 준 뒤, 「시작해줘」라고 할 때까지 묻는다. 리뷰 · 점검은 찾고 보고만 하고, 고칠 것은 사용자가 고른다.

## 필요한 것

**필수**
- [Claude Code](https://claude.com/claude-code)
- `git` — 작업 기록 · 머지

**스킬에 따라 필요** (없으면 그 단계만 건너뛰거나 사람이 하도록 안내한다)

| 도구 | 쓰는 스킬 | 없으면 |
|---|---|---|
| [GitHub CLI](https://cli.github.com) `gh` | `appgongbang-ship 머지`, `appgongbang-ship 정리` (PR 방식일 때) | `--no-ff` 로컬 머지로 |
| Android `adb` + 폰 | `appgongbang-ship apk`, `appgongbang-perf 성능`, `appgongbang-review 첫5분`, `appgongbang-launch 스토어자료`, `appgongbang-perf 그림` | 편집기 · 파일로만 점검 |
| Python 3 + `pip install pillow numpy scipy` | `appgongbang-ui 만들기`, `appgongbang-ui 키트`, `appgongbang-ui 화면리뷰` | 기준선 · 시트 자르기 · 비교 그림 없이 진행 |
| 그림 생성 도구 (예: `codex` CLI, 다른 그림 스킬) | `appgongbang-ui 키트`, `appgongbang-ui 방향`, `appgongbang-character 새캐릭터` | 「그림 명령: 없음」 → 사람이 그린 파일을 받아 씀 |

**함께 쓰면 좋은 스킬** (선택 — 스킬 안에서 「여기서부터는 이 스킬로」라고 넘긴다)
- `humanize-korean` — 대사 · 문구 윤문 (`appgongbang-character 대사`)
- Unity 공식 플러그인 `unity:implement-in-app-purchases`, `unity:levelplay-unity-integration`, `unity:localization`, `unity:manage-sprite-atlas` — 결제 · 광고 · 현지화 · 아틀라스 실제 연동

## 설치

### 1. 받기 · 연결 (1분)

윈도 (PowerShell):

```powershell
git clone https://github.com/TruthNine/appgongbang.git "$HOME\appgongbang"
powershell -ExecutionPolicy Bypass -File "$HOME\appgongbang\install.ps1"
```

맥 · 리눅스:

```bash
git clone https://github.com/TruthNine/appgongbang.git ~/appgongbang
bash ~/appgongbang/install.sh
```

설치 스크립트는 `~/.claude/skills/`(와 `~/.agents/skills/`)에 스킬 폴더마다 이 저장소를 가리키는 링크를 만든다(윈도는 정션, 맥 · 리눅스는 심볼릭 링크). 같은 이름의 **실제 폴더**가 이미 있으면 덮지 않고 알려 준다.

### 2. 확인

Claude Code를 다시 켜고 `/appgongbang`을 쳐 본다. `/appgongbang`과 `/appgongbang-setup` … 12개가 보이면 끝.

### 업데이트

```bash
cd ~/appgongbang && git pull
```

링크로 연결돼 있어 다시 설치할 필요 없다. 새 스킬이 추가된 경우에만 설치 스크립트를 한 번 더 돌린다.

### 지우기

`~/.claude/skills/`와 `~/.agents/skills/`에서 `appgongbang`으로 시작하는 링크를 지우고, 받은 `appgongbang` 폴더를 지운다.

## 5분 시작

1. 게임 프로젝트 폴더에서 Claude Code를 켠다.
2. `/appgongbang-setup` — 엔진을 고르고(이미 있는 프로젝트면 알아서 찾아 확인만), 테스트 · 빌드 명령을 찾아 저장소 루트에 `appgongbang.md`를 만든다. 모르는 칸은 `미정`으로 두면 나중에 필요할 때 묻는다.
3. `/appgongbang` — 지금 단계를 보고 다음 스킬 하나를 골라 준다.

이후로는 스킬 이름을 몰라도 된다. 「다음 뭐 하지?」라고 물으면 `/appgongbang`가 골라 준다.

### `appgongbang.md`란?

프로젝트마다 하나 두는 설정 파일. 모든 `appgongbang-*` 스킬이 먼저 이 파일을 읽는다.

```markdown
## 명령
- 엔진: Unity 6000.0
- 테스트(전체): "<Unity>" -batchmode -runTests -testPlatform EditMode ...
- 앱 id: com.example.mygame
## 게임 원칙 (리뷰어에게 그대로 준다)
- 과금: 광고, 인앱
- 하지 않는 것: 강제 광고, 확률 숨기기
- 재미 기준: 첫 뽑기에서 희귀 캐릭터가 나올 때
```

- `없음` = 이 게임엔 안 쓴다(그 단계를 건너뜀) / `미정` = 아직 모른다(필요할 때 묻고 채움).
- 전체 틀은 [`appgongbang-setup/template.md`](appgongbang-setup/template.md).

## 스킬 목록

명령은 12개이고, 뒤에 할 일을 붙인다(예: `/appgongbang-review 밸런스`). 아무것도 안 붙이면 할 일 선택지를 보여 준다. 평소처럼 「밸런스 봐줘」라고 말해도 된다.

| 단계 | 스킬 | 이럴 때 | 예시 말 |
|---|---|---|---|
| 입구 | `appgongbang` | 뭘 할지 모를 때 | 「다음 뭐 하지?」 |
| 0 준비 | `appgongbang-setup` | 프로젝트에 처음 쓸 때 | 「앱공방 설정해줘」 |
| 1 기획 | `appgongbang-plan 기획` | 기능 · 이벤트 기획서 | 「기획서 써줘」 |
| | `appgongbang-plan 범위` | 범위가 늘어 덜어낼 때 · 출시일 | 「뭘 빼야 해?」 |
| | `appgongbang-bm 수익` | 광고 · 결제 수익 모델 · 결제 정책 | 「광고 너무 많아?」 |
| | `appgongbang-bm 분석` | 출시 뒤 볼 분석 이벤트 설계 | 「어디서 이탈해?」 |
| 2 제작 | `appgongbang-ui 방향` | UI 방향 잡기 · 전면 개편 | 「UI가 싸 보여」 |
| | `appgongbang-ui 키트` | 공용 버튼 · 아이콘 · 부품 | 「UI 키트 만들어줘」 |
| | `appgongbang-ui 만들기` | 화면을 시안대로 만들기 | 「이 화면 시안대로」 |
| | `appgongbang-character 새캐릭터` | 새 캐릭터 · 옷 · 적 | 「새 캐릭터 만들자」 |
| | `appgongbang-feel` | 타격감 · 손맛 | 「쫀득하게」 |
| | `appgongbang-character 대사` | 대사 말투 점검 · 새 대사 | 「캐릭터가 다 똑같이 말해」 |
| 3 검토 | `appgongbang-review 기능` | 기능 하나 머지 전 리뷰 | 「이 기능 리뷰해줘」 |
| | `appgongbang-ui 검토` | 화면 고칠 때마다 디자이너 검토 | 「디자인 몇 점이야」 |
| | `appgongbang-ui 화면리뷰` | 실제 화면 구석구석 · 버튼 반응 | 「게임 화면 리뷰해줘」 |
| | `appgongbang-review 전체` | 게임 전체를 여러 분야로 | 「게임 전체 리뷰 돌려줘」 |
| | `appgongbang-review 밸런스` | 수치 · 경제 · 성장 곡선 | 「밸런스 봐줘」 |
| | `appgongbang-qa 플레이테스트` | 폰으로 해 본 메모 정리 | 「폰으로 해 봤는데」 |
| | `appgongbang-review 첫5분` | 처음 하는 사람의 첫 5분 | 「튜토리얼 점검」 |
| | `appgongbang-perf 성능` | 폰 성능 · 메모리 · APK 용량 | 「발열 심해」 |
| | `appgongbang-perf 그림` | 그림 압축 · 크기 · 아틀라스 | 「APK에서 그림이 왜 커?」 |
| | `appgongbang-qa 버그` | 버그 적기 · 모아 우선순위 | 「버그 정리해줘」 |
| | `appgongbang-qa 회귀` | 고친 버그를 테스트로 지키기 | 「고친 버그 테스트 있어?」 |
| | `appgongbang-qa 세이브` | 업데이트 뒤 세이브 호환 | 「업데이트하면 세이브 날아가?」 |
| 4 출시 | `appgongbang-ship 머지` | 테스트 → 커밋 → 머지 | 「올려줘」 |
| | `appgongbang-ship 정리` | 끝낸 작업 정리 | 「완료 정리해줘」 |
| | `appgongbang-ship apk` | 폰에 APK 설치 | 「폰에서 봐」 |
| | `appgongbang-launch 출시점검` | 스토어 출시 전 점검표 | 「출시 전에 뭐 빠졌어?」 |
| | `appgongbang-launch 스토어자료` | 스크린숏 · 설명 문구 기획 | 「스토어 설명 써줘」 |
| | `appgongbang-launch 패치노트` | 업데이트 문구 | 「패치 노트 써줘」 |
| | `appgongbang-launch 현지화` | 다른 언어판 문구 · 번역표 | 「영어판 준비」 |

한 기능의 보통 흐름: `plan 기획` → 만들기(`ui 만들기` · `character 새캐릭터` · `feel`) → `review 기능` → `ship 머지` → `ship 정리` → `ship apk` → 폰으로 해 보고 `qa 플레이테스트`.

## 자주 묻는 것

**어떤 엔진을 쓸 수 있나요?**
`/appgongbang-setup`에서 고른다.

| 엔진 | 지원 |
|---|---|
| Unity | 가장 자세함. 그림 설정 · 메모리 · 테스트 안내가 Unity 기준으로 적혀 있다 |
| Godot | 명령 예시 + 용어 대응표(EditMode → GUT, 프리팹 → `.tscn` 등)로 쓴다 |
| Unreal | 명령 예시 + 용어 대응표(PlayMode → Functional Test, `PlayerPrefs` → `USaveGame` 등)로 쓴다 |
| 엔진 없는 앱 · 그 밖 | 기획 · 리뷰 · 버그 · 출시 점검은 그대로. 명령 · 용어 칸을 직접 채운다 |

용어 대응표는 `appgongbang.md` 「엔진 용어」에 들어가고, 모든 스킬이 그 표대로 바꿔 읽는다.

**게임이 아닌 앱에도 쓰나요?**
네. 기획 · 범위 덜어내기 · 기능 리뷰 · UI · 버그 · 회귀 테스트 · 출시 점검 · 스토어 자료 · 패치 노트 · 현지화 · 분석 · 수익 모델은 앱에도 그대로 쓴다. `appgongbang-character 새캐릭터` · `appgongbang-feel` · `appgongbang-character 대사` · `appgongbang-review 밸런스`처럼 게임에만 맞는 스킬은 건너뛰면 된다.

**PC · 콘솔 게임에도 쓰나요?**
기획 · 리뷰 · 밸런스 · 버그 · 세이브 스킬은 그대로 쓴다. `appgongbang-ship apk` · `appgongbang-perf 성능` · `appgongbang-launch 출시점검` · `appgongbang-launch 스토어자료`는 모바일 스토어 기준이다.

**스킬이 내 코드를 마음대로 고치나요?**
리뷰 · 점검 스킬(`*-review`, `balance-check`, `perf`, `launch`, `save` 등)은 찾고 보고만 한다. 고칠 것은 사용자가 고른 것만 고친다. 스토어 콘솔 조작 · 제출 · SDK 연동은 어떤 스킬도 하지 않는다.

**`/appgongbang`이 안 보여요.**
설치 뒤 Claude Code를 다시 켠다. 그래도 없으면 `~/.claude/skills/appgongbang/SKILL.md`가 있는지 확인한다.

## 기여

버그 · 제안은 Issue로. 고친 것을 보내려면 [CONTRIBUTING.md](CONTRIBUTING.md).

## 라이선스 · 출처

- MIT — [`LICENSE`](LICENSE).
- `appgongbang-feel`은 [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)를 고쳐 쓴 것으로 Apache-2.0([`appgongbang-feel/LICENSE`](appgongbang-feel/LICENSE))을 따른다.
- 일부 스킬은 [Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)(MIT)에서 아이디어를 얻었다. 자세한 것은 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
