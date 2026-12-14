# ACRQuick 설치 및 권한 안내

## 설치 전 확인

- Apple Silicon Mac
- macOS 14.4 이상
- Adobe Photoshop과 Camera Raw 사용 환경

## 설치

1. [GitHub Releases](https://github.com/bboypeaceL/ACRQuick/releases)에서 정식 `ACRQuick_v1.0.0_macOS_arm64.pkg`를 다운로드합니다.
2. 실행 중인 ACRQuick이 있다면 먼저 종료합니다.
3. PKG를 열고 설치 단계를 완료합니다. 앱은 `/Applications/ACRQuick.app`에 설치됩니다.
4. 메뉴 막대의 ACRQuick 아이콘에서 **macOS 권한 확인**을 엽니다.
5. **손쉬운 사용**과 **입력 모니터링**에서 ACRQuick을 허용하고 **ACRQuick 재시작 및 연결**을 누릅니다.

현재 설치 파일에는 Developer ID 서명과 Apple 공증이 적용되지 않았습니다. macOS가 PKG 열기를 막으면 **시스템 설정 → 개인정보 보호 및 보안 → 그래도 열기**를 선택하고 설치를 확인하세요. 출처가 이 저장소의 정식 Releases 파일인지 먼저 확인하세요.

## 권한이 이미 허용되어 있는데 작동하지 않을 때

ACRQuick 메뉴 막대 아이콘 → **macOS 권한 확인** → **권한 설정 방법 안내**를 여세요. 업데이트 후 이전 권한 항목이 인식되지 않으면 기존 ACRQuick 항목을 비활성화하고 `(-)`로 제거한 뒤 앱을 재시작해 다시 등록합니다. 입력 모니터링 권한도 확인하세요.

## 기본 사용

1. Photoshop에서 사진을 Camera Raw로 엽니다.
2. ACRQuick 연결 상태를 확인합니다.
3. 보정 단축키를 누른 채 휠 또는 세로 스와이프로 값을 조절합니다.
4. 단축키를 놓아 조절을 끝냅니다.

단축키와 조절 폭은 앱의 **Speed Keys**, 마우스 옵션은 **Mouse Settings**에서 변경할 수 있습니다.

[삭제 안내](UNINSTALL.md)

## 파일 무결성 확인

다운로드한 PKG의 SHA256은 `4b2054580b56f8fefa97e42602e95f078ff0a52bf2d9c02d89f893225cda591d`입니다. 터미널에서 `shasum -a 256` 뒤에 PKG 파일을 끌어다 놓고 Enter를 눌러 표시된 값과 비교할 수 있습니다.
