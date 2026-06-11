# MASKGEN Manual Site v2105 Style

MASKLESS LITHO v2.1 매뉴얼 사이트와 같은 레이아웃/톤으로 만든 MASKGEN Unified 원페이지 운용 매뉴얼입니다.

- 기준 디자인: `C:\GitProjects\MASKLESSLITHO\manual_site_v2105`
- 출력 HTML: `index.html`
- 빌드 스크립트: `build_manual_site.py`
- 이미지 자산: `assets/img`
- 기존 문서 보존: `..\MASKGEN_운영_매뉴얼.html`

## Build

```powershell
cd C:\GitProjects\MASKGEN\MASKGEN\docs\manual_site_v2105
python build_manual_site.py
```

정적 사이트이므로 `index.html`과 `assets/img`만으로 열 수 있습니다.

## Notes

- 새 스크린샷을 촬영하지 않고 기존 `docs/manual_assets` PNG를 복사해 사용했습니다.
- 내용은 현재 MASKGEN 코드의 UI 라벨과 기존 운영 매뉴얼을 기준으로 재구성했습니다.
- 앱 코드나 기존 HTML 매뉴얼은 수정하지 않습니다.
