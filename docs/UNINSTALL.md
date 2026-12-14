# ACRQuick 삭제 안내

별도의 언인스톨러는 제공하지 않습니다.

1. 메뉴 막대에서 ACRQuick을 종료합니다.
2. macOS의 자동 실행 항목 `/Library/LaunchAgents/com.acrquick.watcher.plist`를 제거합니다.
3. `/Applications/ACRQuick.app`을 삭제합니다.
4. 원하는 경우 설치 기록 `com.acrquick.installer`와 개인 설정 폴더 `~/Library/Application Support/ACRQuick`도 정리합니다.
5. 시스템 설정의 손쉬운 사용·입력 모니터링에 ACRQuick 항목이 남아 있다면 제거합니다.

자동 실행 항목 제거 후 앱을 삭제하고 Mac에서 로그아웃했다가 다시 로그인하면 Watcher 실행 상태도 정리됩니다.
