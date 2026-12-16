
<div align="center">

<img src="ACRQuick-AQ.png" alt="ACRQuick 로고" width="150">

# ACRQuick

### Camera Raw 보정에 속도를 더하다.

Adobe Photoshop의 Camera Raw를 위한 macOS 및 Windows 사진 보정 편의 도구

![macOS](https://img.shields.io/badge/macOS-1.0.0-5CE1B3)
![Windows](https://img.shields.io/badge/Windows-1.0.0-0078D4)
![Platform](https://img.shields.io/badge/Platform-macOS%20%7C%20Windows-black)
![Price](https://img.shields.io/badge/Price-Free-5CE1B3)

**더 적은 클릭. 더 빠른 보정. 더 편리한 작업.**

[다운로드](#다운로드) · [주요 기능](#주요-기능) · [설치 방법](#설치-방법) · [버그 제보](https://github.com/bboypeaceL/ACRQuick/issues)

[![macOS 다운로드](https://img.shields.io/badge/macOS-다운로드-5CE1B3?style=for-the-badge&logo=apple&logoColor=white)](https://github.com/bboypeaceL/ACRQuick/releases/download/v1.0.0/ACRQuick_v1.0.0_macOS_arm64.pkg)
[![Windows 다운로드](https://img.shields.io/badge/Windows-다운로드-0078D4?style=for-the-badge)](https://github.com/bboypeaceL/ACRQuick/releases/download/windows-v1.0.0/ACRQuick_Setup.exe)

</div>

![Camera Raw에서 ACRQuick 보정값을 표시한 화면](hud-preview.png)

*Camera Raw에서 보정값을 조절하는 모습. 사진 속 인물은 공개용 이미지에서 제거했습니다.*

## 사진에 집중하세요.

ACRQuick은 Camera Raw에서 반복하는 보정 작업을 빠르게 처리하는 macOS 및 Windows 앱입니다.

보정 항목의 단축키를 누른 채 스크롤하여 사진을 보면서 보정값을 조절할 수 있습니다.

## 주요 기능

| Speed Keys | HUD Settings | Mouse Settings |
|:---:|:---:|:---:|
| 보정 단축키와 조절 간격 설정 | 사진 위에 보정값 표시 | 마우스 동작 설정 |

### Speed Keys — 빠른 보정

![ACRQuick Speed Keys 설정](hud-settings.png)

- 13개 사진 보정 항목 지원
- 원하는 보정 항목의 단축키를 누른 채 스크롤로 값 조절
- 항목별 단축키와 조절 간격 설정
- Camera Raw에서 사진을 보면서 실시간 보정

### HUD — 보정값 확인

![ACRQuick HUD Settings 설정](speed-keys.png)

- 현재 보정값을 화면에 표시
- HUD 위치, 크기, 투명도 및 표시 시간 설정
- Camera Raw 연결 상태 표시

### Mouse Control — 익숙한 장비 그대로

- 일반 마우스 휠로 보정
- 휠 버튼 클릭으로 보정값 초기화
- 보정 중 사진 영역의 의도치 않은 스크롤 이동 방지

#### macOS 추가 기능

- 터치패드 두 손가락 세로 스와이프로 보정
- 선택 기능: 터치패드 두 손가락 더블 터치 초기화
- 선택 기능: Magic Mouse 가운데 더블 터치 초기화

Magic Mouse 가운데 터치 동작은 기기와 사용 습관에 따라 차이가 있을 수 있습니다.

## 자연스러운 작업 흐름

1. Adobe Photoshop을 실행합니다.
2. 사진을 Camera Raw로 엽니다.
3. ACRQuick 연결 상태를 확인합니다.
4. 단축키를 누른 채 스크롤하여 보정합니다.
5. 단축키를 놓으면 보정 동작이 끝납니다.

ACRQuick은 Photoshop과 Camera Raw의 연결 상태를 감지합니다.

macOS에서는 메뉴 막대, Windows에서는 시스템 트레이를 통해 환경설정을 열 수 있습니다.

## 다운로드

| 운영체제 | 버전 | 설치 파일 | 릴리스 |
|:---:|:---:|:---:|:---:|
| macOS | 1.0.0 | [다운로드](https://github.com/bboypeaceL/ACRQuick/releases/download/v1.0.0/ACRQuick_v1.0.0_macOS_arm64.pkg) | [릴리스 정보](https://github.com/bboypeaceL/ACRQuick/releases/tag/v1.0.0) |
| Windows | 1.0.0 | [다운로드](https://github.com/bboypeaceL/ACRQuick/releases/download/windows-v1.0.0/ACRQuick_Setup.exe) | [릴리스 정보](https://github.com/bboypeaceL/ACRQuick/releases/tag/windows-v1.0.0) |

macOS PKG SHA256:

`4b2054580b56f8fefa97e42602e95f078ff0a52bf2d9c02d89f893225cda591d`

## 지원 환경

| 항목 | macOS | Windows |
|---|---|---|
| 운영체제 | macOS 14.4 이상 | Windows 11 |
| 프로세서 | Apple Silicon | Parallels Windows 환경 테스트 |
| 지원 프로그램 | Photoshop / Camera Raw | Photoshop / Camera Raw |
| 설치 방식 | PKG | EXE |
| 사용 비용 | 무료 | 무료 |

Windows는 Camera Raw 19.0.1 및 디스플레이 배율 200% 환경에서 테스트되었습니다. 다른 버전 및 디스플레이 환경에서는 동작이 다를 수 있습니다.

## 설치 방법

### macOS

1. 위의 PKG를 다운로드하고 SHA256 값을 확인합니다.
2. 실행 중인 ACRQuick이 있다면 종료하고 PKG를 설치합니다.
3. 메뉴 막대의 **macOS 권한 확인**에서 손쉬운 사용과 입력 모니터링을 허용합니다.
4. **ACRQuick 재시작 및 연결**을 누릅니다.

Developer ID 서명과 Apple 공증은 적용되지 않았습니다.

[자세한 설치 및 권한 안내](docs/INSTALL.md) · [삭제 안내](docs/UNINSTALL.md)

![ACRQuick 권한 설정 안내](permission_guide.png)

### Windows

1. `ACRQuick_Setup.exe`를 다운로드합니다.
2. 설치 프로그램을 실행합니다.
3. 설치 완료 후 Adobe Photoshop을 실행합니다.
4. Camera Raw에서 ACRQuick을 사용합니다.

별도의 Python 설치는 필요하지 않습니다.

Windows 로그인 시 백그라운드 감지 프로그램이 실행되며, Photoshop 실행 및 종료에 맞춰 ACRQuick이 자동으로 실행되고 종료됩니다.

환경설정에서 설정 저장을 누르면 변경 사항이 즉시 적용됩니다.

코드 서명이 적용되지 않아 Windows SmartScreen 경고가 표시될 수 있습니다.

기존 버전을 업데이트할 경우 Photoshop, ACRQuick 및 ACRQuickWatcher를 먼저 종료해 주세요.

### Windows 삭제 방법

Windows 설정 → 앱 → 설치된 앱 → ACRQuick → 제거

## 오픈소스 라이선스

### macOS

앱에 포함된 제3자 라이선스와 빌드 관련 고지는 [Open_Source_Licenses](Open_Source_Licenses)에서 확인할 수 있습니다.

관련 원본 소스 자료는 [공통 오픈소스 다운로드 폴더](https://drive.google.com/drive/folders/1vjT3U004ZfCQ-RqhXdKU7FBM_wjzOsoF?usp=share_link)에서 확인할 수 있습니다.

### Windows

Windows 버전에 포함된 오픈소스 라이선스, 소스 코드 및 라이브러리 교체 안내는 [Windows 릴리스 페이지](https://github.com/bboypeaceL/ACRQuick/releases/tag/windows-v1.0.0)에서 확인할 수 있습니다.

프로그램의 시스템 트레이 메뉴에서도 오픈소스 라이선스 자료를 열 수 있습니다.

## 문의 및 버그 제보

불편한 점이나 개선 의견은 [GitHub Issues](https://github.com/bboypeaceL/ACRQuick/issues)에 남겨 주세요.

---

<div align="center">

**더 적은 클릭. 더 빠른 보정. 더 편리한 작업.**

ACRQuick은 Adobe의 공식 제품이 아니며 Adobe와 제휴하거나 인증받은 제품이 아닙니다.

</div>
