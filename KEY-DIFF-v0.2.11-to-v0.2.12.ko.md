# Reims-Go v0.2.11(ui-rc1) → 공식 v0.2.12 키 차이 보고서

- **기준 원본**: 공식 `Reims-Go v0.2.12` (`plugin locale init` 추출 기본 사전 **1,609키**)
- **재사용 원본**: `Reims-Go v0.2.11-ko-KR-ui-rc1` (`locales/ko-KR/*.json`, `locales/en-US/*.json`)
- **산출 언어팩**: `custom.lang.ko-kr@0.2.12` (`1,609 / 1,609` = **100.0%**, ICU/구키 경고 **0건**)

## 1. 영역별 키 변동 요약

| 파일 | v0.2.12 전체 | ui-rc1 그대로 재사용 | 원문 변경 반영 | D-2 레이아웃 단축 | 신규 번역(추가) | v0.2.12 제외(구/포크 키) | 최종 커버리지 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `core.json` | 179 | 176 | 1 | 0 | 2 | 8 | **100.0%** |
| `vm.json` | 230 | 212 | 1 | 0 | 17 | 0 | **100.0%** |
| `wizard.json` | 85 | 85 | 0 | 0 | 0 | 0 | **100.0%** |
| `settings.json` | 515 | 417 | 1 | 1 | 96 | 0 | **100.0%** |
| `plugins.json` | 121 | 120 | 0 | 0 | 1 | 1 | **100.0%** |
| `native.json` | 467 | 363 | 3 | 0 | 101 | 317 | **100.0%** |
| `macos-glossary.json` | 12 | 12 | 0 | 0 | 0 | 0 | **100.0%** |
| **합계** | **1,609** | **1,385** | **6** | **1** | **217** | **326** | **100.0%** |

## 2. 공통 키 중 영문 의미 · ICU 자리표시자 변경 (6건) + L1 최적화 (1건)

| 파일 · 키 | 변경 유형 | v0.2.12 영문 원문 | 최종 한국어 번역 |
|---|---|---|---|
| `core.json::helpProjectPage` | 원문 의미 변경 | GitHub Repository | GitHub 저장소 |
| `vm.json::cloneDesc` | 원문 의미 변경 | This clone shares the source disk, so delete the clone before starting the source VM or changing its disk | 이 복제본은 원본 디스크를 공유하므로 원본 가상 머신을 시작하거나 디스크를 변경하기 전에 복제본을 먼저 삭제하세요. |
| `settings.json::aboutProjectSub` | 원문 의미 변경 | Source code and releases on GitHub | GitHub에서 소스 코드와 릴리스 보기 |
| `native.json::runtime.remove_in_use` | 원문 의미 변경 | runtime "{commit}" is in use by a running VM; stop the VM and try again | 실행 중인 가상 머신이 런타임 “{commit}”을 사용 중입니다. 가상 머신을 종료한 뒤 다시 시도하세요. |
| `native.json::err.commit_memory` | **ICU 변수 추가** (`{mem}`) | Not enough memory to start: this VM needs {need, number, .0} GB ({mem, number, .0} GB guest memory plus overhead) and Windows can commit at most {avail, number, .1} GB more, counting how far the page file can grow. Close some programs, or set its memory to {rec, number, .0} GB | 시작할 메모리가 부족합니다. 이 가상 머신에는 총 {need, number, .0} GB(게스트 메모리 {mem, number, .0} GB + 오버헤드)가 필요하지만 Windows는 페이지 파일 확장을 포함해 최대 {avail, number, .1} GB만 추가 커밋할 수 있습니다. 다른 프로그램을 닫거나 메모리를 {rec, number, .0} GB로 설정하세요. |
| `native.json::validate.memory_exceeds_commit` | 원문 의미 변경 | Memory {mem, number, .0}G can't fit in Windows' commit limit ({limit, number, .1} GB, counting how far the page file can grow); choose {rec, number, .0}G or less | 설정한 메모리 {mem, number, .0}G가 Windows의 커밋 한도(페이지 파일 최대 확장 포함 {limit, number, .1} GB)를 초과합니다. {rec, number, .0}G 이하로 설정하세요. |
| `settings.json::hostCoresThreads` | L1 레이아웃 최적화 (D-2 해소) | `{c} cores · {t} threads` | `{c}코어 · {t}스레드` *(무수정 공식 v0.2.12 CPU 카드 잘림 방지)* |

## 3. 내장 플러그인 8종 `pluginOverrides` 구성

