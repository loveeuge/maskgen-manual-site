from __future__ import annotations

from pathlib import Path
from textwrap import dedent


ROOT = Path(__file__).resolve().parent


def png_size(src: str) -> tuple[int, int] | None:
    path = ROOT / "assets" / "img" / src
    if not path.exists():
        return None
    data = path.read_bytes()
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")


def figure_width(src: str) -> int:
    size = png_size(src)
    if size is None:
        return 720
    width, height = size
    if height / max(width, 1) > 1.55:
        return max(320, min(440, int(width * 1.35)))
    return max(420, min(780, int(width * 1.25)))


NAV = [
    ("home", "Home"),
    ("quick-start", "Quick Start"),
    ("safety", "Safety"),
    ("install-run", "Install/Run"),
    ("main-window", "Main Window"),
    ("display-grid", "Display/Grid"),
    ("manual-mode", "Manual Mode"),
    ("auto-mode", "Auto Mode"),
    ("calibration-lut", "Calibration LUT"),
    ("lut-import-export", "LUT Import/Export"),
    ("target-png", "Target PNG"),
    ("interpolation", "Interpolation"),
    ("target-data", "Preview Target DATA"),
    ("true-mask-verification", "True MASK Verification"),
    ("true-mask-refine", "True MASK Refine"),
    ("thorlabs", "Thorlabs Power Meter"),
    ("data-paths", "Data Paths"),
    ("troubleshooting", "Troubleshooting"),
    ("release-notes", "Release Notes"),
]


def fig(src: str, caption: str, alt: str | None = None) -> str:
    width = figure_width(src)
    return (
        f'<figure class="manual-figure" style="--figure-width:{width}px">'
        f'<img src="assets/img/{src}" alt="{alt or caption}" loading="lazy">'
        f"<figcaption>{caption}</figcaption>"
        "</figure>"
    )


def tabs(section_id: str, items: list[tuple[str, str]]) -> str:
    buttons: list[str] = []
    panels: list[str] = []
    for index, (label, html) in enumerate(items):
        active = " active" if index == 0 else ""
        selected = "true" if index == 0 else "false"
        panel_id = f"{section_id}-tab-{index}"
        buttons.append(
            f'<button class="tab-button{active}" type="button" role="tab" '
            f'aria-selected="{selected}" data-tab-target="{panel_id}">{label}</button>'
        )
        panels.append(
            f'<div class="tab-panel{active}" id="{panel_id}" role="tabpanel">'
            f"{dedent(html).strip()}</div>"
        )
    return (
        '<div class="tabs"><div class="tab-list" role="tablist">'
        + "".join(buttons)
        + "</div>"
        + "".join(panels)
        + "</div>"
    )


def section(
    section_id: str,
    number: int,
    title: str,
    intro: str,
    body: str,
    badge: str | None = None,
) -> str:
    badge_html = f'<span class="section-badge">{badge}</span>' if badge else ""
    return dedent(
        f"""
        <section id="{section_id}" class="manual-section">
          <div class="section-kicker">{number:02d}</div>
          <div class="section-title-row"><h2>{title}</h2>{badge_html}</div>
          <p class="section-intro">{intro}</p>
          {dedent(body).strip()}
        </section>
        """
    ).strip()


