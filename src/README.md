# Reims-Go v0.2.12 자체 L1 한국어 언어팩 (`custom.lang.ko-kr`)

공식 `Reims-Go v0.2.12` 본체를 수정하지 않고 설치할 수 있는 자체 L1 한국어(`ko-KR`) 언어팩입니다.

- **플러그인 ID**: `custom.lang.ko-kr` (기존 마켓 `community.lang.ko-kr`와 충돌 없음)
- **버전**: `0.2.12` (호환 조건: `reims-go >= 0.2.12`, `pluginApi ^1.0.0`)
- **번역 범위**: 공식 `v0.2.12` 기본 사전 **1,609 / 1,609 (100.0%)** + 기본 제공 플러그인 **8종 전체** `pluginOverrides`
- **보안 등급**: `L1` (순수 JSON 리소스, 실행 파일·네트워크·시스템 권한 없음)

## 설치 방법

### 1. GUI에서 설치
1. 공식 `Reims-Go v0.2.12` 실행 후 **플러그인 → 플러그인 가져오기** 클릭
2. `custom.lang.ko-kr-0.2.12.zip` 선택 후 설치 및 활성화
3. **설정 → 언어**에서 `한국어 (Korean)` 선택

### 2. CLI에서 설치
```powershell
reims-go.exe plugin install .\custom.lang.ko-kr-0.2.12.zip
reims-go.exe plugin enable custom.lang.ko-kr
```

> 기존 마켓 언어팩(`community.lang.ko-kr`)이 함께 설치돼 있다면 중복 로딩을 피하기 위해 한쪽만 활성화하세요.

## 검증 및 재패키징
```powershell
reims-go.exe plugin locale check .\src
reims-go.exe plugin doctor .\src
reims-go.exe plugin pack .\src
```