| 플러그인 ID | 공식 영문명 | 한국어 표시명 | 설정 필드 오버라이드 |
|---|---|---|---|
| `builtin.bridge.clipboard` | Clipboard Sync | 클립보드 동기화 | `settings.title` + 4개 설정 필드 |
| `builtin.bridge.guest-tools` | Guest Tools Transport | Guest Tools 전송 | 이름 · 설명 |
| `builtin.computer-use` | Computer Use | 가상 머신 상호작용 | 이름 · 설명 |
| `builtin.downloader.parallel` | Parallel Download Accelerator | 병렬 다운로드 가속기 | `settings.title` + 3개 설정 필드(제목·설명) |
| `builtin.guest.macos` | macOS VM Support | macOS 가상 머신 지원 | `settings.title` + 3개 설정 필드(제목·설명) |
| `builtin.images.macos` | macOS Images | macOS 이미지 | 이름 · 설명 |
| `builtin.input` | Host Input Service & IME Bridge | 호스트 입력 서비스 및 입력기 연결 | 이름 · 설명 |
| `builtin.network.npcap` | Npcap Network Bridge | Npcap 네트워크 브리지 | 이름 · 설명 |

## 4. 신규 번역된 공식 v0.2.12 추가 키 전체 목록 (217건)

| # | 파일 | 키 | ICU 변수 | 최종 한국어 번역 |
|---:|---|---|---|---|
| 1 | `core.json` | `helpWebsite` | - | 공식 웹사이트 |
| 2 | `core.json` | `helpDocs` | - | 사용 문서 |
| 3 | `vm.json` | `bridgeCreateCommandHint` | - | 이 명령은 기본 설정만 생성하며 브리지 연결은 관리자가 이후에 적용합니다. 이 명령만 실행하면 호스트 업링크는 구성되지 않습니다. |
| 4 | `vm.json` | `netBridge` | - | 브리지 네트워크 |
| 5 | `vm.json` | `netCustom` | - | 사용자 지정 네트워크 |
| 6 | `vm.json` | `specNetBridgeTip` | - | 선택한 업링크에서 Npcap을 통해 로컬 네트워크(LAN)에 직접 연결되며 LAN에서 IP 주소를 할당받습니다. |
| 7 | `vm.json` | `failDrop` | - | 가상 머신으로 항목을 끌어 놓을 수 없습니다 |
| 8 | `vm.json` | `guestToolsHostDNS` | - | 호스트 DNS 프록시 |
| 9 | `vm.json` | `hostDNSStatusActive` | - | 활성 |
| 10 | `vm.json` | `hostDNSStatusStale` | - | 설정 만료됨 |
| 11 | `vm.json` | `hostDNSStatusPending` | - | 미적용 |
| 12 | `vm.json` | `hostDNSStatusStillActive` | - | macOS에서 계속 활성 상태 |
| 13 | `vm.json` | `hostDNSOffHint` | - | 상위 네트워크가 UDP/53을 차단해 가상 머신 네트워크가 끊길 때 활성화하세요 |
| 14 | `vm.json` | `hostDNSApplyHint` | - | 적용하려면 macOS 터미널에서 실행하세요 |
| 15 | `vm.json` | `hostDNSAttachHint` | - | 프록시를 적용하려면 Guest Tools 이미지를 연결하세요 |
| 16 | `vm.json` | `hostDNSStaleHint` | - | 프록시를 복구하려면 macOS 터미널에서 다시 실행하세요 |
| 17 | `vm.json` | `hostDNSDisableCmdHint` | - | 이전 DNS 설정을 복원하려면 macOS 터미널에서 실행하세요 |
| 18 | `vm.json` | `toastHostDNSOn` | - | 호스트 DNS 프록시를 켰습니다 |
| 19 | `vm.json` | `toastHostDNSOff` | - | 호스트 DNS 프록시를 껐습니다 |
| 20 | `settings.json` | `npcapInstalled` | - | 드라이버 설치가 감지되었습니다. 설정을 적용할 때 업링크를 확인합니다. 관리자를 계속 실행해 두세요. |
| 21 | `settings.json` | `npcapMissing` | - | 완전한 Npcap 설치가 감지되지 않았습니다. 적용 시 공식 웹사이트에서 내려받거나 지금 바로 설치할 수 있습니다. 공식 설치 마법사에서 라이선스와 UAC를 승인하세요. |
| 22 | `settings.json` | `npcapInstall` | - | 다운로드 및 설치 |
| 23 | `settings.json` | `npcapInstalling` | - | Npcap을 준비하는 중입니다. 공식 설치 프로그램을 완료하면 사용 가능 여부를 다시 확인합니다. |
| 24 | `settings.json` | `npcapStopFirst` | - | 드라이버를 설치하기 전에 모든 가상 머신을 종료하세요 |
| 25 | `settings.json` | `bridgePlanPending` | - | 업링크와 Npcap 설치 상태를 확인하는 중입니다 |
| 26 | `settings.json` | `bridgeIndependentHint` | - | 브리지 연결은 선택한 업링크에서 Npcap을 사용합니다. 관리자를 계속 실행해 두세요. |
| 27 | `settings.json` | `networkNAT` | - | NAT |
| 28 | `settings.json` | `networkBridge` | - | 브리지 |
| 29 | `settings.json` | `bridgeLoading` | - | 네트워크 확인 중 |
| 30 | `settings.json` | `bridgeReady` | - | Npcap 브리지 구성됨 · 업링크 사용 가능 |
| 31 | `settings.json` | `bridgeNeedsRepair` | - | Npcap 브리지 구성됨 · 점검 필요 |
| 32 | `settings.json` | `bridgeCustom` | - | 사용자 지정 네트워크 |
| 33 | `settings.json` | `bridgeCurrent` | - | 현재 구성 |
| 34 | `settings.json` | `bridgeModeDesc` | - | NAT는 호스트 연결을 공유하고, 브리지는 로컬 네트워크에 직접 연결합니다. |
| 35 | `settings.json` | `bridgeStopFirst` | - | 네트워크 모드를 변경하려면 이 가상 머신을 종료하세요. 브리지 업링크는 실행 중에도 변경할 수 있습니다. |
| 36 | `settings.json` | `bridgeSaveOther` | - | 네트워크를 전환하기 전에 다른 변경 사항을 먼저 저장하거나 초기화하세요 |
| 37 | `settings.json` | `bridgeUplink` | - | 업링크 어댑터 |
| 38 | `settings.json` | `bridgeUplinkHint` | - | 각 가상 머신마다 연결된 유선 또는 무선(WLAN) 어댑터를 독립적으로 선택하세요 |
| 39 | `settings.json` | `bridgeLiveSwitchHint` | - | 업링크를 변경하면 DHCP 갱신을 위해 기본 어댑터를 다시 연결합니다. 재연결까지 몇 초 기다려야 하며, 고정 IP는 수동으로 조정하세요. |
| 40 | `settings.json` | `bridgeConnected` | - | 연결됨 |
| 41 | `settings.json` | `bridgeDisconnected` | - | 연결 끊김 |
| 42 | `settings.json` | `bridgeNoAdapters` | - | 사용 가능한 물리 어댑터가 없습니다 |
| 43 | `settings.json` | `bridgeRecoveryPending` | - | 이전 가상 머신 네트워크 변경이 완료되지 않았습니다. 가상 머신을 종료하고 ‘점검 및 복구’를 선택하세요. |
| 44 | `settings.json` | `bridgeApplyTitle` | - | 네트워크 모드 적용 |
| 45 | `settings.json` | `bridgeApply` | - | 네트워크 적용 |
| 46 | `settings.json` | `bridgeRepair` | - | 점검 및 복구 |
| 47 | `settings.json` | `bridgeApplyHint` | - | 네트워크 변경 사항은 별도로 적용됩니다. 모드를 바꾸려면 이 가상 머신을 종료하세요. 브리지 업링크는 다른 가상 머신을 다시 설정하지 않고 실행 중에 전환할 수 있으며, 호스트 어댑터의 IP·DNS·바인딩은 변경되지 않습니다. |
| 48 | `settings.json` | `keymapCaptureHostShortcutsTitle` | - | 포커스 시 호스트 단축키 가로채기 |
| 49 | `settings.json` | `keymapCaptureHostShortcutsDesc` | - | 가상 머신 창에 포커스가 있을 때 Win 또는 Alt를 사용하는 Windows 단축키를 차단합니다. 별도 매핑되지 않은 Win·Alt 키는 macOS의 Command·Option으로 동작합니다. |
| 50 | `settings.json` | `aboutWebsiteSub` | - | reims.dev에서 다운로드, 문서, 플러그인 마켓 및 호환성 목록 보기 |
| 51 | `settings.json` | `resScaleToFitWindow` | - | 창 크기에 맞게 비율 조정 |
| 52 | `settings.json` | `sshNeedsNAT` | - | 포트 포워딩은 NAT 전용입니다. 브리지 가상 머신은 같은 LAN의 다른 기기에서 직접 접속할 수 있으며, 호스트–게스트 서비스는 Guest Tools 채널을 사용합니다. |
| 53 | `settings.json` | `nestedVirtLabel` | - | 중첩 가상화 |
| 54 | `settings.json` | `nestedVirtDesc` | - | macOS 안에서 자체 가상 머신을 실행할 수 있도록 허용합니다. 완전히 다시 시작할 때 적용됩니다. |
| 55 | `settings.json` | `nestedVirtUnavailable` | - | Windows 호스트가 WHPX를 통해 VMX를 제공하지 않습니다. |
| 56 | `settings.json` | `nestedVirtInvalid` | - | 저장된 설정을 읽을 수 없습니다. 가상 머신이 기본 CPU 설정으로 시작됩니다. |
| 57 | `settings.json` | `targetDisplayTitle` | - | 시작 디스플레이 |
| 58 | `settings.json` | `targetDisplayPrimaryDefault` | - | 주 디스플레이 (기본값) |
| 59 | `settings.json` | `targetDisplayNumbered` | `n` | 디스플레이 {n} |
| 60 | `settings.json` | `targetDisplayRunningHint` | - | 실행 중에 변경하면 가상 머신 창이 즉시 이동하며 다음 시작에도 적용됩니다. |
| 61 | `settings.json` | `targetDisplayStoppedHint` | - | 가상 머신 창을 열 물리 디스플레이를 선택합니다. 다음 시작부터 적용됩니다. |
| 62 | `settings.json` | `targetDisplaySingleHint` | - | 디스플레이가 1개만 감지되었습니다. 시작 화면을 선택하려면 다른 디스플레이를 연결하세요. |
| 63 | `settings.json` | `targetDisplayNoneHint` | - | 감지된 물리 디스플레이가 없습니다. 기본 창 위치를 사용합니다. |
| 64 | `settings.json` | `targetDisplayDisconnectedOption` | - | 연결 끊김 · 주 디스플레이 사용 중 |
| 65 | `settings.json` | `targetDisplayFallbackHint` | `name` | 저장된 {name}의 연결이 끊어져 주 디스플레이로 대체합니다. |
| 66 | `settings.json` | `targetDisplayHint` | `h,name,scale,w` | 대상 디스플레이: {name} ({w}×{h}, {scale}%) |
| 67 | `settings.json` | `targetDisplayToastMoved` | `display` | {display}(으)로 전환했습니다 |
| 68 | `settings.json` | `targetDisplayToastSaved` | `display` | 시작 디스플레이를 {display}(으)로 설정했습니다. 다음 시작부터 적용됩니다. |
| 69 | `settings.json` | `targetDisplaySaveFailed` | - | 시작 디스플레이를 업데이트할 수 없습니다 |
| 70 | `settings.json` | `hostDNSModeTitle` | - | 가상 머신 DNS 프록시 모드 |
| 71 | `settings.json` | `hostDNSModeSystem` | - | 호스트 시스템 리졸버 |
| 72 | `settings.json` | `hostDNSModeDoH` | - | DoH 암호화 업스트림 |
| 73 | `settings.json` | `hostDNSModeSystemSub` | - | Windows 시스템 DNS와 로컬 네트워크를 우선 사용하고, 지원하지 않는 레코드 유형은 DoH로 대체합니다. |
| 74 | `settings.json` | `hostDNSModeDoHSub` | - | 모든 질의를 DoH 업스트림으로 처리하며 호스트 프록시 설정을 상속합니다. |
| 75 | `settings.json` | `hostDNSDoHTitle` | - | DoH 업스트림 URL |
| 76 | `settings.json` | `hostDNSDoHSub` | - | DoH 모드에서는 모든 질의를, 시스템 모드에서는 대체 레코드 유형을 처리합니다. |
| 77 | `settings.json` | `hostDNSPresetAliDNS` | - | AliDNS |
| 78 | `settings.json` | `hostDNSPresetDNSPod` | - | DNSPod |
| 79 | `settings.json` | `hostDNSPresetCloudflare` | - | Cloudflare |
| 80 | `settings.json` | `hostDNSPresetGoogle` | - | Google |
| 81 | `settings.json` | `hostDNSPresetCustom` | - | 사용자 지정 |
| 82 | `settings.json` | `hostDNSCustomPlaceholder` | - | https://dns.example.com/dns-query |
| 83 | `settings.json` | `hostDNSInvalidURL` | - | 올바른 https:// URL을 입력하세요 |
| 84 | `settings.json` | `hostDNSSaved` | - | 설정을 저장했습니다 |
| 85 | `settings.json` | `hostDNSTest` | - | 조회 테스트 |
| 86 | `settings.json` | `hostDNSTesting` | - | 테스트 중… |
| 87 | `settings.json` | `hostDNSTestOK` | `domain,ips,ms` | {domain} → {ips} · {ms} ms |
| 88 | `settings.json` | `hostDNSTestFailed` | `reason` | 조회 실패: {reason} |
| 89 | `settings.json` | `guestTimezoneTitle` | - | 시스템 시간대 |
| 90 | `settings.json` | `guestTimezoneLoading` | - | 불러오는 중… |
| 91 | `settings.json` | `guestTimezoneHost` | - | 호스트 따르기 (권장) |
| 92 | `settings.json` | `guestTimezoneOff` | - | 관리 안 함 (macOS에서 설정) |
| 93 | `settings.json` | `guestTimezoneDesc` | - | Guest Tools를 통해 즉시 적용됩니다. |
| 94 | `settings.json` | `guestTimezoneSynced` | `tz` | 동기화됨: {tz} |
| 95 | `settings.json` | `guestTimezoneSyncing` | `tz` | Guest Tools를 통해 {tz}(으)로 동기화하는 중 |
| 96 | `settings.json` | `guestTimezoneApplyFailed` | `tz` | Guest Tools가 macOS에 {tz} 시간대를 적용하지 못했습니다 |
| 97 | `settings.json` | `guestTimezoneUpgradeHint` | `version` | Guest Tools를 버전 {version}(으)로 업데이트하려면 macOS 터미널에서 아래 명령을 실행하세요 |
| 98 | `settings.json` | `guestTimezoneUpgradeAttachHint` | `version` | 버전 {version} 업데이트 명령을 보려면 가상 머신 상세 화면에서 Guest Tools 이미지를 연결하세요 |
| 99 | `settings.json` | `guestTimezoneApplyHint` | - | 시간대 동기화를 승인하려면 macOS 터미널에서 아래 명령을 한 번 실행하세요 |
| 100 | `settings.json` | `guestTimezoneApplyAttachHint` | - | 시간대 동기화 승인 명령을 보려면 가상 머신 상세 화면에서 Guest Tools 이미지를 연결하세요 |
| 101 | `settings.json` | `guestTimezoneOffDesc` | - | 시간대 동기화가 꺼져 있으며 macOS 시스템 설정에서 직접 관리합니다. |
| 102 | `settings.json` | `guestTimezoneHostUnknown` | - | 호스트 시간대를 감지할 수 없습니다. 고정 시간대를 선택하세요. |
| 103 | `settings.json` | `guestTimezoneSaved` | - | 시간대 설정을 저장했습니다 |
| 104 | `settings.json` | `guestTimezoneShanghai` | - | 상하이 |
| 105 | `settings.json` | `guestTimezoneHongKong` | - | 홍콩 |
| 106 | `settings.json` | `guestTimezoneTaipei` | - | 타이베이 |
| 107 | `settings.json` | `guestTimezoneTokyo` | - | 도쿄 |
| 108 | `settings.json` | `guestTimezoneSeoul` | - | 서울 |
| 109 | `settings.json` | `guestTimezoneSingapore` | - | 싱가포르 |
| 110 | `settings.json` | `guestTimezoneLondon` | - | 런던 |
| 111 | `settings.json` | `guestTimezoneBerlin` | - | 베를린 |
| 112 | `settings.json` | `guestTimezoneLosAngeles` | - | 로스앤젤레스 |
| 113 | `settings.json` | `guestTimezoneNewYork` | - | 뉴욕 |
| 114 | `settings.json` | `guestTimezoneSydney` | - | 시드니 |
| 115 | `settings.json` | `guestTimezoneUTC` | - | UTC |
| 116 | `plugins.json` | `pluginApproveUIScriptWarn` | - | 이 플러그인은 메인 창 내부에서 화면 전체에 접근하는 상호작용 스크립트(ui:script)를 실행합니다. 활성화하기 전에 출처와 SHA-256을 반드시 확인하세요. |
| 117 | `native.json` | `network.log.create_network_prepare` | - | 네트워크 종속성을 준비하고 업링크를 확인하는 중입니다 |
| 118 | `native.json` | `network.log.mode_applied` | `mode` | 네트워크 모드가 적용되었습니다: {mode} |
| 119 | `native.json` | `network.log.uplink_switched` | - | 브리지 업링크가 변경되었습니다. DHCP 갱신을 위해 기본 어댑터에 재연결을 알렸습니다. |
| 120 | `native.json` | `network.err.link_refresh` | - | 게스트 기본 어댑터에 재연결 알림을 보내지 못했습니다 |
| 121 | `native.json` | `network.err.mode_managed` | - | 브리지 네트워크는 네트워크 모드 설정에서 변경하세요 |
| 122 | `native.json` | `network.err.parameters_managed` | - | 기본 네트워크 매개변수는 브리지 설정에서 관리됩니다. 직접 편집하려면 먼저 네트워크 모드를 변경하세요. |
| 123 | `native.json` | `network.err.packet_reconnect` | - | 게스트 전달 채널 재연결 대기 시간이 초과되었습니다. 이전 업링크 복구를 시도했습니다. |
| 124 | `native.json` | `network.log.refresh_failed` | - | 네트워크 설정은 적용되었으나 상태를 새로 고치지 못했습니다 |
| 125 | `native.json` | `network.log.packet_restore_failed` | - | 가상 머신별 업링크 복구 실패: |
| 126 | `native.json` | `network.log.npcap_download` | - | Npcap 웹사이트에서 설치 프로그램을 다운로드하고 검증하는 중입니다 |
| 127 | `native.json` | `network.log.npcap_wizard` | - | 공식 Npcap 설치 프로그램과 UAC 승인을 완료하세요. 설치가 끝날 때까지 모든 가상 머신을 종료 상태로 유지하세요. |
| 128 | `native.json` | `network.log.npcap_ready` | - | Npcap이 설치되어 있습니다. 적용 전에 선택한 업링크를 확인합니다. |
| 129 | `native.json` | `network.err.create_bridge_pending` | `name` | 가상 머신 {name}은(는) 생성되었으나 브리지 구성이 완료되지 않아 시작하지 않았습니다. 다시 생성하지 말고 네트워크 설정에서 재시도하세요. |
| 130 | `native.json` | `network.log.create_bridge_failed` | - | 가상 머신은 생성되었으나 브리지가 적용되지 않아 이전 네트워크 구성을 유지했습니다: |
| 131 | `native.json` | `network.log.management_restore_failed` | - | Guest Tools 관리 채널 복구 실패: |
| 132 | `native.json` | `network.log.management_prepare_failed` | - | Guest Tools 관리 채널 준비 실패: |
| 133 | `native.json` | `network.mode.off` | - | 끔 |
| 134 | `native.json` | `network.mode.nat` | - | NAT |
| 135 | `native.json` | `network.mode.bridge` | - | 브리지 |
| 136 | `native.json` | `network.err.operation_failed` | - | 네트워크 작업에 실패했습니다. 진단 세부 정보를 확인하세요. |
| 137 | `native.json` | `network.err.record_invalid` | - | 가상 머신 네트워크 복구 기록이 올바르지 않습니다. 가상 머신을 종료하고 ‘점검 및 복구’를 선택해 초기화하세요. |
| 138 | `native.json` | `network.err.plugin_disabled` | - | Npcap 네트워크 브리지가 비활성화되어 있습니다. 플러그인 화면에서 활성화하거나 다른 네트워크 모드를 선택하세요. |
| 139 | `native.json` | `network.err.directory_missing` | - | 가상 머신 디렉터리를 찾을 수 없습니다 |
| 140 | `native.json` | `network.err.mode_invalid` | - | 지원하지 않는 네트워크 모드입니다 |
| 141 | `native.json` | `network.err.custom_topology` | - | 사용자 지정 네트워크 구성이 존재합니다. 모드를 전환하기 전에 기본 net0 구성을 먼저 정리하세요. |
| 142 | `native.json` | `network.err.stop_first` | - | 네트워크 모드를 변경하거나 미완료 설정을 복구하려면 이 가상 머신을 종료하세요. 실행 중인 브리지 가상 머신은 업링크만 전환할 수 있습니다. |
| 143 | `native.json` | `network.err.config_save` | - | 네트워크 구성을 저장할 수 없습니다 |
| 144 | `native.json` | `network.err.vm_lock` | `name` | 가상 머신 {name}을(를) 잠글 수 없습니다. 다른 작업이 끝난 뒤 다시 시도하세요. |
| 145 | `native.json` | `network.err.vm_list_changed` | - | 가상 머신 목록이 변경되었습니다. 네트워크 설정을 다시 적용하세요. |
| 146 | `native.json` | `network.err.vm_directory_changed` | `name` | 가상 머신 {name}의 디렉터리가 변경되었습니다. 네트워크 설정을 다시 적용하세요. |
| 147 | `native.json` | `network.err.all_stop_first` | `names` | 드라이버를 설치하기 전에 실행 중이거나 상태 전환 중인 가상 머신을 모두 종료하세요. 일시 중단된 가상 머신은 재개 후 종료하거나 저장된 상태를 삭제하세요: {names} |
| 148 | `native.json` | `network.err.vm_list_check` | - | 모든 가상 머신의 상태를 확인할 수 없어 네트워크 마이그레이션을 중단했습니다 |
| 149 | `native.json` | `network.err.vm_network_check` | `name` | 가상 머신 {name}의 네트워크를 확인할 수 없어 마이그레이션을 중단했습니다 |
| 150 | `native.json` | `network.err.vm_name_missing` | - | 먼저 가상 머신 이름을 입력하세요 |
| 151 | `native.json` | `network.err.host_rollback` | - | 원래 전달 채널 복원이 완료되지 않았습니다 |
| 152 | `native.json` | `network.err.switch_unchanged` | - | 네트워크 전환에 실패했습니다. 가상 머신 구성은 변경되지 않았습니다. |
| 153 | `native.json` | `network.err.switch_rolled_back` | - | 네트워크 전환에 실패해 원래 구성과 전달 채널을 복원했습니다 |
| 154 | `native.json` | `network.err.physical_uplink_select` | - | 연결된 물리 업링크 어댑터를 선택하세요 |
| 155 | `native.json` | `network.err.packet_pending` | - | 가상 머신별 업링크 구성이 완료되지 않았습니다. 가상 머신을 종료한 뒤 네트워크 설정을 다시 적용하거나 ‘점검 및 복구’를 선택하세요. |
| 156 | `native.json` | `network.err.mac_invalid` | - | 가상 머신 네트워크 어댑터 식별자가 올바르지 않습니다 |
| 157 | `native.json` | `network.err.adapter_missing` | - | 업링크 어댑터가 없거나 이더넷 주소가 없습니다 |
| 158 | `native.json` | `network.err.uplink_down` | - | 선택한 업링크 어댑터의 연결이 끊어졌습니다 |
| 159 | `native.json` | `network.err.packet_loopback` | - | 가상 머신별 브리지 루프백 채널을 열 수 없습니다 |
| 160 | `native.json` | `network.err.packet_peer` | - | 전달 연결이 가상 머신 프로세스 신원 검증을 통과하지 못했습니다 |
| 161 | `native.json` | `network.err.legacy_transport` | - | 레거시 브리지 채널은 콜드 스타트가 필요합니다. 실행 중인 가상 머신을 정상 종료하거나, 일시 중단 상태를 삭제한 뒤 다시 시작하세요. |
| 162 | `native.json` | `network.err.npcap_host_unsupported` | - | 현재 설치된 Npcap 버전은 양방향 호스트 접근을 지원하지 않습니다. Npcap 1.83 이상으로 업그레이드하세요. |
| 163 | `native.json` | `cli.resume.handing_to_window` | `name` | 실행 중인 Reims-Go에 {name} 재개를 요청하는 중... |
| 164 | `native.json` | `cli.resume.spawning_tray` | `name` | {name}을(를) 재개하기 위해 알림 영역에서 Reims-Go를 시작하는 중... |
| 165 | `native.json` | `cli.resume.canceled` | `name` | 대기를 중단했습니다. Reims-Go가 백그라운드에서 {name} 재개를 계속 진행합니다. |
| 166 | `native.json` | `cli.resume.timeout` | `name,timeout` | Reims-Go가 {timeout} 내에 {name} 재개를 보고하지 않았습니다. 관리자 로그를 확인하고 이전 관리자 프로세스가 남아 있다면 먼저 종료하세요. |
| 167 | `native.json` | `cli.resume.managed_ok` | `name` | {name}이(가) 재개되었습니다. Reims-Go 창 프로세스가 네트워크와 Guest Tools 채널을 관리합니다. |
| 168 | `native.json` | `network.err.cli_managed_required` | - | 브리지 네트워크를 사용하려면 실행 중인 관리자가 필요합니다. 관리자의 현재 데이터 폴더를 사용해 시작하거나 재개하세요. |
| 169 | `native.json` | `network.err.network_busy` | - | 네트워크 준비 또는 가상 머신 시작이 진행 중입니다. 잠시 후 다시 시도하세요. |
| 170 | `native.json` | `network.err.npcap_install_check` | - | Npcap 설치 상태를 확인할 수 없어 시작이 차단되었습니다. 잠시 후 다시 시도하세요. |
| 171 | `native.json` | `network.err.npcap_download` | - | Npcap 다운로드에 실패했습니다. 기존 네트워크 구성은 변경되지 않았습니다. |
| 172 | `native.json` | `network.err.npcap_signature` | - | Npcap 서명 검증에 실패해 설치 프로그램을 실행하지 않았습니다 |
| 173 | `native.json` | `network.err.npcap_unready` | - | Npcap이 준비되지 않았습니다. 설치 프로그램 안내에 따라 설치 또는 재시작을 완료한 뒤 다시 시도하세요. 기존 네트워크 구성은 변경되지 않았습니다. |
| 174 | `native.json` | `network.err.npcap_installer_open` | - | Npcap 설치 프로그램을 열 수 없거나 UAC가 취소되었습니다 |
| 175 | `native.json` | `network.err.npcap_install_pending` | - | Npcap 설치가 아직 완료되지 않았습니다. 마법사를 끝낸 뒤 네트워크 설정을 다시 적용하세요. |
| 176 | `native.json` | `network.err.npcap_reboot_required` | - | Npcap이 설치되었습니다. Windows를 다시 시작한 뒤 네트워크 설정을 다시 적용하세요. |
| 177 | `native.json` | `network.err.npcap_reboot_retry` | - | 다시 시도하기 전에 Npcap 설치 프로그램이 요구하는 Windows 재시작을 완료해야 합니다 |
| 178 | `native.json` | `network.err.npcap_cancelled` | - | Npcap 설치가 취소되었습니다. 기존 네트워크 구성은 변경되지 않았습니다. |
| 179 | `native.json` | `network.err.npcap_install_failed` | `status` | Npcap 설치가 완료되지 않았습니다(종료 코드 {status}). 기존 네트워크 구성은 변경되지 않았습니다. |
| 180 | `native.json` | `network.err.packet_windows_only` | - | 가상 머신별 업링크는 Windows에서만 지원됩니다 |
| 181 | `native.json` | `network.err.npcap_missing` | - | 완전하고 사용 가능한 Npcap 설치가 감지되지 않았습니다. 다운로드해 설치하거나 복구하세요. |
| 182 | `native.json` | `network.err.adapter_guid_invalid` | - | 업링크 어댑터 식별자가 올바르지 않습니다 |
| 183 | `native.json` | `network.err.pcap_open` | - | 선택한 업링크의 Npcap 인터페이스를 열 수 없습니다 |
| 184 | `native.json` | `network.err.pcap_settings` | - | 가상 머신별 업링크 캡처 설정을 적용할 수 없습니다 |
| 185 | `native.json` | `network.err.pcap_activate` | - | 선택한 업링크를 활성화할 수 없습니다. Npcap이 활성화되어 있고 어댑터가 연결되어 있는지 확인하세요. |
| 186 | `native.json` | `network.err.pcap_link_type` | - | 선택한 업링크가 Npcap 이더넷 호환 모드가 아닙니다 |
| 187 | `native.json` | `network.err.pcap_filter_compile` | - | 업링크 캡처 필터를 컴파일할 수 없습니다 |
| 188 | `native.json` | `network.err.pcap_filter_apply` | - | 업링크 캡처 필터를 적용할 수 없습니다 |
| 189 | `native.json` | `network.err.pcap_nonblock` | - | 논블로킹 업링크 캡처를 활성화할 수 없습니다 |
| 190 | `native.json` | `network.err.pcap_disconnected` | - | 업링크 캡처 인터페이스 연결이 끊어졌습니다 |
| 191 | `native.json` | `network.err.frame_length` | - | 이더넷 프레임 길이가 올바르지 않습니다 |
| 192 | `native.json` | `network.err.pcap_send` | - | 선택한 업링크로 패킷을 전송하지 못했습니다 |
| 193 | `native.json` | `network.err.wmi_query` | `name` | Windows {name} 정보를 읽을 수 없습니다 |
| 194 | `native.json` | `network.err.management_ports` | - | Guest Tools 관리 채널 포트가 올바르지 않습니다 |
| 195 | `native.json` | `network.err.management_channel` | - | Guest Tools 관리 채널을 열 수 없습니다 |
| 196 | `native.json` | `network.err.args_escape` | - | 네트워크 인수가 완성되지 않은 이스케이프 문자로 끝납니다 |
| 197 | `native.json` | `network.err.args_quote` | - | 네트워크 인수에 닫히지 않은 따옴표가 있습니다 |
| 198 | `native.json` | `network.err.args_entry` | - | 다른 네트워크 구성 항목이 존재합니다. 사용자 지정 네트워크 인수를 먼저 정리하세요. |
| 199 | `native.json` | `network.err.args_separate` | - | 네트워크 옵션과 값은 별도의 인수로 분리해야 합니다 |
| 200 | `native.json` | `network.err.args_value` | - | 네트워크 인수에 값이 누락되었습니다 |
| 201 | `native.json` | `network.err.args_duplicate_field` | - | 네트워크 인수에 중복된 필드가 있습니다 |
| 202 | `native.json` | `network.err.args_duplicate_main` | - | 기본 네트워크 net0이 중복되어 변경하지 않았습니다 |
| 203 | `native.json` | `network.err.args_main_unknown` | - | 가상 머신의 기본 어댑터를 고유하게 식별할 수 없습니다. 브리지 모드로 전환하기 전에 NAT를 켜고 저장하세요. |
| 204 | `native.json` | `network.err.args_custom_override` | - | 사용자 지정 기본 네트워크 속성이 구성을 덮어쓰고 있어 변경하지 않았습니다 |
| 205 | `native.json` | `network.err.args_generated_read` | - | 가상 머신의 생성된 네트워크 인수를 읽을 수 없습니다 |
| 206 | `native.json` | `network.err.args_generated_mismatch` | - | 생성된 기본 네트워크 인수가 선택한 모드와 일치하지 않습니다 |
| 207 | `native.json` | `network.err.args_mac_missing` | - | 기본 어댑터 식별자를 확인할 수 없습니다 |
| 208 | `native.json` | `network.err.packet_port` | - | 가상 머신별 업링크 채널 포트가 올바르지 않습니다 |
| 209 | `native.json` | `validate.invalid_network_mode` | - | 네트워크 모드로 끔, NAT 또는 브리지 중 하나를 선택하세요 |
| 210 | `native.json` | `validate.bridge_uplink_required` | - | 브리지 네트워크에 사용할 업링크 어댑터를 선택하세요 |
| 211 | `native.json` | `runtime.install_in_use` | - | 이 런타임을 사용 중인 가상 머신을 종료한 뒤 가져오기를 다시 시도하세요 |
| 212 | `native.json` | `vmstart.nested_vmx.invalid` | - | 중첩 가상화 설정을 읽을 수 없어 기본 CPU 설정으로 시작합니다. |
| 213 | `native.json` | `vmstart.nested_vmx.unavailable` | - | 현재 Windows 호스트 및 인터럽트 컨트롤러 설정에서는 중첩 가상화를 사용할 수 없습니다. |
| 214 | `native.json` | `err.clone.backing_in_use` | `clone` | “{clone}”이(가) 이 디스크에 의존하고 있으므로 계속하기 전에 먼저 삭제하세요 |
| 215 | `native.json` | `err.clone.disk_busy` | - | 이 디스크에서 진행 중인 작업이 끝난 뒤 다시 시도하세요 |
| 216 | `native.json` | `err.clone.registry_busy` | - | 다른 가상 머신 작업이 끝난 뒤 다시 시도하세요 |
| 217 | `native.json` | `err.clone.disk_running` | `name` | 사용 중인 디스크를 복제하기 전에 “{name}”을(를) 먼저 종료하세요 |

## 5. 제외된 구버전·포크 전용 키 요약 (326건)

- `core.json` 8건, `plugins.json` 1건, `native.json` 317건(포크 전용 업데이트 차단·복구 키 및 내장 플러그인 이관 키)은 공식 `v0.2.12` 기본 카탈로그에 존재하지 않으므로 L1 언어팩에서 제외하여 `locale-stale` 경고 0건을 달성했습니다. 전체 목록은 `diff/deleted.json`에 보존되어 있습니다.