SECTIONS = [
    section(
        "home",
        1,
        "MASKGEN Unified",
        "DLP 그레이스케일 마스크를 만들고, Thorlabs 파워미터로 측정·보정·검증하는 운용 매뉴얼입니다.",
        f"""
        <div class="hero-grid">
          <div class="hero-copy">
            <div class="badges">
              <span>Build: MASKGEN.exe</span>
              <span>Grayscale flattening mask</span>
              <span>Thorlabs TLPMX / Simulation</span>
              <span>True MASK Verification</span>
            </div>
            <h1>측정값으로 마스크를 만들고, 만든 마스크를 다시 측정해 평탄화를 확인합니다.</h1>
            <p>MASKGEN은 DLP 또는 보조 프로젝션 출력에 사용할 그레이스케일 보정 마스크를 생성하는 통합 프로그램입니다. 기본 흐름은 grid 설정, 자동 측정, LUT 기반 target 계산, PNG 보간, True MASK 검증 순서입니다.</p>
            <div class="hero-actions"><a href="#quick-start">빠른 시작</a><a class="secondary-action" href="#true-mask-verification">검증 흐름</a></div>
            <div class="callout"><strong>기준:</strong> 현재 worktree의 <code>README.md</code>, <code>ui/main_layout.py</code>, <code>windows/main_window.py</code>, <code>logic/thorlabs_pm.py</code>, <code>interpolation_prototype/app.py</code>와 기존 MASKGEN 스크린샷을 기준으로 작성했습니다.</div>
          </div>
          {fig("main_overview.png", "MASKGEN 메인 화면입니다. 왼쪽은 Display/Grid/Manual/Auto 패널, 오른쪽은 셀별 Mask Grid 버튼 영역입니다.")}
        </div>
        """,
        "operator manual",
    ),
    section(
        "quick-start",
        2,
        "Quick Start",
        "장비 연결부터 최종 PNG 검증까지 한 번에 따라갈 수 있는 표준 흐름입니다.",
        tabs(
            "quick-start",
            [
                (
                    "표준 운용 10단계",
                    """
                    <ol>
                      <li><code>dist\\MASKGEN\\MASKGEN.exe</code>를 실행합니다.</li>
                      <li><code>Display</code>에서 DLP 또는 보조 모니터를 선택하고 <code>Apply Monitor</code>를 누릅니다.</li>
                      <li><code>Grid</code>에서 <code>X points</code>, <code>Y points</code>, 원형 측정 지름을 설정하고 <code>Apply Grid</code>를 누릅니다.</li>
                      <li><code>Auto Mode</code>에서 <code>Backend</code>, <code>Wavelength</code>, <code>Scan time</code>, <code>Projector settle</code>을 확인합니다.</li>
                      <li><code>Connect</code>를 눌러 Thorlabs TLPMX 또는 Simulation 백엔드에 연결합니다.</li>
                      <li><code>Start Auto</code>로 기준 광량 grid를 측정합니다.</li>
                      <li>필요하면 <code>Start LUT</code>로 Gray별 Calibration LUT를 측정하거나 기존 LUT를 import합니다.</li>
                      <li><code>Target</code>에 목표 광량을 넣고 <code>Preview Target DATA</code>로 셀별 Gray를 확인합니다.</li>
                      <li><code>Generate Target PNG</code> 또는 <code>Interpolate PNG</code>로 최종 마스크 이미지를 저장합니다.</li>
                      <li><code>MASK 검증 시작</code> 또는 보간 창의 <code>검증 측정</code>으로 만든 마스크를 DLP에 띄우고 전체 grid를 다시 측정합니다.</li>
                    </ol>
                    """,
                ),
                (
                    "현장 체크",
                    """
                    <ul>
                      <li>DLP 출력 대상이 작업자 모니터가 아니라 실제 DLP/프로젝터인지 확인합니다.</li>
                      <li>센서 위치는 grid cell 중심을 기준으로 반복 측정해도 흔들리지 않는 위치에 고정합니다.</li>
                      <li>측정값이 튀면 <code>Scan time</code>과 <code>Projector settle</code>을 먼저 늘립니다.</li>
                      <li>실장비가 없을 때는 <code>Simulation</code> 백엔드로 UI 흐름과 파일 생성만 검증할 수 있습니다.</li>
                    </ul>
                    """,
                ),
            ],
        ),
    ),
    section(
        "safety",
        3,
        "Safety",
        "DLP 출력과 파워미터 측정은 실제 광학계 상태에 직접 영향을 받습니다. 안전과 데이터 신뢰도를 함께 확인해야 합니다.",
        tabs(
            "safety",
            [
                (
                    "DLP/광학 안전",
                    """
                    <ul>
                      <li>프로젝션 창이 의도한 DLP monitor에 떠 있는지 확인한 뒤 측정을 시작합니다.</li>
                      <li>측정 중에는 센서, 광학계, DLP 위치를 움직이지 않습니다.</li>
                      <li>고출력 광원이나 UV 광원이 연결된 장비에서는 보호구와 차광 조건을 먼저 확인합니다.</li>
                      <li><code>Stop</code>은 진행 중인 자동 측정을 중지하는 용도입니다. 중지 후에는 화면과 상태 메시지를 확인합니다.</li>
                    </ul>
                    """,
                ),
                (
                    "데이터 신뢰도",
                    """
                    <ul>
                      <li>한 셀만 비정상적으로 튀면 센서 위치, DLP 전환 지연, 먼지/반사, 광학 outlier를 먼저 의심합니다.</li>
                      <li>본체 화면의 값이 안정적인데 로그 raw sample이 흔들리면 앱의 샘플링 시간과 본체 표시 평균 방식이 다를 수 있습니다.</li>
                      <li>검증 판단은 단일 sample보다 평균, CV, 균일도, 편차폭을 함께 보는 것이 안전합니다.</li>
                      <li>비교 기준이 필요하면 <code>Start Auto</code> 기준 grid를 먼저 측정한 뒤 True MASK 검증을 실행합니다.</li>
                    </ul>
                    """,
                ),
            ],
        ),
    ),
    section(
        "install-run",
        4,
        "Install/Run",
        "배포본 실행, 개발 환경 실행, 빌드 명령을 구분합니다. 자동 측정은 Thorlabs OPM/TLPMX 드라이버 설치 상태의 영향을 받습니다.",
        tabs(
            "install-run",
            [
                (
                    "배포본 실행",
                    """
                    <pre><code>cd C:\\GitProjects\\MASKGEN\\MASKGEN
dist\\MASKGEN\\MASKGEN.exe</code></pre>
                    <p>현재 배포 구조는 <code>dist\\MASKGEN\\MASKGEN.exe</code> 기준입니다. 다른 PC로 옮길 때는 <code>dist\\MASKGEN</code> 폴더 전체를 함께 전달하는 것이 안전합니다.</p>
                    """,
                ),
                (
                    "소스 실행",
                    """
                    <pre><code>cd C:\\GitProjects\\MASKGEN\\MASKGEN
python main.py</code></pre>
                    <p>개발 환경에서는 <code>requirements.txt</code>의 PySide6, numpy, scipy, pillow, matplotlib, openpyxl 등이 필요합니다.</p>
                    """,
                ),
                (
                    "빌드",
                    """
                    <pre><code>cd C:\\GitProjects\\MASKGEN\\MASKGEN
.\\build_exe.bat</code></pre>
                    <p>빌드 결과는 <code>dist\\MASKGEN</code> 아래에 생성됩니다. 앱 코드가 아니라 매뉴얼만 수정할 때는 빌드가 필요하지 않습니다.</p>
                    """,
                ),
            ],
        ),
    ),
    section(
        "main-window",
        5,
        "Main Window",
        "메인 창은 monitor 선택, grid 구성, 수동 gray 편집, 자동 측정, LUT, True MASK 검증을 한 화면에 배치합니다.",
        f"""
        <div class="table-wrap"><table>
          <thead><tr><th>영역</th><th>무엇을 하나</th><th>확인할 점</th></tr></thead>
          <tbody>
            <tr><td><code>Display</code></td><td>DLP 출력 monitor 선택</td><td><code>Apply Monitor</code> 후 선택 monitor가 유지되는지 확인</td></tr>
            <tr><td><code>Grid</code></td><td>X/Y 포인트와 원형 측정 지름 설정</td><td>셀 수 변경 후 <code>Apply Grid</code> 필요</td></tr>
            <tr><td><code>Manual Mode</code></td><td>선택 셀 gray 직접 편집</td><td>Apply, Export, Interpolate, Save/Load</td></tr>
            <tr><td><code>Mask Grid</code></td><td>셀 버튼과 저장된 gray 확인</td><td>괄호 안 숫자는 현재 gray 값</td></tr>
            <tr><td><code>Auto Mode</code></td><td>Thorlabs 연결, 자동 측정, LUT, 검증</td><td>측정 시간과 검증 조건을 분리해 설정</td></tr>
          </tbody>
        </table></div>
        {fig("main_overview.png", "메인 창 전체 예시입니다. 좌측 패널에서 조건을 정하고, 우측 grid에서 셀별 gray 상태를 확인합니다.")}
        """,
    ),
    section(
        "display-grid",
        6,
        "Display/Grid",
        "DLP 출력 위치와 측정 grid를 먼저 고정해야 자동 측정과 검증 결과가 같은 좌표계를 공유합니다.",
        tabs(
            "display-grid",
            [
                (
                    "Display",
                    f"""
                    <ul>
                      <li><code>Monitor</code>: 현재 PC에 연결된 display 중 DLP로 사용할 monitor를 선택합니다.</li>
                      <li><code>Apply Monitor</code>: 선택 monitor를 실제 projection target으로 적용합니다.</li>
                      <li>두 번째 monitor 또는 DLP가 연결되지 않으면 projection 검증이 제한됩니다.</li>
                    </ul>
                    {fig("display_panel.png", "Display 패널입니다. 보정 마스크를 띄울 대상 monitor를 선택합니다.")}
                    """,
                ),
                (
                    "Grid",
                    f"""
                    <ul>
                      <li><code>X points</code>, <code>Y points</code>: 측정할 셀 개수입니다.</li>
                      <li><code>Circle diameter</code>: 각 cell에 표시되는 원형 측정 spot의 크기입니다.</li>
                      <li><code>Apply Grid</code> 후 grid 버튼과 자동 측정 포인트 수가 갱신됩니다.</li>
                    </ul>
                    {fig("grid_panel.png", "Grid 패널입니다. 셀 개수와 원형 측정 지름을 정의합니다.")}
                    """,
                ),
                (
                    "Mask Grid",
                    f"""
                    <ul>
                      <li>오른쪽 버튼 하나가 하나의 측정 cell입니다.</li>
                      <li>버튼 텍스트의 괄호 안 숫자는 해당 cell에 저장된 Gray 값입니다.</li>
                      <li>Manual Mode에서 <code>Prev</code>, <code>Next</code> 또는 grid 버튼 클릭으로 셀을 이동합니다.</li>
                    </ul>
                    {fig("mask_grid_panel.png", "Mask Grid 영역입니다. 각 버튼은 한 측정 셀을 의미합니다.")}
                    """,
                ),
            ],
        ),
    ),
    section(
        "manual-mode",
        7,
        "Manual Mode",
        "각 셀의 gray 값을 직접 넣어 마스크를 구성하는 방식입니다. 자동 측정 없이 간단한 패턴 확인이나 수동 보정에 사용합니다.",
        f"""
        <div class="hero-grid compact">
          <div>
            <ol>
              <li>grid 버튼 또는 <code>Prev</code>/<code>Next</code>로 셀을 선택합니다.</li>
              <li><code>Grayscale</code> slider 또는 spinbox로 값을 조정합니다.</li>
              <li><code>Apply</code>를 눌러 선택 셀에 값을 저장합니다.</li>
              <li><code>Export CSV</code>로 현재 grid를 저장하거나 <code>Interpolate</code>로 보간 창을 엽니다.</li>
              <li><code>Save</code>/<code>Load</code>로 작업 상태를 저장하거나 다시 불러옵니다.</li>
            </ol>
            <div class="callout"><strong>팁:</strong> Manual Mode는 gray 값을 직접 만지는 기능이고, 광량 기반 평탄화는 Auto Mode와 Calibration LUT를 통해 더 정확하게 진행합니다.</div>
          </div>
          {fig("manual_mode_panel.png", "Manual Mode 패널입니다. 선택한 셀의 Gray 값을 직접 조정합니다.")}
        </div>
        """,
    ),
    section(
        "auto-mode",
        8,
        "Auto Mode",
        "Auto Mode는 파워미터 연결, 기준 grid 측정, LUT sweep, 목표 PNG 생성, True MASK 검증을 담당합니다.",
        tabs(
            "auto-mode",
            [
                (
                    "연결/측정 조건",
                    f"""
                    <ul>
                      <li><code>Backend</code>: <code>Auto</code>, <code>Thorlabs TLPMX</code>, <code>Simulation</code> 중 선택합니다.</li>
                      <li><code>Wavelength</code>: 센서 보정에 사용할 파장입니다. 기본값은 405.0 nm입니다.</li>
                      <li><code>Scan time</code>: LUT sweep 또는 기본 grid scan에서 셀당 측정 시간입니다.</li>
                      <li><code>Closed-loop time</code>: 정밀 자동 보정이나 검증 재측정에서 셀당 측정 시간입니다.</li>
                      <li><code>Projector settle</code>: 패턴이 바뀐 뒤 DLP가 안정화될 때까지 기다리는 시간입니다.</li>
                    </ul>
                    {fig("auto_mode_panel_top.png", "Auto Mode 상단입니다. Backend, Wavelength, Scan time, Closed-loop time, Projector settle, Connect/Disconnect를 설정합니다.")}
                    """,
                ),
                (
                    "Start Auto",
                    """
                    <ol>
                      <li><code>Connect</code>로 파워미터 백엔드에 연결합니다.</li>
                      <li><code>Start Auto</code>를 실행하면 현재 grid를 기준으로 각 셀을 순서대로 측정합니다.</li>
                      <li>각 cell 표시 후 <code>Projector settle</code>만큼 대기하고, <code>Scan time</code> 동안 샘플을 읽습니다.</li>
                      <li>측정 로그에는 raw samples, selected values, mean power가 기록됩니다.</li>
                      <li>완료된 기준 grid는 이후 True MASK 검증의 보정 전후 비교 기준으로도 사용됩니다.</li>
                    </ol>
                    <div class="callout"><strong>측정값이 흔들릴 때:</strong> raw sample 범위가 넓으면 센서 고정, 외란광, DLP 안정화 시간, scan time을 먼저 확인하세요.</div>
                    """,
                ),
                (
                    "Status/Log",
                    """
                    <ul>
                      <li><code>Measurement Status</code>: State, Device, Wavelength, Progress, Gray, Live power, Cell을 표시합니다.</li>
                      <li><code>Measurement Log</code>: 셀별 sample 수, 선택된 sample, 대표 power를 남깁니다.</li>
                      <li>연결 후 UI 폭이 변하는 현상은 status label이 길어질 때 생길 수 있으므로, 문서에서는 Device/State가 길어질 수 있음을 안내합니다.</li>
                    </ul>
                    """,
                ),
            ],
        ),
    ),
    section(
        "calibration-lut",
        9,
        "Calibration LUT",
        "LUT는 Look-Up Table의 약자입니다. MASKGEN에서는 각 cell의 gray 값과 실제 광량의 관계표를 의미합니다.",
        tabs(
            "calibration-lut",
            [
                (
                    "항목 의미",
                    """
                    <div class="table-wrap"><table>
                      <thead><tr><th>항목</th><th>의미</th><th>운용 포인트</th></tr></thead>
                      <tbody>
                        <tr><td><code>Gray start</code></td><td>LUT 측정을 시작할 최소 gray</td><td>예: 130</td></tr>
                        <tr><td><code>Gray end</code></td><td>LUT 측정을 끝낼 최대 gray</td><td>예: 255</td></tr>
                        <tr><td><code>Gray step</code></td><td>gray를 몇 단위로 올려 측정할지</td><td>step이 작을수록 정밀하지만 오래 걸림</td></tr>
                        <tr><td><code>Preview gray</code></td><td>2D/3D Preview로 볼 gray slice</td><td>LUT 완료 후 선택 가능</td></tr>
                        <tr><td><code>Points / cell</code></td><td>셀 하나에서 측정할 gray 포인트 수</td><td>start/end/step으로 자동 계산</td></tr>
                        <tr><td><code>Total points</code></td><td>전체 측정 포인트 수</td><td>grid 수 × points/cell</td></tr>
                        <tr><td><code>Target range</code></td><td>현재 LUT로 만들 수 있는 목표 광량 범위</td><td>import 또는 sweep 후 갱신</td></tr>
                      </tbody>
                    </table></div>
                    """,
                ),
                (
                    "LUT Sweep",
                    f"""
                    <ol>
                      <li><code>Backend</code>와 <code>Wavelength</code>를 설정하고 <code>Connect</code>를 누릅니다.</li>
                      <li><code>Gray start</code>, <code>Gray end</code>, <code>Gray step</code>을 입력합니다.</li>
                      <li><code>Points / cell</code>과 <code>Total points</code>로 예상 측정량을 확인합니다.</li>
                      <li><code>Start LUT</code>로 전체 sweep을 시작합니다.</li>
                      <li>완료 후 <code>Target range</code>, <code>Recommended target</code>, <code>Preview gray</code>가 갱신됩니다.</li>
                    </ol>
                    {fig("auto_mode_panel_bottom.png", "Auto Mode 하단입니다. LUT Setup, Target, True MASK 검증 관련 버튼이 모여 있습니다.")}
                    """,
                ),
                (
                    "대표값 계산",
                    """
                    <ul>
                      <li>각 포인트는 projection 후 안정화 시간을 기다린 다음 여러 sample을 읽습니다.</li>
                      <li>현재 구현은 scan sample 중 상위 25% 평균을 대표값으로 사용합니다.</li>
                      <li>이는 DLP 전환 직후 낮게 잡힌 값이나 순간 노이즈의 영향을 줄이기 위한 방식입니다.</li>
                      <li>측정 편차가 크면 <code>Scan time</code>과 <code>Projector settle</code>을 늘려 대표값을 안정화합니다.</li>
                    </ul>
                    """,
                ),
            ],
        ),
    ),
    section(
        "lut-import-export",
        10,
        "LUT Import/Export",
        "LUT 측정 결과는 CSV 또는 Excel로 저장하고, 나중에 같은 조건에서 다시 불러와 Target PNG 계산에 사용할 수 있습니다.",
        tabs(
            "lut-import-export",
            [
                (
                    "Import",
                    """
                    <ol>
                      <li><code>Import CSV</code> 또는 <code>Import Excel</code>을 누릅니다.</li>
                      <li>기존 LUT 파일을 선택합니다.</li>
                      <li>불러온 LUT의 grid 크기가 현재 설정과 다르면 프로그램이 grid 크기를 자동으로 맞춥니다.</li>
                      <li>Import 후 <code>Target range</code>, <code>Recommended target</code>, <code>Preview gray</code>가 갱신됩니다.</li>
                    </ol>
                    """,
                ),
                (
                    "Export",
                    """
                    <ol>
                      <li>LUT 측정이 끝난 뒤 <code>Export CSV</code> 또는 <code>Export Excel</code>을 누릅니다.</li>
                      <li>기본 제안 파일명은 <code>maskgen_calibration.csv</code>, <code>maskgen_calibration.xlsx</code>입니다.</li>
                      <li>현재 export 단위는 <code>uW</code>입니다.</li>
                    </ol>
                    """,
                ),
                (
                    "파일 구조",
                    """
                    <div class="table-wrap"><table>
                      <thead><tr><th>형식</th><th>구조</th><th>비고</th></tr></thead>
                      <tbody>
                        <tr><td>Calibration CSV</td><td><code>row</code>, <code>col</code>, <code>gray_130_uW</code>, <code>gray_135_uW</code> ...</td><td>UTF-8 BOM CSV</td></tr>
                        <tr><td>Calibration Excel</td><td><code>Summary</code>, <code>Meta</code>, <code>gray_XXX</code> 시트</td><td>요약, 메타, gray별 2D grid</td></tr>
                      </tbody>
                    </table></div>
                    """,
                ),
            ],
        ),
    ),
    section(
        "target-png",
        11,
        "Target PNG",
        "LUT가 준비되면 목표 광량을 기준으로 셀별 gray를 역산해 보정용 PNG를 만들 수 있습니다.",
        tabs(
            "target-png",
            [
                (
                    "생성 순서",
                    """
                    <ol>
                      <li><code>Target</code>에 원하는 광량을 <code>uW</code> 단위로 입력합니다.</li>
                      <li>권장값을 쓰려면 <code>Recommended target</code> 옆 <code>Apply</code>를 누릅니다.</li>
                      <li><code>Preview Target DATA</code>로 셀별 gray와 예측 power를 먼저 확인합니다.</li>
                      <li><code>Generate Target PNG</code>로 block 확장 방식의 PNG를 저장합니다.</li>
                      <li>부드러운 마스크가 필요하면 <code>Interpolate PNG</code> 또는 <code>Interpolate MASK</code>를 사용합니다.</li>
                    </ol>
                    """,
                ),
                (
                    "버튼 차이",
                    """
                    <div class="table-wrap"><table>
                      <thead><tr><th>버튼</th><th>결과</th><th>언제 사용하나</th></tr></thead>
                      <tbody>
                        <tr><td><code>Generate Target PNG</code></td><td>셀 값을 화면 해상도로 block 확장</td><td>셀별 결과를 그대로 확인하거나 기준 파일이 필요할 때</td></tr>
                        <tr><td><code>Interpolate PNG</code></td><td>bicubic 보간 PNG 저장</td><td>DLP에 실제로 투사할 부드러운 마스크가 필요할 때</td></tr>
                        <tr><td><code>Interpolate MASK</code></td><td>보간 결과를 <code>.mask</code>로 저장</td><td>MASK 파일 기반 검증/전달이 필요할 때</td></tr>
                      </tbody>
                    </table></div>
                    """,
                ),
            ],
        ),
    ),
    section(
        "interpolation",
        12,
        "Interpolation",
        "Interpolation 창은 grid 데이터를 전체 해상도의 grayscale 이미지로 보간하고 2D/3D Preview, Save PNG, 검증 측정을 제공합니다.",
        tabs(
            "interpolation",
            [
                (
                    "2D Preview",
                    f"""
                    <ul>
                      <li>상단은 원본 grid 또는 검증 측정 map입니다.</li>
                      <li>하단은 보간된 preview입니다.</li>
                      <li>셀을 클릭하면 X/Y 좌표와 power 또는 gray 값을 확인할 수 있습니다.</li>
                    </ul>
                    {fig("interpolation_2d.png", "2D Preview 탭입니다. Source preview와 Interpolated preview를 위아래로 비교합니다.")}
                    """,
                ),
                (
                    "3D Preview",
                    f"""
                    <ul>
                      <li>Source 3D와 Interpolated 3D를 통해 표면 형상과 튀는 셀을 빠르게 확인합니다.</li>
                      <li>LUT preview에서는 선택한 <code>Preview gray</code>의 measured power slice를 볼 수 있습니다.</li>
                      <li>True MASK 검증 후에는 verified power map의 3D 형상을 확인할 수 있습니다.</li>
                    </ul>
                    {fig("interpolation_3d.png", "3D Preview 탭입니다. 측정 grid와 보간 결과의 표면 형상을 비교합니다.")}
                    """,
                ),
                (
                    "Actions",
                    """
                    <ul>
                      <li><code>Interpolate</code>: 현재 grid를 보간해 preview를 생성합니다.</li>
                      <li><code>Save PNG</code>: 16-bit PNG 또는 8-bit PNG+dither로 저장합니다.</li>
                      <li><code>검증 측정</code>: 최종 PNG를 DLP에 투사하고 같은 grid 좌표를 다시 측정합니다.</li>
                      <li>현재 기본 보간 방식은 bicubic 기준입니다.</li>
                    </ul>
                    """,
                ),
            ],
        ),
    ),
    section(
        "target-data",
        13,
        "Preview Target DATA",
        "Target PNG를 저장하기 전에 각 cell의 요구 gray, 예측 power, error를 표로 확인하는 기능입니다.",
        f"""
        <div class="hero-grid">
          {fig("target_preview.png", "Target preview입니다. 위쪽은 셀별 요구 Gray, 아래쪽은 LUT 기반 예측 power map입니다.")}
          {fig("target_data_panel.png", "Preview Target DATA 테이블입니다. 각 셀의 Gray와 hover tooltip의 예측값을 확인합니다.")}
        </div>
        <ol>
          <li><code>Target</code> 값을 입력합니다.</li>
          <li><code>Preview Target DATA</code>를 눌러 셀별 Gray, 예측 power, error를 확인합니다.</li>
          <li>문제가 없으면 <code>Generate Target PNG</code> 또는 <code>Interpolate PNG</code>로 넘어갑니다.</li>
        </ol>
        """,
    ),
    section(
        "true-mask-verification",
        14,
        "True MASK Verification",
        "최종 마스크를 DLP에 실제로 적용한 뒤 같은 grid를 다시 측정해 평탄화가 얼마나 되었는지 확인합니다.",
        tabs(
            "true-mask-verification",
            [
                (
                    "검증 순서",
                    f"""
                    <ol>
                      <li><code>업로드 MASK/PNG</code>로 저장된 파일을 등록하거나, 현재 생성된 마스크를 사용합니다.</li>
                      <li><code>Scan time</code>, <code>Closed-loop time</code>, <code>Projector settle</code>을 검증 조건에 맞게 조정합니다.</li>
                      <li><code>허용 오차</code>를 입력합니다. 모든 셀이 이 범위에 들어오면 PASS입니다.</li>
                      <li><code>MASK 검증 시작</code>을 눌러 전체 grid를 재측정합니다.</li>
                      <li>검증 리포트와 2D/3D preview에서 균일도, CV, 편차폭, target error를 확인합니다.</li>
                    </ol>
                    {fig("verification_preview.png", "True MASK 검증 결과 예시입니다. Verified power map과 interpolated verification preview를 확인합니다.")}
                    """,
                ),
                (
                    "리포트 해석",
                    """
                    <div class="table-wrap"><table>
                      <thead><tr><th>항목</th><th>의미</th><th>좋은 방향</th></tr></thead>
                      <tbody>
                        <tr><td><code>판정</code></td><td>허용오차 기준 전체 cell 통과 여부</td><td>PASS</td></tr>
                        <tr><td><code>균일도</code></td><td>min/max 기반 평탄도 지표</td><td>높을수록 좋음</td></tr>
                        <tr><td><code>CV</code></td><td>표준편차/평균 비율</td><td>낮을수록 좋음</td></tr>
                        <tr><td><code>편차폭</code></td><td>최대값과 최소값의 차이</td><td>낮을수록 좋음</td></tr>
                        <tr><td><code>목표 대비 오차</code></td><td>target power와 실제 측정값 차이</td><td>낮을수록 좋음</td></tr>
                      </tbody>
                    </table></div>
                    """,
                ),
                (
                    "보정 전후 비교",
                    """
                    <ul>
                      <li><code>Start Auto</code> 결과가 있으면 검증 결과와 기준 grid를 비교합니다.</li>
                      <li><code>균일도</code>는 보정 후 올라가면 개선입니다.</li>
                      <li><code>CV</code>와 <code>편차폭</code>은 보정 후 내려가면 개선입니다.</li>
                      <li>비교 기준이 없으면 먼저 자동 측정을 한 번 수행해야 전후 비교가 가능합니다.</li>
                    </ul>
                    """,
                ),
            ],
        ),
    ),
    section(
        "true-mask-refine",
        15,
        "True MASK Refine",
        "True MASK 검증 후 허용오차를 벗어난 cell만 다시 조정하고 재측정하는 자동 보정 흐름입니다.",
        tabs(
            "true-mask-refine",
            [
                (
                    "사용 조건",
                    """
                    <ul>
                      <li>먼저 <code>MASK 검증 시작</code>을 완료해야 합니다.</li>
                      <li>최근 검증 결과와 현재 grid 설정이 일치해야 합니다.</li>
                      <li>허용오차 밖 cell이 있어야 <code>허용오차 셀 자동 보정</code>이 의미가 있습니다.</li>
                      <li>보정 중에는 파워미터 연결이 유지되어야 합니다.</li>
                    </ul>
                    """,
                ),
                (
                    "작업 순서",
                    """
                    <ol>
                      <li>검증 완료 후 <code>허용오차 셀 자동 보정</code>을 누릅니다.</li>
                      <li>프로그램이 허용오차 밖 cell의 gray를 조정하고 해당 cell을 다시 측정합니다.</li>
                      <li>보정이 끝나면 전체 grid 최종 검증을 다시 실행합니다.</li>
                      <li><code>Preview Refined DATA</code>로 최종 gray 배열과 측정 uW/error를 확인합니다.</li>
                      <li><code>최종 보정된 MASK 저장</code>으로 결과를 <code>.mask</code> 파일로 저장합니다.</li>
                    </ol>
                    """,
                ),
            ],
        ),
    ),
    section(
        "thorlabs",
        16,
        "Thorlabs Power Meter",
        "실제 자동 측정은 Thorlabs TLPMX 장비와 OPM/TLPMX 드라이버가 필요합니다. 장비가 없으면 Simulation으로 흐름 검증이 가능합니다.",
        tabs(
            "thorlabs",
            [
                (
                    "Backend",
                    """
                    <ul>
                      <li><code>Auto</code>: 실제 Thorlabs 장비가 있으면 TLPMX를 사용하고, 조건에 따라 Simulation으로 fallback할 수 있습니다.</li>
                      <li><code>Thorlabs TLPMX</code>: 실제 TLPMX driver와 연결된 power meter를 직접 사용합니다.</li>
                      <li><code>Simulation</code>: 장비 없이 측정 흐름, UI, 파일 저장을 테스트합니다.</li>
                    </ul>
                    """,
                ),
                (
                    "연결 체크",
                    """
                    <ol>
                      <li>Thorlabs OPM 또는 TLPMX driver를 먼저 설치합니다.</li>
                      <li>USB 장비를 연결하고 Windows 장치 인식 상태를 확인합니다.</li>
                      <li>MASKGEN에서 <code>Backend</code>와 <code>Wavelength</code>를 설정합니다.</li>
                      <li><code>Connect</code>를 누른 뒤 <code>State</code>, <code>Device</code>, <code>Wavelength</code> 표시를 확인합니다.</li>
                    </ol>
                    """,
                ),
                (
                    "표시값 차이",
                    """
                    <ul>
                      <li>센서 본체 화면은 내부 평균/필터링된 값을 표시할 수 있어 앱 raw sample보다 안정적으로 보일 수 있습니다.</li>
                      <li>MASKGEN은 scan time 동안 API로 읽은 sample들을 수집하고 대표값을 계산합니다.</li>
                      <li>앱 로그와 본체 화면을 비교할 때는 같은 시간 구간, 같은 파장 보정, 같은 단위를 확인해야 합니다.</li>
                    </ul>
                    """,
                ),
            ],
        ),
    ),
    section(
        "data-paths",
        17,
        "Data Paths",
        "MASKGEN 작업 중 생성하거나 불러오는 대표 파일입니다. 실험 조건별로 별도 폴더를 만들어 보관하는 것을 권장합니다.",
        """
        <div class="table-wrap"><table>
          <thead><tr><th>항목</th><th>예시</th><th>설명</th></tr></thead>
          <tbody>
            <tr><td>Manual grid CSV</td><td><code>mask_data.csv</code></td><td>셀별 gray grid 저장</td></tr>
            <tr><td>Calibration CSV</td><td><code>maskgen_calibration.csv</code></td><td>LUT 측정 결과</td></tr>
            <tr><td>Calibration Excel</td><td><code>maskgen_calibration.xlsx</code></td><td>요약, meta, gray별 sheet 포함</td></tr>
            <tr><td>Target PNG</td><td><code>*.png</code></td><td>목표 광량 기준 gray mask</td></tr>
            <tr><td>Interpolated MASK</td><td><code>*.mask</code></td><td>보간 결과를 mask 확장자로 저장한 파일</td></tr>
            <tr><td>Manual site</td><td><code>docs\\manual_site_v2105</code></td><td>이 매뉴얼 사이트의 위치</td></tr>
          </tbody>
        </table></div>
        """,
    ),
    section(
        "troubleshooting",
        18,
        "Troubleshooting",
        "현장에서 자주 만나는 문제와 먼저 확인할 항목입니다.",
        tabs(
            "troubleshooting",
            [
                (
                    "파워미터 연결 실패",
                    """
                    <ul>
                      <li>Thorlabs OPM/TLPMX driver 설치 여부를 확인합니다.</li>
                      <li>장비가 Windows에서 인식되는지 확인합니다.</li>
                      <li><code>Backend</code>를 <code>Simulation</code>으로 바꿔 UI 흐름이 정상인지 분리 확인합니다.</li>
                      <li>파장 변경 후 연결 장비에 다시 적용되었는지 <code>Wavelength</code> status를 확인합니다.</li>
                    </ul>
                    """,
                ),
                (
                    "측정값이 튐",
                    """
                    <ul>
                      <li>센서가 cell 중심에 고정되어 있는지 확인합니다.</li>
                      <li><code>Projector settle</code>을 늘려 DLP 전환 후 안정화 시간을 확보합니다.</li>
                      <li><code>Scan time</code>을 늘려 대표값 계산 sample 수를 확보합니다.</li>
                      <li>외란광, 반사, 먼지, 포커스 변화가 있는지 확인합니다.</li>
                    </ul>
                    """,
                ),
                (
                    "검증 결과 해석",
                    """
                    <ul>
                      <li>Uniformity가 올라가고 CV/편차폭이 내려가면 평탄화가 개선된 것입니다.</li>
                      <li>한 셀만 크게 튀면 전체 알고리즘보다 해당 cell의 측정 outlier일 가능성을 먼저 봅니다.</li>
                      <li>기준 데이터가 없다는 메시지가 나오면 <code>Start Auto</code>를 먼저 실행해야 전후 비교가 가능합니다.</li>
                      <li>허용오차 통과 셀이 적으면 target power가 LUT 공통 범위를 벗어났는지 확인합니다.</li>
                    </ul>
                    """,
                ),
            ],
        ),
    ),
    section(
        "release-notes",
        19,
        "Release Notes",
        "이 매뉴얼 사이트는 MASKLESSLITHO v2.1 매뉴얼과 같은 시각 언어를 사용하도록 새로 구성한 MASKGEN 전용 문서입니다.",
        """
        <ul>
          <li>좌측 고정 목차, 모바일 select 목차, tab panel, figure card, dark command-center theme을 MASKLESSLITHO 매뉴얼과 맞췄습니다.</li>
          <li>기존 MASKGEN 운영 매뉴얼의 내용을 기능별 원페이지 구조로 재배치했습니다.</li>
          <li>기존 <code>MASKGEN_운영_매뉴얼.html</code>은 보존하고 새 사이트를 <code>manual_site_v2105</code>에 추가했습니다.</li>
          <li>새 스크린샷은 촬영하지 않고 기존 <code>docs/manual_assets</code>의 이미지를 사용했습니다.</li>
        </ul>
        """,
    ),
]


