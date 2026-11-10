# 시트 프롬프트 틀

`< >`는 기준 문서 수치로 채운다. 안 쓰는 부품은 빼고 필요한 것을 더한다. 영어로 넘긴다.
부품 숫자는 시트 안 비율 예시다. 시트에서는 크게 뽑고, 게임에서는 기준 문서 크기로 쓴다.

## 부품 시트
```
Using the attached UI mockup as the style reference (<방향 한 줄>), draw a UI KIT SHEET: one image, solid pure magenta background (#FF00FF) everywhere outside the parts, NO text anywhere, NO icons inside the parts unless listed. Every part is separated by at least 40px of magenta. All parts share EXACTLY the same style: same corner radius (<px> for panels, fully round for pills), same <px> border (<색>), same soft shadow (<색 · 투명도 · 거리>), same face colors (<색>). No transparency except the shadow; panels are opaque.

Lay out in a grid, left to right, top to bottom, exactly these <N> parts:
1. Large panel 600x360.
2. Small card 260x200 (same as panel, smaller).
3. Header tag 360x80: <모양 · 색>, no text.
4. Primary CTA button 420x120: <색>, bottom lip <색 · px>, rounded <px>.
5. Secondary button 300x96: <색>, bottom lip <색 · px>.
6. Disabled button 300x96: <색>, no gloss.
7. Tab OFF 220x72 and 8. Tab ON 220x72.
9. Currency pill 240x64.
10. Round plus button 56x56.
11. Progress bar track 400x32 and 12. fill 400x24.
13. Tile 150x150.
14. Close button 88x88 and 15. notification dot 40x40.

Clean vector-like edges, no noise, no texture except the subtle gradient. Output size about 2048x2048.
```

## 아이콘 시트
```
Using the attached UI mockup as the exact style reference, draw an ICON SHEET in exactly that icon style: <그림체: 예) smooth illustrated game icons, soft shading, bright colors, 3/4 view>, clean edges, no text, no frames, no background plates.

Solid pure magenta background (#FF00FF) everywhere. <C> columns x <R> rows grid, each icon centered in its own 256x256 cell, icon fills about 80% of the cell, at least 40px magenta between icons. Order left to right, top to bottom:
Row 1: <아이콘 이름들>
Row 2: <아이콘 이름들>

Output about <C×256>x<R×256>. No shadows outside icons, no magenta inside icons.
```

## 화면 시안
```
You are redesigning ONE screen of a <방향> (<크기>) game. Attached images:
1) <통과한 시안 또는 기준 그림> = the APPROVED style of this game. Copy its UI kit EXACTLY: <머리표 · 재화 · 닫기 · 판 · 탭 · CTA · 글자를 수치와 함께>. <쓰지 않는 것>. Background art and characters stay <그림체>.
2) <지금 화면 파일> = the CURRENT "<화면 이름>" screen. Keep ALL of its content and functions (every text, number, button, icon, character art), only restyle and tidy the layout to match image 1:
- <영역별 내용과 글자>
Text spelled exactly as in image 2. Consistent spacing on a <격자>px grid, aligned columns, text <최소>px or larger.
Output: a single <크기> screenshot mockup, clean, high quality. Save it as <이름>.png in the current directory.
```
