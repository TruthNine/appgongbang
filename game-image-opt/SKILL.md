---
name: game-image-opt
description: game-project.md가 있는 게임 프로젝트에서 게임 그림(텍스처 · 스프라이트)을 최적화할 때 — 그림 목록 · 용량, 플랫폼별 가져오기 설정(Android ASTC 블록 · iOS 압축, 최대 크기, 밉맵, Read/Write, 필터, sRGB, 압축 빠진 그림), 실제 그려지는 크기보다 큰 상한, 로딩 · 해제 구조(Resources · Addressables · 직접 참조, 캐시, UnloadUnusedAssets), 아틀라스 후보, 빌드 용량(ABI별)에서 그림 비율. 점검 뒤 고른 것만 적용. /game-image-opt [점검|적용], "그림 최적화해줘", "텍스처 설정 봐줘", "APK에서 그림이 왜 커?", "ASTC 뭐로 해?". slime-life는 game-project.md 대신 CLAUDE.md · docs/를 읽는다.
---

# 게임 그림 최적화

먼저 `game-project.md`를 읽는다. 없으면 `/game-setup`부터(slime-life는 `CLAUDE.md`, `docs/`를 대신 읽는다). 「엔진」 · 「작업 폴더」 · 「빌드」 · 「앱 id」 · 「adb」 · 「전체 리뷰」 칸을 쓴다. 칸이 `미정`이면 필요할 때 물어 파일에 채운다. 안내 · 결과는 전부 한국어. **1~6절은 읽기만 한다.** 그림 · 설정 · 코드를 바꾸는 것은 7절에서 사용자가 고른 것뿐.

## 1. 그림 목록
- 「작업 폴더」 아래 그림 파일(`png` · `jpg` · `psd` · `tga` · `webp`)을 모두 센다. 패키지 · 플러그인 · `Library/`는 뺀다.
- 표: `| 폴더 | 종류(아이콘 · 초상화 · 배경 · 일러스트 · UI 부품 · 효과) | 개수 | 원본 용량 | 가장 큰 해상도 |`. 종류는 폴더 · 파일 이름으로 정하고, 모르면 `기타`.
- 원본 용량 상위 10개를 따로 적는다(경로 · 해상도 · 용량).

## 2. 가져오기 설정 집계
- **Unity**: 각 그림의 `.meta`에서 `textureType` · `spriteMode` · `mipmaps.enableMipMap` · `isReadable` · `filterMode` · `sRGBTexture` · `maxTextureSize`, 그리고 `platformSettings`의 `buildTarget`(DefaultTexturePlatform · Android · iPhone)마다 `overridden` · `maxTextureSize` · `textureFormat` · `textureCompression`을 읽는다.
- **다른 엔진**: Godot `.import`, Unreal 텍스처 에셋 등 — 칸만 두고 `미점검(엔진 미지원)`으로 적는다.
- 덮어쓰기(`overridden: 1`)가 있는 플랫폼은 그 칸의 상한 · 형식이 실제 값이다. 기본 칸만 줄여 놓고 Android 덮어쓰기는 2048인 경우를 따로 적는다.
- 묶어서 센다(형식별 · 최대 크기별 · 밉맵 켬/끔 · Read/Write 켬 · 필터 · sRGB). 아래는 그림 경로를 모두 적는다:
  - Android · iOS 덮어쓰기가 없거나 압축이 꺼진(`textureCompression: 0`, RGBA32 등) 그림
  - 2D UI · 스프라이트인데 밉맵이 켜진 그림, 이유 없이 Read/Write가 켜진 그림(코드에서 `GetPixels` 등을 쓰면 예외)
  - 노멀 · 마스크 같은 데이터 그림인데 sRGB가 켜진 그림

## 3. 실제 크기 대비 상한
- 그림을 쓰는 곳(프리팹 · 씬 · 코드의 `sizeDelta` · `RectTransform` · 기준 해상도)에서 화면에 그려지는 가장 큰 픽셀 크기를 찾는다. 「UI」의 기준 크기와 시험 기기 해상도로 환산한다.
- 상한이 그려지는 크기의 2배를 넘으면 **너무 큼**. 계산 GPU 메모리(가로 × 세로 × bpp, 밉맵이면 × 1.33)로 아낄 양을 적는다.
- 쓰는 곳을 못 찾은 그림은 `사용처 미확인` — 지울 후보로 단정하지 않는다.

