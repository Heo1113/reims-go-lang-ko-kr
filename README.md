# Reims-Go 한국어 언어팩

공식 [Reims-Go v0.2.12](https://github.com/Nwflower/Reims-Go/releases/tag/v0.2.12)에 설치하는 비공식 L1 한국어 언어팩입니다. 플러그인 ID는 `custom.lang.ko-kr`, 버전은 `0.2.12`입니다. 번역 리소스는 JSON으로 구성됩니다.

## 설치

1. [설치용 ZIP](custom.lang.ko-kr-0.2.12.zip)을 내려받습니다.
2. Reims-Go에서 **플러그인 → 플러그인 가져오기**를 열어 ZIP을 설치하고 활성화합니다.
3. **설정 → 언어**에서 **한국어 (Korean)**를 선택합니다.

PowerShell에서는 Reims-Go 실행 파일과 ZIP을 지정해 다음 명령으로 설치할 수 있습니다.

```powershell
.\reims-go.exe plugin install .\custom.lang.ko-kr-0.2.12.zip
.\reims-go.exe plugin enable custom.lang.ko-kr
```

마켓 언어팩 `community.lang.ko-kr`도 설치되어 있다면 둘 중 하나만 활성화하세요.

## 확인된 범위

- 기존 Windows 검증 기록에서 공식 v0.2.12의 기본 사전 1,609개 키 중 1,609개를 충족했고, 내장 플러그인 8종의 번역을 확인했습니다. 최초 실행 화면과 일부 선택지는 영어로 표시될 수 있습니다.
- 기존 `plugin doctor` 결과에 비서명 플러그인 안내가 1건 있었습니다. 실제 버전 간 업그레이드 호환성은 확인되지 않았습니다.
- ZIP을 받은 뒤 `Get-FileHash .\custom.lang.ko-kr-0.2.12.zip -Algorithm SHA256` 출력과 [SHA256SUMS.txt](SHA256SUMS.txt)의 첫 줄을 비교할 수 있습니다.

## 소스와 출처

- [플러그인 매니페스트](src/plugin.json)와 [번역 리소스](src/locales)
- [키 차이 보고서](KEY-DIFF-v0.2.11-to-v0.2.12.ko.md)와 [업데이트 절차](UPDATE-PROCEDURE.ko.md)

Reims-Go 팀의 공식 v0.2.12 기본 사전과 내장 플러그인 메타데이터를 기준으로 매니페스트와 한국어 리소스를 구성했습니다. 자체 한국어판 `v0.2.11-ko-KR-ui-rc1`의 번역을 재사용하고 신규·변경 항목을 번역했습니다.

언어팩은 [Apache License 2.0](LICENSE)을 따릅니다. 원 프로젝트의 [라이선스와 저작권 고지](https://github.com/Nwflower/Reims-Go/blob/v0.2.12/LICENSE)를 보존합니다.
