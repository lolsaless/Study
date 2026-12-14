# 물모아 Open API — 수문조사연보 유량 측정성과 (2026-12-10)

출처: 물모아(국가 통합물관리정보플랫폼, mulmoa.go.kr) > 데이터 활용 > 오픈 API > 오픈 API 서비스 > **수문조사연보 > 유량 측정성과** 탭의 안내문.
인증키는 물모아 '오픈 API 인증키 신청'(https://mulmoa.go.kr/web/openapi/apply)에서 받고, 상태는 '인증키 관리'(https://mulmoa.go.kr/web/openapi/manage)에서 본다. 키는 `유량측정성과.env`(MULMOA_KEY=…)에만 둔다.

## 확인한 것 / 미확인

| 항목 | 상태 | 근거 |
|---|---|---|
| 요청 주소·변수 이름(`apikey`, `stationCodes`, `pSYY`, `pEYY`, `output`) | 확인(안내문) | 2026-12-10 안내문 |
| 키 변수 이름이 `apikey`(소문자) | **확인(실제 호출)** | serviceKey 등으로 보내면 `resultCode 10 필수 파라미터(apikey)가 누락` |
| 결과코드 표 | 확인(안내문) | 아래 |
| 받은 키 | **사용 가능(2026-12-14)** | 12-10 에는 결과코드 31(승인대기 등), 12-14 에는 00 정상 |
| JSON 응답의 실제 모양 | **확인(12-14)** | 정상: `{"result":{"code":"00","msg"},"count":N,"list":[{소문자 열…}],"data"}`, 숫자는 숫자·빈 값은 null. 키 오류: `{"response":{"header":{"resultCode","resultMsg"}}}` |
| 연도 없이 요청하면 전체 기간이 오는지 | 확인(12-14) | 신천교: 연도 없이 309건, 2010-01-27 ~ 2024-11-15 |
| stationCodes 에 여러 코드(쉼표)를 넣을 수 있는지 | 미확인 | 코드는 한 곳씩 요청 |
| 호출 한도 | 미확인 | 결과코드 22 가 나오면 멈추고 다음 날 이어받기 |
| `HTTP 400 Request Blocked`(HTML) | **원인 확인(12-14)** | python `requests` 기본 머리글(User-Agent: python-requests/…)이면 항상 막힘. 같은 요청에 수집기 이름을 밝힌 User-Agent(`HEADERS`)를 붙이면 200. 코드는 차단 응답을 재시도하지 않고, 3번 연달아 나오면 멈춤 |
| 관측소 목록(bsncd=10) | 확인(12-14) | 375곳 |

## 1. 유량 측정성과

`GET https://mulmoa.go.kr/api/v1/flowMeasurement/flowMeasurementData`

| 변수 | 필수 | 설명 |
|---|---|---|
| apikey | 필수 | 인증키 |
| stationCodes | 필수 | 관측소코드(홍수통제소 수위관측소 코드와 같은 7자리, 예: 1022670 신천교) |
| pSYY | 선택 | 조회 시작 연도 YYYY |
| pEYY | 선택 | 조회 종료 연도 YYYY |
| output | 선택 | xml(기본) / json |

응답 열(안내문, XML 예시는 소문자)

| 원래 이름 | 설명 | 단위 | 결합본 열 |
|---|---|---|---|
| OBSVTR_NM | 지점명 | | obs_name |
| OBSRVN_YMD | 측정년월일 | YYYYMMDD | date |
| OBSRVN_BGNG_HR | 시작 시분 | HHMM | t_start |
| OBSRVN_END_HR | 종료 시분 | HHMM | t_end |
| BGNG_WTLV / END_WTLV / AVG_WTLV | 시작·종료·평균 수위 | m | wl_start_m / wl_end_m / wl_avg_m |
| WR | 하폭 | m | width_m |
| CRSAR | 단면적 | m² | area_m2 |
| FVLC | 유속 | m/s | vel_ms |
| VLFL | 유량 | m³/s | flow_cms |
| MSRMT_MTHD_CN | 측정방법(유속계·ADCP 등) | | method |
| REF_LTRT | 인용문헌 | | ref |

응답에 관측소코드가 없어서, 결합할 때 요청한 코드(파일 이름)를 `obscd` 로 붙인다.

## 2. 관측소 목록(수위·유량)

`GET https://mulmoa.go.kr/api/v1/waterLevel/stationList?apikey=…&bsncd=10&output=json`
- bsncd(대권역): 10 한강, 11 안성천, 12 한강서해, 13 한강동해, 20 낙동강 … (안내문 표). 결과: obscd, obsnm, mngorg. 안내문 예시 count 367(대권역 지정 여부 불명).
- 제원(좌표): `waterLevel/stationData?apikey=…&obscd=…` → obsnm, obscd, mggvcd, addr, lon, lat(도-분-초 문자열). 수집 코드는 쓰지 않음(좌표는 `../수위/site_code/홍수통제소_수위관측소.csv`·연구사업 `data_weather/obs_stations.csv` 에 이미 있음).
- 목록 API 가 실패하면 수집 코드는 `../수위/site_code/홍수통제소_수위관측소.csv` 의 코드 앞자리 1(한강) 관측소로 대신한다.

## 3. 결과코드

| 코드 | 뜻 | 수집 코드의 처리 |
|---|---|---|
| 00 | 정상 | 저장 |
| 10 | 잘못된 요청 파라미터 | 기록하고 다음 관측소 |
| 22 | 호출 한도 초과 | 멈춤 → 다음에 같은 명령으로 이어받기 |
| 30 | 등록되지 않은 키 | 멈춤 |
| 31 | 사용할 수 없는 키(비활성·차단·승인대기) | 멈춤 → 인증키 관리에서 상태 확인 |
| 99 | 시스템 오류 | 잠깐 뒤 재시도 |

## 4. 키가 승인된 뒤 처음 할 일

1. `python 유량측정성과_수집.py --test` → 출력된 '최상위 키'·'열'이 위 표와 같은지 확인하고, 이 문서의 '미확인' 칸을 고친다.
2. 다르면(예: 행이 다른 이름 아래 있음) `find_rows()` 만 고치면 된다.