**출발점 수치**(고정 규칙이 아니다 — 게임 화면 · 기기에 맞춰 바꾼다):
| 종류 | 최대 크기 | Android ASTC | 밉맵 |
|---|---|---|---|
| 아이콘 | 256 | 4×4~6×6 | 끔 |
| UI 부품 | 그려지는 크기 | 4×4~6×6 | 끔 |
| 초상화 | 1024 | 6×6 | 끔 |
| 배경 | 2048 | 6×6~8×8 | 끔(2D) |
| 큰 일러스트 | 2048 | 6×6~8×8 | 끔(2D) |
글자 · 가는 선이 많은 UI는 작은 블록(4×4), 그라데이션이 넓은 그림은 큰 블록에서 띠가 생기는지 눈으로 본다. iOS도 ASTC를 쓴다(옛 기기 대상이면 PVRTC 여부를 묻는다).

## 4. 로딩 · 해제 구조 (`git grep`, 읽기만)
- 불러오는 방식: `Resources.Load` · `Addressables.LoadAssetAsync` · 직렬화 필드 직접 참조 · `Sprite.Create` · `new Texture2D` 수와 위치(`file:line`).
- 캐시: 같은 그림을 부를 때마다 새로 만드는 곳, 캐시는 있는데 비우는 곳이 없는 곳.
- 해제: `Resources.UnloadUnusedAssets` · `UnloadAsset` · `Addressables.Release` · `Destroy`(텍스처 · 스프라이트) 호출 위치. 화면 전환(씬 로드 · 창 닫기) 때 불리는지 흐름을 따라간다.
- `Resources/` 폴더 안 그림은 안 써도 빌드에 다 들어간다 — 용량과 함께 적는다.

## 5. 아틀라스 후보
- 묶는 기준: **같은 화면에 함께 뜨는 작은 UI · 아이콘**. 화면별로 묶음 표를 만든다(그림 수 · 예상 아틀라스 크기).
- 빼는 기준: 1024 이상 큰 일러스트 · 배경, 한 화면에만 잠깐 뜨는 큰 그림, 이미 아틀라스에 든 것(`.spriteatlas` · `.spriteatlasv2`를 읽어 확인).
- 실제 작업은 안내만: Unity는 `unity:manage-sprite-atlas`(아틀라스 만들기 · 묶기), `unity:sprite-editor`(자르기 · 피벗).

## 6. 빌드 용량
- 최근 빌드 APK(「빌드」 칸 경로, 없으면 `pm path <앱 id>`로 받은 `base.apk`)를 zip 목록으로 `lib/<ABI>/` · `assets/bin/Data`(sharedassets · resources) · 기타로 묶는다. 휴대폰에서 안 쓰는 ABI(x86_64 등)는 따로 표시.
- 그림 비율: 빌드 로그(`Editor.log`의 Build Report, Textures 줄)가 있으면 그것, 없으면 `미측정`. 짐작으로 채우지 않는다.

## 7. 개선안 · 적용
보고서를 `<전체 리뷰>/<YYYY-MM-DD>/그림최적화.md`에 쓴다(slime-life는 `Review/perf/<YYYY-MM-DD>-image.md`). 커밋하지 않는다.
```
# 그림 최적화 (<YYYY-MM-DD>)
그림 <N>개 · 원본 <MB>   APK <MB>(그림 <MB · %> 또는 미측정)
## 목록 · 설정 집계 · 너무 큰 상한 · 로딩/해제 · 아틀라스 후보 · 빌드 용량
## 개선안 (효과 순)  | 순위 | 할 것 | 대상 수 | 예상 절감(APK · GPU 메모리) | 위험 | 작업 크기 |
```
- 개선안은 예상 절감이 큰 순서로 5개까지 보여 주고 AskUserQuestion(multiSelect)으로 고르게 한다. 고른 것만 적용한다.
- 적용 전에 `/game-perf 용량`과 `/game-perf 메모리`로 잰다. 적용은 브랜치에서, 설정 변경은 `.meta`를 직접 고치거나 편집기 스크립트로 한 번에. 적용 뒤 테스트 → `/game-apk`로 설치 → `/game-perf 전후 <이전 보고서>`. 화질은 사용자가 폰에서 눈으로 확인한다.
- 다른 세션이 같은 그림을 고치는 중이면 적용하지 않고 보고서만 남긴다.
