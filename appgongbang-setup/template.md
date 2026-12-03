# <게임 이름> 프로젝트 설정 (appgongbang-* 스킬이 읽는다)

`없음` = 이 게임에 안 쓴다, `미정` = 아직 안 정했다(필요할 때 묻고 채운다).

## 저장소
- GitHub: <owner/repo>
- 기본 브랜치: main
- 작업 폴더: <경로>
- 공유 트리: 없음   ← 다른 AI · 사람과 함께 쓰는 폴더가 따로 있으면 경로
- 머지 방식: --no-ff   ← 기본값. `--no-ff`(PR 없이 기본 브랜치에 `Merge: <제목>` 병합 커밋 · 푸시) / `--merge`(PR 만들어 머지)
- 테스트 통과 후: 묻지 않고 머지   ← 또는 머지 전에 묻기
- 커밋 금지: 없음   ← 엔진이 늘 고치지만 올리면 안 되는 파일

## 명령
- 엔진: <Unity 6000.x / Godot 4.x / Unreal 5.x / ...>   ← Unity가 아니면 아래 「엔진 용어」 표대로 바꿔 읽는다
- 테스트(부분): <한 기능만 돌리는 명령>
- 테스트(전체): <머지 전에 돌리는 명령>
- 결과 읽는 곳: <xml · 로그 경로>
- 테스트 뒤 되돌릴 파일: 없음   ← 엔진이 멋대로 고치는 설정 파일
- 빌드(개발): <명령 · 나오는 파일>
- 빌드(릴리스): 미정
- 앱 id: 미정
- adb: adb   ← PATH에 없으면 전체 경로
- 파이썬: python   ← 맥 · 리눅스는 보통 python3. 스킬 안 `python` 명령은 이 값으로 바꿔 쓴다
- 기기: 없음   ← adb 기기 번호

명령 예시(이 엔진 것만 남기고 지운다). `<Unity>`는 윈도 `C:/Program Files/Unity/Hub/Editor/<버전>/Editor/Unity.exe`, 맥 `/Applications/Unity/Hub/Editor/<버전>/Unity.app/Contents/MacOS/Unity`:
- Unity 테스트: `"<Unity>" -batchmode -nographics -projectPath <작업 폴더> -runTests -testPlatform EditMode -testResults Logs/edit.xml -logFile Logs/edit.log`
- Unity 빌드: `"<Unity>" -batchmode -nographics -quit -projectPath <작업 폴더> -buildTarget Android -executeMethod <빌드 메서드> -logFile Logs/build.log`
- Godot + GUT 테스트: `godot --headless -s addons/gut/gut_cmdln.gd -gdir=res://test -gexit`
- Godot 빌드: `godot --headless --export-debug "<내보내기 이름>" <나올.apk>`
- Unreal 테스트: `"<UE>/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" <작업 폴더>/<이름>.uproject -ExecCmds="Automation RunTests <필터>;Quit" -unattended -nullrhi -log`
- Unreal 빌드: `"<UE>/Engine/Build/BatchFiles/RunUAT.bat" BuildCookRun -project=<작업 폴더>/<이름>.uproject -platform=Android -clientconfig=Development -build -cook -stage -package -archive -archivedirectory=<나올 폴더>` (맥은 `RunUAT.sh`)

## 엔진 용어 (Unity가 아니면 남긴다)
스킬 안내는 Unity 말로 적혀 있다. Unity가 아니면 아래 표대로 바꿔 읽는다. 이 엔진 열만 남기고, 「그 밖」이면 오른쪽 칸을 채운다.

| 스킬에 적힌 말 (Unity) | Godot | Unreal |
|---|---|---|
| EditMode 테스트 | GUT 단위 테스트 | Automation Spec · 단위 테스트 |
| PlayMode 테스트 | 씬을 띄우는 GUT 테스트 | Functional Test (맵) |
| 프리팹 · 씬 | 씬 `.tscn` | 블루프린트 · 레벨 |
| `Resources.Load` · Addressables | `load()` · `preload()` · `ResourceLoader` | 소프트 참조 · `AssetManager` 비동기 로드 |
| `UnloadUnusedAssets` · `Destroy` | 참조 끊기 · `queue_free()` | 참조 끊기 · GC |
| 그림 `.meta` 가져오기 설정 | `.import` 파일 | 텍스처 에셋 (Compression · LOD Group) |
| TextMeshPro(TMP) 글자 | `Label` · `RichTextLabel` | UMG `TextBlock` |
| Localization 패키지 | `TranslationServer` + `.csv` · `.po` | Localization Dashboard (`.po`) |
| `PlayerPrefs` · 세이브 파일 | `ConfigFile` · `FileAccess` (`user://`) | `USaveGame` |
| PlayerSettings (앱 id · 버전) | `export_presets.cfg` | Project Settings → Android |

## 문서
- 기획서: docs/designs/
- 완료 정리: docs/done/
- 기능 리뷰: docs/reviews/
- 전체 리뷰: docs/reviews/
- 밸런스 점검: docs/reviews/balance/
- 플레이테스트: docs/reviews/playtests/
- 다듬을 목록: docs/designs/다듬을목록.md
- 현재 상태 문서: 미정   ← 할 일 · 출시 목록 경로

## 게임 원칙 (리뷰어에게 그대로 준다)
- 연령 등급: 미정
- 과금: 미정   ← 없음 / 광고 / 인앱 / 뽑기 중 해당하는 것 모두
- 하지 않는 것: 미정
- 이미 결정해서 위반이 아닌 것: 없음
- 재미 기준: 미정   ← 플레이어가 가장 신나야 하는 순간 1~2개

## 그림 · 소리
- 그림 명령: 미정   ← `없음`이면 사람이 그린다
- 그림 원본 폴더: 미정
- 스타일 기준: 미정   ← 등신 · 색 수 · 도트 여부, 기준 그림
- 캐릭터 동작 목록: 미정
- 변형 그림(옷 · 진화 등): 미정
- 효과 · 아이콘: 미정
- 홍보 · 뽑기 배너: 미정
- 효과음 도구 · 형식: 미정
- 캐릭터 등록 위치: 미정   ← 코드 · 표 · 관련 테스트

## UI
- 기준 문서: docs/UI-STYLE.md   ← 파일이 없으면 /appgongbang-ui-style이 만든다
- 기준 그림: 미정
- 기준 크기: 미정   ← 1920×1080 가로 등
- 시안 폴더: docs/ui/mockups/
- UI 검토 기록: docs/reviews/ui/
- 시안 명령: 「그림 명령」과 같음   ← `없음`이면 사람이 시안을 넣거나 기준 문서로만 본다
- 화면 찍기 명령: 미정
- 누른 채 찍기: 미정   ← 켜진 버튼을 모두 누른 채 <이름>_press.png와 buttons.txt를 내는 방법(appgongbang-screen-review), `없음`이면 눌림은 코드로만 본다
- 화면 짝: 미정   ← 캡처 이름 · 시안 · 결과 이름 표 파일(appgongbang-screen-review --pairs)
- 기준선 스크립트: 없음   ← 시안 · 캡처에 같은 칸을 그리는 스크립트가 있으면 경로
- 공용 부품 위치: 미정
- 글자 · 여백 규칙: 미정
- 글꼴: 상업 사용 무료(OFL · Apache 2.0)만
- 통과 기준: 9.0 이상 · 높음 0 · 중간 2 이하
