# Reims-Go 한국어 언어팩 (Heo1113)

[공식 Reims-Go v0.3.0](https://github.com/Nwflower/Reims-Go/releases/tag/v0.3.0)에 맞춘 한국어 커뮤니티 언어팩입니다. 화면과 명령줄, 내장 플러그인 문구를 제공합니다. 실행 코드와 추가 권한이 없는 선언형 L1 패키지입니다.

| 항목 | 값 |
| --- | --- |
| 플러그인 | `heo1113.lang.ko-kr` |
| 언어 코드 | `ko-KR` |
| 버전 | `0.3.0` |
| 호스트 | `>=0.3.0`, 번역 기준 v0.3.0 |
| 배포 태그 | `heo1113-v0.3.0` |
| 설치 파일 | `heo1113.lang.ko-kr-0.3.0.zip` |

## 설치

1. [릴리스 목록](https://github.com/Heo1113/reims-go-lang-ko-kr/releases)에서 위 태그의 설치 ZIP과 `SHA256SUMS.txt`를 받습니다. 태그 공개 전에는 별도로 전달받은 후보 파일과 함께 제공된 체크섬을 사용하세요.
2. PowerShell에서 `Get-FileHash .\heo1113.lang.ko-kr-0.3.0.zip -Algorithm SHA256` 결과를 대조합니다.
3. Reims-Go의 **플러그인 → 플러그인 가져오기**에서 압축을 풀지 않은 설치 ZIP을 선택합니다. 마켓 등록 후에는 **플러그인 → 마켓**에서 `heo1113.lang.ko-kr`을 검색해 게시자 **Heo1113**을 확인하고 설치할 수도 있습니다.
4. 기존 한국어팩을 쓰고 있다면 아래의 전환 순서를 따릅니다. 새 팩만 켠 뒤 **환경설정 → 언어 → 한국어 (Korean)**를 선택하고 앱을 다시 실행해 확인합니다.

### 기존 사용자

v0.2.15까지 쓰던 `custom.lang.ko-kr`과 새 팩은 별도 플러그인입니다. 기존 팩의 업데이트 버튼으로 새 ID로 전환되지 않습니다. 이전 팩은 그대로 두고 새 팩을 설치한 뒤 **이전 팩 끄기 → 새 팩 켜기** 순으로 전환하세요. 기존 언어 코드가 `ko-KR`이면 그대로 사용할 수 있습니다. 언어가 일시적으로 바뀌면 새 팩을 켠 뒤 한국어를 다시 선택하세요.

다른 작성자의 `community.lang.ko-kr`도 같은 언어 코드를 사용합니다. 자동 추천에서 다른 팩이 선택될 수 있고, 여러 팩을 동시에 켜면 문구가 섞입니다. 되돌리려면 새 팩을 끄고 이전 팩만 켜세요. 앱이나 VM 데이터를 삭제할 필요가 없습니다.

### 명령줄 설치

앱을 닫고 공식 실행 파일과 설치 ZIP이 있는 폴더에서 실행합니다. 이전 팩을 사용 중이면 첫 명령 실행 후 `plugin disable custom.lang.ko-kr`로 해당 팩을 끄고 계속하세요.

```powershell
.\reims-go-v0.3.0-windows-amd64.exe plugin install .\heo1113.lang.ko-kr-0.3.0.zip
.\reims-go-v0.3.0-windows-amd64.exe plugin enable heo1113.lang.ko-kr
.\reims-go-v0.3.0-windows-amd64.exe --lang ko-KR --help
```

## 범위와 소스

- 영어·중국어 기본 사전 7개의 2,033개 키와 플랫폼별 내장 구성 요소 13종의 대체 문구 61개를 포함합니다. 일부 선택지, 자동 설치 제공자 제목, 드라이버 자체 화면과 외부 오류는 호스트의 언어팩 대체 범위 밖에 있습니다. 개발 버전에는 별도 번역이 필요합니다.
- [매니페스트](src/plugin.json), [번역](src/locales), [릴리스 노트](RELEASE-NOTES.ko.md), [검증 및 빌드 절차](UPDATE-PROCEDURE.ko.md), [설치 ZIP 체크섬](SHA256SUMS.txt)
- [이전 v0.2.15 릴리스](https://github.com/Heo1113/reims-go-lang-ko-kr/releases/tag/v0.2.15)와 [v0.2.12 릴리스](https://github.com/Heo1113/reims-go-lang-ko-kr/releases/tag/v0.2.12)는 기존 ID입니다. 저장소 루트의 이전 ZIP 및 `diff/`는 과거 자료입니다.
- [Apache License 2.0](LICENSE)을 따릅니다. [호스트 라이선스](https://github.com/Nwflower/Reims-Go/blob/v0.3.0/LICENSE)와 [고지](https://github.com/Nwflower/Reims-Go/blob/v0.3.0/NOTICE.md)를 참고하세요. 기본 아이콘은 호스트의 `plugin locale init`으로 생성했습니다.
