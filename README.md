# ACRQuick

Adobe Camera Raw에서 자주 쓰는 보정값을 단축키와 마우스 스크롤로 빠르게 조절하는 macOS 앱입니다.

> **출시 준비 중:** v1.0.0 Beta에서 매직마우스 스크롤과 가운데 터치 초기화를 실사용 확인했습니다. 정식 설치 파일은 Releases에 게시할 예정입니다.

## 지원 환경

- macOS 14.4 이상
- Apple Silicon Mac
- Adobe Photoshop 및 Camera Raw
- 손쉬운 사용·입력 모니터링 권한 필요

## 주요 기능

- 보정 단축키를 누른 동안 휠 또는 터치패드 세로 스와이프로 값 조절
- 일반 마우스 휠 버튼 클릭으로 현재 보정값 초기화
- 선택 기능: 터치패드 두 손가락 더블 터치 초기화 (Beta)
- 선택 기능: Magic Mouse 가운데 더블 터치 초기화 (Beta)
- Photoshop과 Camera Raw 연결 상태 감지 및 자동 실행

단축키와 조절 간격은 앱의 **Speed Keys**, 마우스 동작은 **Mouse Settings**에서 설정할 수 있습니다.

## 설치와 권한

정식 배포 시 [Releases](https://github.com/bboypeaceL/ACRQuick/releases)의 macOS Apple Silicon용 PKG를 제공합니다. 설치 후 메뉴 막대의 ACRQuick 아이콘에서 **macOS 권한 확인**을 열고, 손쉬운 사용과 입력 모니터링을 허용해 주세요. 권한이 인식되지 않으면 창의 **권한 설정 방법 안내**를 확인하세요.

현재 배포 예정 파일은 Developer ID 서명 및 Apple 공증이 적용되지 않았습니다. macOS가 실행을 막는 경우 시스템 설정의 **개인정보 보호 및 보안**에서 해당 앱의 실행을 허용해야 할 수 있습니다.

## 사용

1. Photoshop에서 사진을 Camera Raw로 엽니다.
2. ACRQuick이 연결된 상태인지 확인합니다.
3. 보정 항목의 단축키를 누른 채 마우스 휠이나 세로 스와이프로 값을 조절합니다.
4. 단축키를 놓으면 보정 동작이 끝납니다.

## 삭제

별도의 언인스톨러는 제공하지 않습니다. [삭제 안내](docs/UNINSTALL.md)를 확인하세요.

## 오픈소스 고지

앱에 포함된 제3자 라이선스는 [`Open_Source_Licenses`](Open_Source_Licenses)에서 확인할 수 있습니다. 관련 원본 소스 다운로드 자료는 [공통 오픈소스 폴더](https://drive.google.com/drive/folders/1vjT3U004ZfCQ-RqhXdKU7FBM_wjzOsoF?usp=share_link)에 있습니다.

## 상태

- v1.0.0 Beta: 매직마우스 스크롤 및 초기화 실사용 확인 완료
- 정식 배포: Beta 확인 후 진행
