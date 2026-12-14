<div align="center">

<img src="ACRQuick-AQ.png" alt="ACRQuick 로고" width="150">

# ACRQuick

### Camera Raw 보정에 속도를 더하다.

Adobe Photoshop의 Camera Raw를 위한 macOS 사진 보정 편의 도구

![Version](https://img.shields.io/badge/Version-1.0.0-5CE1B3)
![Platform](https://img.shields.io/badge/Platform-macOS-black)
![Architecture](https://img.shields.io/badge/Apple-Silicon-gray)
![Price](https://img.shields.io/badge/Price-Free-5CE1B3)

단축키를 누르고 스크롤하세요. 사진을 보면서 보정값을 조절할 수 있습니다.

[**⬇ ACRQuick v1.0.0 다운로드**](https://github.com/bboypeaceL/ACRQuick/releases/download/v1.0.0/ACRQuick_v1.0.0_macOS_arm64.pkg)

[주요 기능](#주요-기능) · [설치 방법](#설치-방법) · [삭제 안내](docs/UNINSTALL.md) · [버그 제보](https://github.com/bboypeaceL/ACRQuick/issues)

</div>

![Camera Raw에서 ACRQuick 보정값을 표시한 화면](hud-preview.png)

*Camera Raw에서 보정값을 조절하는 모습. 사진 속 인물은 공개용 이미지에서 제거했습니다.*

## 사진에 집중하세요.

ACRQuick은 Camera Raw에서 반복하는 보정 작업을 빠르게 처리하는 macOS 앱입니다. 보정 항목의 단축키를 누른 채 마우스 휠 또는 터치패드 세로 스와이프로 값을 조절하고, 단축키를 놓으면 보정을 마칩니다.

## 주요 기능

| Speed Keys | HUD Settings | Mouse Settings |
|:---:|:---:|:---:|
| 보정 단축키와 조절 간격 설정 | 사진 위에 보정값 표시 | 마우스·터치패드 동작 설정 |

### Speed Keys — 빠른 보정

![ACRQuick Speed Keys 설정](hud-settings.png)

- 원하는 보정 항목의 단축키를 누른 채 스크롤로 값 조절
- 항목별 단축키와 조절 간격 설정
- Camera Raw에서 사진을 보면서 조절

### HUD — 보정값 확인

![ACRQuick HUD Settings 설정](speed-keys.png)

- 현재 보정값을 화면에 표시
- 앱의 HUD Settings에서 표시 방식 설정

### Mouse Control — 익숙한 장비 그대로

- 일반 마우스 휠로 보정하고 휠 버튼 클릭으로 값 초기화
- 터치패드 두 손가락 세로 스와이프로 보정
- 선택 기능: 터치패드 두 손가락 더블 터치 초기화
- 선택 기능: Magic Mouse 가운데 더블 터치 초기화
- 보정 중 사진 영역의 의도치 않은 스크롤 이동 방지

Magic Mouse 가운데 터치 동작은 기기와 사용 습관에 따라 차이가 있을 수 있습니다.

## 자연스러운 작업 흐름

1. Photoshop에서 사진을 Camera Raw로 엽니다.
2. 메뉴 막대에서 ACRQuick 연결 상태를 확인합니다.
3. 단축키를 누른 채 스크롤하여 보정합니다.
4. 단축키를 놓으면 보정 동작이 끝납니다.

ACRQuick은 Photoshop 연결 상태를 감지하며, 메뉴 막대에서 환경설정·권한 확인·업데이트 확인을 열 수 있습니다.

## 다운로드

**[ACRQuick v1.0.0 설치 파일 (macOS Apple Silicon)](https://github.com/bboypeaceL/ACRQuick/releases/download/v1.0.0/ACRQuick_v1.0.0_macOS_arm64.pkg)**

[릴리스 설명과 SHA256SUMS.txt 보기](https://github.com/bboypeaceL/ACRQuick/releases/tag/v1.0.0)

PKG SHA256: `4b2054580b56f8fefa97e42602e95f078ff0a52bf2d9c02d89f893225cda591d`

## 지원 환경

| 항목 | 지원 환경 |
|---|---|
| 운영체제 | macOS 14.4 이상 |
| 프로세서 | Apple Silicon Mac |
| 지원 프로그램 | Adobe Photoshop 및 Camera Raw |
| 설치 방식 | PKG |
| 설치 파일 크기 | 약 31 MB |
| 사용 비용 | 무료 |

## 설치 방법

1. 위의 PKG를 다운로드하고 SHA256 값을 확인합니다.
2. 실행 중인 ACRQuick이 있다면 종료하고 PKG를 설치합니다.
3. 메뉴 막대의 **macOS 권한 확인**에서 손쉬운 사용과 입력 모니터링을 허용합니다.
4. **ACRQuick 재시작 및 연결**을 누릅니다.

Developer ID 서명과 Apple 공증은 적용되지 않았습니다. macOS가 설치를 차단하면 **시스템 설정 → 개인정보 보호 및 보안 → 그래도 열기**에서 이 PKG의 실행을 허용할 수 있습니다.

[자세한 설치·권한 안내](docs/INSTALL.md) · [삭제 안내](docs/UNINSTALL.md)

### 권한 설정 화면

![ACRQuick 권한 설정 안내](permission_guide.png)

## 오픈소스 라이선스

앱에 포함된 제3자 라이선스와 빌드 관련 고지는 [Open_Source_Licenses](Open_Source_Licenses)에서 확인할 수 있습니다. 관련 원본 소스 자료는 [공통 오픈소스 다운로드 폴더](https://drive.google.com/drive/folders/1vjT3U004ZfCQ-RqhXdKU7FBM_wjzOsoF?usp=share_link)에 있습니다.

## 문의 및 버그 제보

불편한 점이나 개선 의견은 [GitHub Issues](https://github.com/bboypeaceL/ACRQuick/issues)에 남겨 주세요.

---

<div align="center">

ACRQuick은 Adobe의 공식 제품이 아니며 Adobe와 제휴하거나 인증받은 제품이 아닙니다.

</div>