CSS = r"""
:root { --bg:#07090d; --paper:#0f141a; --panel:#171e25; --panel2:#202933; --ink:#eef3f7; --muted:#aeb8c3; --line:#303b47; --accent:#34c6b0; --accent2:#6ea0ff; --warn:#f5ba69; }
* { box-sizing:border-box; }
html { scroll-behavior:smooth; }
body { margin:0; background:var(--bg); color:var(--ink); font-family:Inter,"Segoe UI","Noto Sans KR",Arial,sans-serif; line-height:1.68; }
a { color:inherit; }
code { background:#090d13; border:1px solid var(--line); border-radius:5px; color:#d9fff7; font-family:"JetBrains Mono",Consolas,monospace; font-size:.92em; padding:.12rem .34rem; }
pre { overflow:auto; padding:1rem; border:1px solid var(--line); border-radius:8px; background:#090d13; }
pre code { border:0; background:transparent; padding:0; color:#eaf2ff; }
.layout { display:grid; grid-template-columns:292px minmax(0,1fr); min-height:100vh; }
.sidebar { position:sticky; top:0; height:100vh; overflow:auto; padding:1.25rem 1rem; border-right:1px solid var(--line); background:#080c12; }
.brand { margin-bottom:1.1rem; }
.brand strong { display:block; font-size:1.02rem; }
.brand small { color:var(--muted); }
.nav { display:flex; flex-direction:column; gap:.16rem; }
.nav a { display:flex; align-items:center; gap:.58rem; padding:.42rem .5rem; border-left:3px solid transparent; border-radius:0 6px 6px 0; color:var(--muted); font-size:.9rem; text-decoration:none; }
.nav a:hover,.nav a.active { border-left-color:var(--accent); background:#132029; color:#fff; }
.nav span { color:#a9d9d2; font-family:Consolas,monospace; font-size:.78rem; min-width:1.2rem; }
.mobile-nav { display:none; position:sticky; top:0; z-index:20; padding:.75rem; border-bottom:1px solid var(--line); background:#080c12; }
.mobile-nav select { width:100%; padding:.75rem; border:1px solid var(--line); border-radius:8px; background:#111923; color:var(--ink); }
.content { width:100%; max-width:1240px; padding:2rem clamp(1rem,3vw,3.25rem) 5rem; }
.manual-section { scroll-margin-top:1rem; margin-bottom:4.2rem; padding-bottom:3.2rem; border-bottom:1px solid rgba(255,255,255,.08); }
.section-kicker { margin-bottom:.3rem; color:#94d8cf; font-family:Consolas,monospace; font-size:.8rem; letter-spacing:.1em; }
.section-title-row { display:flex; align-items:center; flex-wrap:wrap; gap:.75rem; }
h1,h2,h3 { margin:0 0 .75rem; line-height:1.18; letter-spacing:0; }
h1 { font-size:clamp(2rem,4vw,3.8rem); max-width:800px; }
h2 { font-size:clamp(1.6rem,3vw,2.45rem); }
.section-intro { max-width:940px; margin:.25rem 0 1.2rem; color:var(--muted); font-size:1.04rem; }
.section-badge,.badges span { display:inline-flex; align-items:center; padding:.23rem .5rem; border:1px solid rgba(52,198,176,.45); border-radius:5px; background:rgba(52,198,176,.11); color:#c9fff7; font-size:.78rem; font-weight:700; }
.hero-grid { display:grid; grid-template-columns:minmax(0,1fr) minmax(300px,590px); gap:1.25rem; align-items:start; }
.hero-grid.compact { grid-template-columns:minmax(0,1fr) minmax(260px,360px); }
.hero-copy { padding:1.25rem; border:1px solid var(--line); border-radius:10px; background:linear-gradient(145deg,#141a21,#0d1218); }
.badges { display:flex; flex-wrap:wrap; gap:.5rem; margin-bottom:1rem; }
.hero-actions { display:flex; gap:.7rem; flex-wrap:wrap; margin:1rem 0; }
.hero-actions a { display:inline-flex; padding:.72rem 1rem; border-radius:6px; background:var(--accent); color:#06100f; font-weight:800; text-decoration:none; }
.hero-actions .secondary-action { background:transparent; color:#d6fff9; border:1px solid rgba(52,198,176,.6); }
.callout { margin:1rem 0; padding:.85rem 1rem; border-left:4px solid var(--accent); border-radius:7px; background:rgba(52,198,176,.08); color:#dfe9ef; }
.callout.warn,.callout.warning { border-left-color:var(--warn); background:rgba(245,186,105,.1); }
.manual-figure { width:100%; max-width:min(100%,var(--figure-width,720px)); margin:1rem 0; padding:.7rem; border:1px solid var(--line); border-radius:10px; background:var(--panel); }
.manual-figure img { display:block; width:100%; height:auto; max-height:680px; object-fit:contain; border-radius:6px; background:#05080c; }
.manual-figure figcaption { margin-top:.55rem; color:var(--muted); font-size:.9rem; }
.tabs { margin-top:1rem; overflow:hidden; border:1px solid var(--line); border-radius:10px; background:rgba(23,30,37,.76); }
.tab-list { display:flex; overflow-x:auto; border-bottom:1px solid var(--line); background:#0d141b; }
.tab-button { appearance:none; border:0; border-right:1px solid var(--line); background:transparent; color:var(--muted); cursor:pointer; font-weight:800; padding:.82rem 1rem; white-space:nowrap; }
.tab-button.active { background:#18242d; color:#fff; box-shadow:inset 0 -3px 0 var(--accent); }
.tab-panel { display:none; padding:1rem 1.1rem 1.2rem; }
.tab-panel.active { display:block; }
ul,ol { padding-left:1.25rem; }
li { margin:.36rem 0; }
.table-wrap { overflow:auto; margin:1rem 0; border:1px solid var(--line); border-radius:8px; }
table { width:100%; min-width:720px; border-collapse:collapse; }
th,td { padding:.72rem .78rem; border-bottom:1px solid var(--line); vertical-align:top; }
th { background:#121a22; color:#fff; text-align:left; }
tr:last-child td { border-bottom:0; }
@media (max-width:900px) { .layout{display:block;} .sidebar{display:none;} .mobile-nav{display:block;} .content{padding:1rem 1rem 4rem;} .hero-grid,.hero-grid.compact{grid-template-columns:1fr;} h1{font-size:2rem;} h2{font-size:1.55rem;} table{min-width:560px;} }
"""


