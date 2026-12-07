# Reims-Go 한국어 언어팩

[Reims-Go v0.2.15](https://github.com/Nwflower/Reims-Go/releases/tag/v0.2.15)용 비공식 L1 한국어 언어팩입니다. 플러그인 ID는 `custom.lang.ko-kr`, 버전은 `0.2.15`, 표시 언어는 `ko-KR`입니다. 이 팩을 설치하려면 Reims-Go v0.2.15 이상이 필요하며, 호환성은 v0.2.15에서 확인했습니다.

## 설치

1. [v0.2.15 설치용 ZIP](https://github.com/Heo1113/reims-go-lang-ko-kr/releases/download/v0.2.15/custom.lang.ko-kr-0.2.15.zip)을 내려받습니다.
2. Reims-Go에서 **플러그인 → 플러그인 가져오기**로 ZIP을 설치하고 `custom.lang.ko-kr`을 활성화합니다.
3. **설정 → 언어**에서 **한국어 (Korean)**을 선택합니다.

PowerShell에서는 실행 파일과 ZIP이 있는 폴더에서 다음 명령으로 설치할 수 있습니다.

```powershell
.\reims-go-v0.2.15-windows-amd64.exe plugin install .\custom.lang.ko-kr-0.2.15.zip
.\reims-go-v0.2.15-windows-amd64.exe plugin enable custom.lang.ko-kr
```

마켓플레이스 팩 `community.lang.ko-kr`과 이 팩은 같은 `ko-KR` 언어 태그를 사용합니다. 이 팩을 쓸 때는 마켓플레이스 팩을 비활성화하세요.

## 번역 범위와 검증

- 기본 사전 7개의 메시지 1,718개, 내장 플러그인 9종과 시스템 코어의 이름·설명, 언어팩에서 번역할 수 있는 설정·메뉴·카드 문구를 포함합니다.
- Windows의 Reims-Go v0.2.15에서 설치와 활성화, 재실행 후 한국어 표시 및 명령줄 출력을 확인했습니다. 전체 화면 전환 단축키와 가상 머신 DNS 프록시 설정도 한국어로 표시됩니다.
- 일부 플러그인 선택지와 진단 문구는 호스트가 언어팩에서 해당 문구를 바꾸는 기능을 지원하지 않아 원문으로 표시될 수 있습니다.
- 설치용 ZIP은 [릴리스의 SHA256SUMS.txt](https://github.com/Heo1113/reims-go-lang-ko-kr/releases/download/v0.2.15/SHA256SUMS.txt)와 대조할 수 있습니다.

```powershell
Get-FileHash .\custom.lang.ko-kr-0.2.15.zip -Algorithm SHA256
```

## 소스와 라이선스

- [플러그인 매니페스트](src/plugin.json)와 [번역 리소스](src/locales)는 v0.2.15 설치용 ZIP에 포함된 파일과 같습니다.
- 언어팩은 [Apache License 2.0](LICENSE)을 따릅니다. [Reims-Go v0.2.15의 라이선스와 저작권 고지](https://github.com/Nwflower/Reims-Go/blob/v0.2.15/LICENSE)를 참고하세요.
- 이전 버전은 [v0.2.12 릴리스](https://github.com/Heo1113/reims-go-lang-ko-kr/releases/tag/v0.2.12)에서 받을 수 있습니다.
