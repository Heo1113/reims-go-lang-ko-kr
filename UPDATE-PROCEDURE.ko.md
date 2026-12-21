# 한국어 L1 언어팩 갱신 및 등록

## 안정판 준비

1. [공식 릴리스](https://github.com/Nwflower/Reims-Go/releases/latest)의 일반 릴리스 태그와 커밋을 고정합니다. 개발 태그·알파·main은 변경점만 따로 기록합니다.
2. 이전 공개 ZIP을 해시와 대조하고 태그의 `src/`와 일치하는지 확인합니다. 번역 기준은 `src/locales`입니다. 루트의 과거 ZIP과 `diff/`를 현재 소스로 사용하지 마세요.
3. 동일 도메인과 키를 기준으로 영어·중국어 두 카탈로그를 비교합니다. 원문 변경, 도메인 이동, 추가·삭제, 메뉴 이름이 바뀐 안내를 검토합니다. 구조와 주석은 대상 태그에 맞춰 유지합니다.
4. 내장 매니페스트와 호스트의 `manager_locale_overrides.go`를 대조합니다. 새 ID는 계속 `heo1113.lang.ko-kr`로 유지합니다. `src/plugin.json`의 버전과 최소 호스트를 정하고 API 요구 범위와 등록 내역을 확인합니다.

## 빌드

Python 3.10 이상, 대상 태그의 공식 Reims-Go CLI와 같은 태그의 소스 트리가 필요합니다. 아래 예시는 이 저장소 루트에서 실행합니다. 출력 경로는 새로 지정합니다.

```powershell
python .\scripts\build.py --host ..\Reims-Go-v0.3.0 --cli ..\reims-go-v0.3.0-windows-amd64.exe --out ..\output-0.3.0
```

스크립트는 임시 프로필에서 공식 `plugin locale check`, `plugin doctor`, `plugin pack`을 호출하고 ZIP을 다시 검사합니다. 구조, 메시지, 서식, 내부 SHA-256 및 소스 바이트를 대조합니다. `verification.json`의 한글 없는 값과 너비 주의 목록은 직접 검토합니다. 빌드한 ZIP의 체크섬으로 루트 `SHA256SUMS.txt`를 갱신하세요. 호스트와 팩 버전을 다르게 정할 경우 스크립트의 최소 호스트 검사도 함께 검토합니다.

별도 Windows 시험 계정에서 새 설치, 기존 ID 비활성화와 새 ID 활성화, 언어 저장, CLI·GUI 출력, 되돌리기를 확인합니다. 이전 팩과 새 팩을 동시에 켠 상태로 사용하지 않습니다.

## 승인 후 공개 및 마켓 등록

- 소스 반영과 태그 생성, 공개 릴리스, 마켓 PR을 각각 승인 범위에서 진행합니다. 새 태그는 `heo1113-v0.3.0` 형식입니다. 이전 태그, 릴리스 및 첨부 파일을 덮어쓰지 않습니다.
- 일반 GitHub Release에 `heo1113.lang.ko-kr-0.3.0.zip` 및 `SHA256SUMS.txt`를 올립니다. 설치 ZIP은 하나만 올립니다. 소스는 GitHub의 태그 아카이브로 제공됩니다. 태그만 생성하면 마켓이 읽을 수 없습니다.
- 게시된 ZIP을 다시 받아 검증한 뒤 [마켓 안내](https://github.com/reims-go/plugins#如何上架插件)에 따라 첫 등록 PR에서 `registry.json`에 한 항목만 추가합니다. kind는 `locale`, trust는 `community`, channel은 `stable`, repo는 `Heo1113/reims-go-lang-ko-kr`, tag_prefix는 `heo1113-v`입니다. 이름과 버전, 해시는 마켓이 추출합니다.
- 마켓 저장소의 Node 22와 공식 호스트 main CLI로 `node scripts/build-index.mjs --check --reims-bin <CLI경로> --report pr-report.md`를 실행합니다. 승인 전 모의 릴리스로 얻은 보고서는 공개 ZIP 검증을 대신할 수 없습니다.
- 병합 및 dist 반영 후 실제 검색과 설치를 확인합니다. 이후 같은 ID와 태그 접두사의 새 일반 릴리스는 마켓이 자동 추적합니다. 기존 베타·개발 버전이 안정 채널에 섞이지 않도록 릴리스 유형과 태그를 점검합니다.
