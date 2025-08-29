# Cross Web Server

이 프로젝트는 현재 폴더의 `index.html` 파일을 감지하여 웹서버를 열고, 자동으로 웹브라우저를 실행하는 멀티플랫폼 Python 프로그램입니다.

## 사용법

1. Python 3.7 이상이 필요합니다.
2. `index.html` 파일을 현재 폴더에 두세요.
3. 아래 명령어로 실행:

```bash
python webserver.py
```

## 빌드 및 배포

- GitHub Actions를 통해 arm/x86 맥, arm/x86 윈도우, 리눅스용 바이너리로 빌드 및 GitHub Release에 자동 배포됩니다.
- 수동 빌드(로컬):
  - `pip install pyinstaller`
  - `pyinstaller --onefile webserver.py`

## 주요 기능

- `index.html`이 없으면 에러 출력 후 종료
- 웹서버 실행 후 자동으로 브라우저 오픈
- 멀티플랫폼 지원 (Windows, macOS, Linux, ARM/x86)

## 라이선스

MIT
