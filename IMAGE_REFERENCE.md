# MASKGEN Manual Site Image Reference

| Image | Manual section | 설명 포인트 |
|---|---|---|
| `main_overview.png` | Home, Main Window | MASKGEN 전체 UI, 좌측 설정/측정 패널과 우측 Mask Grid 배치 |
| `display_panel.png` | Display/Grid | DLP 또는 보조 모니터 선택과 `Apply Monitor` 흐름 |
| `grid_panel.png` | Display/Grid | `X points`, `Y points`, 원형 측정 지름, `Apply Grid` |
| `manual_mode_panel.png` | Manual Mode | 선택 cell gray 직접 조정, Apply/Export/Interpolate/Save/Load |
| `mask_grid_panel.png` | Display/Grid | 셀별 버튼과 저장된 gray 값 확인 |
| `auto_mode_panel_top.png` | Auto Mode | Backend, Wavelength, Scan time, Closed-loop time, Projector settle, Connect |
| `auto_mode_panel_bottom.png` | Calibration LUT | LUT Setup, Target, True MASK 검증 버튼 영역 |
| `target_preview.png` | Preview Target DATA | Target gray map과 예측 power map |
| `target_data_panel.png` | Preview Target DATA | 셀별 gray table과 hover inspection |
| `interpolation_2d.png` | Interpolation | Source preview와 Interpolated preview 2D 비교 |
| `interpolation_3d.png` | Interpolation | Source 3D와 Interpolated 3D 표면 비교 |
| `verification_preview.png` | True MASK Verification | Verified power map, interpolated verification preview, 검증 결과 확인 |
| `icon_preview.png` | Assets | 앱 아이콘 자산, 현재 사이트 본문에는 직접 사용하지 않음 |
| `auto_mode_panel.png` | Assets | Auto Mode 전체 원본 캡처, 본문에서는 상/하단 분할 이미지를 사용 |

주의: 이 사이트는 기존 `docs/manual_assets` 이미지를 사용합니다. UI가 바뀌면 `assets/img`의 PNG를 갱신한 뒤 `python build_manual_site.py`를 다시 실행하세요.
