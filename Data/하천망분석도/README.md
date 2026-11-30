# 하천망분석도 (KRF 3.0, 국가 하천망 분석도)

2026-11-30 받아 둠. 값은 고치지 않는다(원본 그대로). 분석은 `연구사업/analysis_hantan_river/scripts/h02_network.py` 가 읽는다(경로 `config.KRF_DIR`, `pyshp` 필요).

| 폴더 | 중권역(코드) | 구간 REACH | 결절점 NODE | 집수구역 CATCHMENT |
|---|---|---|---|---|
| `KRF_3.0_ImjingangsangRyu_1021` | 임진강상류(1021) | 29 | 28 | 33 |
| `KRF_3.0_Hantan_1022` | 한탄강(1022) | 120 | 120 | 115 |
| `KRF_3.0_ImjinHaryu_1023` | 임진강하류(1023) | 55 | 55 | 54 |

- 좌표계 WGS84 경위도, 속성 문자 cp949. 속성 설명: `KRF_Attribute_Table.pdf`
- 잇는 법: 구간 세부 ID `RCH_DID` 의 `ONODE_DID`(끝 결절점) = 다음 구간의 `INODE_DID`(시작 결절점). `RCH_ID` 는 측정망 결절점에서 쪼개져 중복되므로 쓰지 않는다
- 주요 속성: `RCH_LEN` 구간 길이(km), `CUM_AREA` 구간 끝까지 누적 집수면적(km²), `CAT_DID` 집수구역, `DC_RIV_NM` 하천명.
  결절점 `WAM_NM` = 수질자동측정망(포천·한탄강·신천·미산 모두 있음), `WGM_NM` = 물환경 측정망, `WTM_NM` = 수위·수질 관측
- 점검 결과(2026-11-30): 세 권역 합쳐 끊긴 구간 0, 출구 1곳(임진강 → 한강 하구), 집수구역 없는 구간 0
