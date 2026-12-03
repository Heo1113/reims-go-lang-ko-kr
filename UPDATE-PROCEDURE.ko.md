# 향후 업데이트 및 병행 유지보수 절차 (`v0.2.12` → `v0.2.13+`)

## 1. 자체 L1 한국어 언어팩 (`custom.lang.ko-kr`) 업데이트 절차

공식 Reims-Go 새 안정 버전(예: `v0.2.13`)이 출시되면 본체 재빌드 없이 아래 절차만으로 100% 한국어를 유지합니다.

1. **신규 공식 바이너리 무결성 확인**: 공식 `SHA256SUMS.txt`로 새 `reims-go-vX.Y.Z-windows-amd64.exe` 검증.
2. **현재 팩 호환성 · 누락 키 즉시 진단**:
   ```powershell
   .\reims-go-vX.Y.Z-windows-amd64.exe plugin locale check .\src
   .\reims-go-vX.Y.Z-windows-amd64.exe plugin doctor .\src
   ```
   - 출력에서 누락 키 수, `icu-params` 자리표시자 변경 경고, `locale-stale` 삭제 키 경고를 확인합니다.
3. **신규 기준 템플릿 추출 및 차분 비교**:
   ```powershell
   .\reims-go-vX.Y.Z-windows-amd64.exe plugin locale init -out .\tpl-vX.Y.Z ko-KR
   .\reims-go-vX.Y.Z-windows-amd64.exe plugin list
   ```
   - 신규 키 번역 추가, 변경된 영문 원문·ICU 자리표시자 동기화, 삭제된 구키 제거.
   - `plugin list`에 신규 내장 플러그인이 추가됐으면 `plugin info <id>`로 메타데이터와 `settings.properties`를 확인해 `plugin.json`의 `pluginOverrides`에 추가.
4. **버전 갱신 및 게이트 검증**:
   - `src/plugin.json`의 `"version"`을 `"X.Y.Z"`로 갱신하고 `engines.pluginApi` 호환성 확인.
   - `plugin locale check .\src` 결과 **100.0% · 경고 0건** 확인.
5. **재패키징 · 체크섬 생성 · 격리 실기 검증**:
   ```powershell
   .\reims-go-vX.Y.Z-windows-amd64.exe plugin pack -out .\custom.lang.ko-kr-X.Y.Z.zip .\src
   ```
   - 별도 격리 데이터 폴더에 기존 `v0.2.12` + `custom.lang.ko-kr@0.2.12`를 먼저 둔 상태에서 새 공식 `vX.Y.Z`로 **실제 버전 간 업그레이드** 시 언어팩 유지 및 신규 팩 덮어쓰기 설치(`plugin install`)를 실기 확인합니다.
   - `SHA256SUMS.txt` 갱신.

## 2. 자체 한국어판 포크 (`ui-rc1` 계열) 병행 유지보수 절차

- **오프라인 FirstRun 한국어, NTFS Junction 명시 거부, 하드링크 롤백, 공식 비검증 자동 업데이트 차단**이 필요한 배포선에 한해 병행 유지합니다.
- 새 공식 버전으로 이식할 경우:
  1. 위 1단계에서 완성한 L1 언어팩의 `locales/*.json` 및 내장 플러그인 번역을 그대로 포크에 재사용하여 번역 중복 작업을 제거합니다.
  2. 본체 패치 영역(NTFS 삭제 보호, 공식 업데이트 차단, FirstRun `setup_locale` 저장, D-1/D-3/D-5 CSS·상태 수정)만 새 공식 태그에 재적용하고, `Windows-Audit-Kit` + `WINDOWS-RECHECK.ko.md`로 회귀 검증합니다.
- **업스트림 기여(별도 승인 시)**: D-1/D-3/D-5 본체 UI 수정, `FirstRun` `setup_locale` 저장, `pluginOverrides`의 `x-enumLabels` 지원, NTFS Junction 거부는 업스트림 PR로 반영되면 향후 포크 유지 부담을 추가로 줄일 수 있습니다.