JS = r"""
const navLinks=[...document.querySelectorAll('.nav a')];
const sections=[...document.querySelectorAll('section[id]')];
const observer=new IntersectionObserver(entries=>{entries.forEach(entry=>{if(entry.isIntersecting){navLinks.forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+entry.target.id));}});},{rootMargin:'-20% 0px -70% 0px',threshold:0});
sections.forEach(section=>observer.observe(section));
document.querySelectorAll('.tabs').forEach(tabs=>{const buttons=[...tabs.querySelectorAll('.tab-button')]; const panels=[...tabs.querySelectorAll('.tab-panel')]; buttons.forEach((button,index)=>{button.addEventListener('click',()=>{buttons.forEach((item,itemIndex)=>{const active=itemIndex===index; item.classList.toggle('active',active); item.setAttribute('aria-selected',active?'true':'false');}); panels.forEach((panel,panelIndex)=>panel.classList.toggle('active',panelIndex===index));});});});
document.getElementById('mobileSelect')?.addEventListener('change',event=>{location.hash=event.target.value;});
"""


def build() -> None:
    links = "".join(
        f'<a href="#{section_id}"><span>{index:02d}</span>{label}</a>'
        for index, (section_id, label) in enumerate(NAV, start=1)
    )
    options = "".join(
        f'<option value="#{section_id}">{index:02d}. {label}</option>'
        for index, (section_id, label) in enumerate(NAV, start=1)
    )
    html = dedent(
        f"""
        <!doctype html>
        <html lang="ko">
        <head>
          <meta charset="utf-8">
          <meta name="viewport" content="width=device-width, initial-scale=1">
          <title>MASKGEN Unified Manual</title>
          <link rel="icon" href="data:,">
          <style>{CSS}</style>
        </head>
        <body>
          <div class="mobile-nav"><select id="mobileSelect">{options}</select></div>
          <div class="layout">
            <aside class="sidebar">
              <div class="brand"><strong>MASKGEN Manual</strong><small>v2105 style operator guide</small></div>
              <nav class="nav">{links}</nav>
            </aside>
            <main class="content">{"".join(SECTIONS)}</main>
          </div>
          <script>{JS}</script>
        </body>
        </html>
        """
    )
    (ROOT / "index.html").write_text(html, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    build()
