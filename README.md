# 혼자 게임 공방

혼자 모바일 게임을 만들어 스토어에 내는 사람을 위한 한국어 Claude Code 스킬 31개.
기획 → 제작 → 검토 → 출시 → 운영까지, 입구 하나(`/game-studio`)와 설정 파일 하나(`game-project.md`)로 쓴다.

- **한국어로 말하고 한국어로 답한다** — 「밸런스 봐줘」, 「폰에서 봐」처럼 말하면 된다.
- **혼자 하는 사람 크기** — 역할 수십 개 대신, 지금 단계를 보고 다음 할 일 하나만 골라 준다.
- **모바일 출시에 맞춤** — 폰 성능 · APK 용량 · 스토어 자료 · 확률 공개 · 청약철회 · App Store 거절 대응까지.
- **실제로 출시하며 다듬었다** — 직접 Google Play · App Store에 낸 게임들에서 걸린 것을 규칙으로 남겼다.
- **엔진을 가리지 않는다** — Unity 중심이지만 Godot · Unreal도 `game-project.md` 칸만 바꿔 쓴다.

[Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)에서 일부 아이디어를 얻었다(`THIRD_PARTY_NOTICES.md`).

## 스킬 목록 (단계별)

| 단계 | 스킬 |
|---|---|
| 0 준비 | `game-setup` |
| 1 기획 | `game-plan`, `game-cut`, `game-bm`, `game-analytics` |
| 2 제작 | `game-ui-style`, `game-ui-kit`, `game-ui`, `game-new-character`, `game-feel`, `game-dialogue` |
| 3 검토 | `game-feature-review`, `game-ui-review`, `game-balance-check`, `game-playtest-report`, `game-full-review`, `game-screen-review`, `game-perf`, `game-image-opt`, `game-bug`, `game-regression`, `game-onboarding`, `game-save` |
| 4 출시 | `game-ship`, `game-done`, `game-apk`, `game-launch`, `game-patch-notes`, `game-localize`, `game-store-assets` |
| 입구 | `game-studio` |

## 설치 (새 PC)

윈도:

```powershell
git clone https://github.com/Kwonkuhwan/game-skills.git D:\game-skills
powershell -ExecutionPolicy Bypass -File D:\game-skills\install.ps1
```

맥 · 리눅스:

```bash
git clone https://github.com/Kwonkuhwan/game-skills.git ~/game-skills
bash ~/game-skills/install.sh
```

맥에서는 파이썬이 `python3`이다. 프로젝트마다 `game-project.md`의 「파이썬」 칸에 `python3`을 적으면 스킬이 그 명령을 쓴다. Unity 경로도 「테스트」 · 「빌드」 칸에 맥 경로(`/Applications/Unity/Hub/Editor/<버전>/Unity.app/Contents/MacOS/Unity`)로 적는다.

`install.ps1`(윈도 정션) · `install.sh`(맥 · 리눅스 심볼릭 링크)는 `~/.claude/skills/`와 `~/.agents/skills/`에 `game-*` 폴더마다 이 저장소를 가리키는 링크를 만든다. 같은 이름의 링크는 새로 바꾸고, 실제 폴더가 있으면 건드리지 않고 알린다.

## 작업 규칙

1. 고칠 때는 브랜치를 만든다: `git switch -c <작업이름>`
2. 커밋 메시지는 한국어로.
3. 합치기: `git switch master` → `git merge --no-ff <작업이름> -m "Merge: 한국어 제목"`
4. `git push` 뒤 브랜치 삭제: `git branch -d <작업이름>`

스킬 파일은 정션으로 바로 읽히므로 저장소에서 고치면 모든 프로젝트에 곧바로 반영된다.

## 주의

- `game-feel`은 `gamedev-skills/awesome-gamedev-agent-skills`에서 설치한 것을 고쳐 쓴다. `~/.agents/.skill-lock.json`에 그 출처로 적혀 있어, `skills update` 같은 명령을 돌리면 원본으로 덮일 수 있다. 업데이트 전에 커밋해 둘 것.

## 출처

- 새로 만든 10개(`game-balance-check`, `game-bug`, `game-cut`, `game-launch`, `game-localize`, `game-patch-notes`, `game-perf`, `game-playtest-report`, `game-regression`, `game-studio`)는 [Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)(MIT)를 일부 참고했다.
- `game-feel`: [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)

## 라이선스

MIT(`LICENSE`). 단 `game-feel`은 원본의 Apache-2.0(`game-feel/LICENSE`)을 따르며, 원본을 고쳐 썼다(한국어 트리거 · 안내 추가).
