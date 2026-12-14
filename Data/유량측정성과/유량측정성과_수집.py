"""
물모아(국가 통합물관리정보플랫폼) Open API 수집기 — 수문조사연보 '유량 측정성과'(현장 실측 유량·유속·단면)

왜: 홍수통제소 일유량(수위→유량 환산)은 '수위-유량 관계곡선'으로 만든 값이다. 유량 측정성과는 사람이 직접
    재어 본 값(하폭·단면적·평균 유속·유량)이라 ① 관계곡선 점검 ② 실제 유속(전달 시간 가정 0.3~1 m/s 점검)
    ③ 관측소 사이 유량 비(면적 비례 가정 점검)에 쓴다.

폴더 구성 (이 코드가 있는 폴더 기준)
    유량측정성과_수집.py                         이 코드
    유량측정성과.env                             인증키  MULMOA_KEY=...   (git 에 올리지 않음, .gitignore)
    site_code/물모아_수위관측소_<대권역>.csv      waterLevel/stationList 로 받은 관측소 목록(코드·이름·관할기관)
    raw_data/flowMeasurement/<관측소코드>.json    관측소별 응답(받은 그대로). 이미 있으면 건너뜀(이어받기)
    raw_data/_수집기록.csv                        관측소별 결과코드·건수·시각(다시 돌릴 때 참고)
    data/유량측정성과_한강.csv                    결합: raw_data 전체를 읽어 한 표로(열 설명은 columns.csv)
    data/유량측정성과_columns.csv                 열 이름 설명
    data/유량측정성과_관측소요약.csv              관측소별 측정 횟수·기간·유량·유속 범위

필요 패키지
    pip install requests pandas

실행 (맥미니·윈도우 공통, 이 폴더에서)
    python 유량측정성과_수집.py --test        키 확인 + 관측소 목록 + 신천교(1022670) 1곳만 받아 응답 형식 출력(처음에 꼭 실행)
    python 유량측정성과_수집.py               한강 대권역 관측소 전체 수집 → 결합
    python 유량측정성과_수집.py --codes 1022670 1022668   지정 관측소만
    python 유량측정성과_수집.py --refresh     이미 받은 관측소도 다시 받음
    python 유량측정성과_수집.py --merge-only  수집 없이 raw_data 전체만 다시 결합

API (2026-12-10 물모아 '오픈 API 서비스 > 수문조사연보 > 유량 측정성과' 안내문 기준, 자세히는 API활용가이드.md)
    https://mulmoa.go.kr/api/v1/flowMeasurement/flowMeasurementData?apikey=...&stationCodes=...&pSYY=YYYY&pEYY=YYYY&output=json
    결과코드 00 정상 / 10 잘못된 파라미터 / 22 호출 한도 초과 / 30 등록 안 된 키 / 31 사용할 수 없는 키(비활성·차단·승인대기) / 99 기타
"""

# ==================================================================
# ★ 설정 — 여기만 바꾸면 됩니다
# ==================================================================
BASINS = ["10"]          # 대권역 코드: 10 한강(기본). 11 안성천, 12 한강서해, 13 한강동해 도 한강 권역이면 추가
YEAR_FROM = None         # 조회 시작 연도 pSYY(예: 2000). None = 보내지 않음(전체)
YEAR_TO = None           # 조회 종료 연도 pEYY. None = 보내지 않음
MUST_CODES = [           # 관측소 목록에 없어도 꼭 받을 곳(연구 범위: 신천·포천·한탄강)
    "1022660",   # 양주시(발운2교)  신천 상류
    "1022668",   # 동두천시(송천교) 신천 중류(집수 178 km²)
    "1022670",   # 연천군(신천교)   신천 측정소 유량(집수 329 km²)
    "1022650",   # 포천시(영평교)   포천 측정소 유량
    "1022648",   # 포천시(은현교)
    "1022680",   # 연천군(사랑교)   한탄강
    "1022662",   # 연천군(차탄교)
    "1021680",   # 연천군(임진교)
]
TEST_CODE = "1022670"
ENV_FILE = "유량측정성과.env"
SLEEP_SEC = 0.3          # 요청 간격(초). 호출 한도(22)가 나오면 늘린다
TIMEOUT = 60
MAX_RETRY = 4
# ==================================================================

import argparse
import csv
import json
import sys
import time
import unicodedata
from datetime import datetime
from pathlib import Path

import pandas as pd
import requests

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "raw_data" / "flowMeasurement"
LOG_FILE = BASE_DIR / "raw_data" / "_수집기록.csv"
DATA_DIR = BASE_DIR / "data"
SITE_DIR = BASE_DIR / "site_code"
HRFCO_SITE = BASE_DIR.parent / "수위" / "site_code" / "홍수통제소_수위관측소.csv"   # 목록 API 가 안 될 때 대신 쓰는 관측소 목록

API_FLOW = "https://mulmoa.go.kr/api/v1/flowMeasurement/flowMeasurementData"
API_LIST = "https://mulmoa.go.kr/api/v1/waterLevel/stationList"
# 물모아 서버는 requests 기본 머리글(User-Agent: python-requests/…)을 'Request Blocked'(HTTP 400)로 막는다(2026-12-14 확인).
# 이 수집기 이름을 밝히는 머리글을 붙이면 정상(200) 응답이 온다.
HEADERS = {"User-Agent": "flowmeas-collector/1.0 (research; python)", "Accept": "application/json"}
MAX_BLOCKED = 3          # 'Request Blocked' 가 연달아 이만큼 나오면 멈춘다(계속 두드리지 않음)
KEY_NAMES = ["MULMOA_KEY", "MULMOA_API_KEY", "APIKEY", "API_KEY", "KEY"]
STOP_CODES = {"30": "등록되지 않은 API 키", "31": "사용할 수 없는 API 키(비활성·차단·승인대기)", "22": "호출 한도 초과"}

COLUMNS = [  # (열, 원래 이름, 설명, 단위)
    ("obscd", "(요청값)", "관측소코드(요청한 stationCodes, 응답에는 없음)", ""),
    ("obs_name", "OBSVTR_NM", "지점명", ""),
    ("date", "OBSRVN_YMD", "측정 날짜(YYYY-MM-DD)", ""),
    ("t_start", "OBSRVN_BGNG_HR", "측정 시작 시분(HHMM)", ""),
    ("t_end", "OBSRVN_END_HR", "측정 종료 시분(HHMM)", ""),
    ("wl_start_m", "BGNG_WTLV", "시작 수위", "m"),
    ("wl_end_m", "END_WTLV", "종료 수위", "m"),
    ("wl_avg_m", "AVG_WTLV", "평균 수위", "m"),
    ("width_m", "WR", "하폭", "m"),
    ("area_m2", "CRSAR", "단면적", "m²"),
    ("vel_ms", "FVLC", "평균 유속", "m/s"),
    ("flow_cms", "VLFL", "유량", "m³/s"),
    ("method", "MSRMT_MTHD_CN", "측정 방법(유속계·ADCP 등)", ""),
    ("ref", "REF_LTRT", "인용 문헌", ""),
    ("source", "", "MULMOA_flowMeasurement", ""),
]
RENAME = {orig.lower(): col for col, orig, _, _ in COLUMNS if orig and not orig.startswith("(")}
NUM_COLS = ["wl_start_m", "wl_end_m", "wl_avg_m", "width_m", "area_m2", "vel_ms", "flow_cms"]


# ------------------------------------------------------------------
# 공통
# ------------------------------------------------------------------
def nfc(s) -> str:
    return unicodedata.normalize("NFC", str(s))


def find_file(name: str, folder: Path = BASE_DIR) -> Path | None:
    if folder.is_dir():
        for p in folder.iterdir():
            if nfc(p.name) == nfc(name):
                return p
    return None


def read_key() -> str:
    p = find_file(ENV_FILE)
    if p is None:
        sys.exit(f"[오류] {ENV_FILE} 이 {BASE_DIR} 에 없습니다. 'MULMOA_KEY=인증키' 한 줄로 만드세요.")
    vals = {}
    for line in p.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            vals[k.strip().upper()] = v.strip().strip('"').strip("'")
    for k in KEY_NAMES:
        if vals.get(k):
            return vals[k]
    if len(vals) == 1:
        return next(iter(vals.values()))
    sys.exit(f"[오류] {ENV_FILE} 에서 키를 찾지 못했습니다(이름: {', '.join(KEY_NAMES)}).")


def mask(text: str, key: str) -> str:
    """출력·기록에 키가 나오지 않게 가린다."""
    return str(text).replace(key, key[:4] + "…(가림)") if key else str(text)


def find_code(obj):
    """응답 어디에 있든 결과코드·메시지를 찾는다. ({"response":{"header":{resultCode}}} / {"result":{code,msg}} 둘 다)"""
    if isinstance(obj, dict):
        low = {str(k).lower(): v for k, v in obj.items()}
        for ck, mk in (("resultcode", "resultmsg"), ("code", "msg")):
            if ck in low and not isinstance(low[ck], (dict, list)):
                return str(low[ck]).strip(), str(low.get(mk, "")).strip()
        for v in obj.values():
            r = find_code(v)
            if r:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = find_code(v)
            if r:
                return r
    return None


def find_rows(obj):
    """응답 안의 '자료 행 목록'(dict 들의 list)을 찾는다. list → item 처럼 한 단계 더 싸여 있어도 찾음."""
    if isinstance(obj, list):
        if obj and all(isinstance(x, dict) for x in obj) and not any(isinstance(v, (dict, list)) for v in obj[0].values()):
            return obj
        for v in obj:
            r = find_rows(v)
            if r is not None:
                return r
    elif isinstance(obj, dict):
        for k in ("list", "items", "item", "body", "data", "response"):
            for kk, v in obj.items():
                if str(kk).lower() == k:
                    r = find_rows(v)
                    if r is not None:
                        return r
                    if isinstance(v, dict) and v and not any(isinstance(x, (dict, list)) for x in v.values()) and len(v) > 3:
                        return [v]          # 1건이면 dict 하나로 올 수 있음
    return None


def call(url: str, params: dict, key: str):
    """요청 1회(재시도 포함). 반환: (결과코드, 메시지, json 또는 None, 원문 텍스트)."""
    last = ""
    for i in range(MAX_RETRY):
        try:
            r = requests.get(url, params={"apikey": key, "output": "json", **params}, headers=HEADERS, timeout=TIMEOUT)
            text = r.text
            try:
                js = r.json()
            except ValueError:
                if "Request Blocked" in text:            # 서버 차단: 다시 보내도 같으므로 바로 돌려줌
                    return "BLOCKED", f"HTTP {r.status_code} Request Blocked", None, ""
                last = f"JSON 아님(HTTP {r.status_code}): {text[:200]}"
                time.sleep(2 * (i + 1))
                continue
            code, msg = find_code(js) or ("", "")
            if code == "99" and i < MAX_RETRY - 1:     # 서버 기타 오류는 잠시 뒤 다시
                time.sleep(3 * (i + 1))
                continue
            return code, msg, js, text
        except requests.RequestException as e:
            last = f"{type(e).__name__}: {e}"
            time.sleep(3 * (i + 1))
    return "NET", mask(last, key), None, ""


def stop_if_fatal(code, msg):
    if code in STOP_CODES:
        print(f"\n[중단] 결과코드 {code}: {STOP_CODES[code]} — {msg}")
        if code == "31":
            print("  → 물모아 '오픈 API 인증키 관리'(https://mulmoa.go.kr/web/openapi/manage)에서 키 상태가 '승인'인지 확인하세요.")
        if code == "22":
            print("  → 오늘 호출 한도를 넘었습니다. 내일 같은 명령을 다시 실행하면 받은 관측소는 건너뛰고 이어 받습니다.")
        sys.exit(2)


# ------------------------------------------------------------------
# 관측소 목록
# ------------------------------------------------------------------
def station_list(key: str) -> pd.DataFrame:
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    frames = []
    for b in BASINS:
        code, msg, js, _ = call(API_LIST, {"bsncd": b}, key)
        stop_if_fatal(code, msg)
        rows = find_rows(js) if js is not None else None
        if code == "00" and rows:
            df = pd.DataFrame(rows)
            df.columns = [str(c).lower() for c in df.columns]
            df["bsncd"] = b
            df.to_csv(SITE_DIR / f"물모아_수위관측소_{b}.csv", index=False, encoding="utf-8-sig")
            print(f"  관측소 목록(대권역 {b}): {len(df)}곳 → site_code/물모아_수위관측소_{b}.csv")
            frames.append(df)
        else:
            print(f"  [경고] 관측소 목록(대권역 {b}) 실패: {code} {msg}")
        time.sleep(SLEEP_SEC)
    if frames:
        df = pd.concat(frames, ignore_index=True)
        return df.rename(columns={"obsnm": "name"})[["obscd", "name", "bsncd"] + [c for c in ("mngorg",) if c in df]]
    # 대체: 홍수통제소 수위관측소 제원에서 한강(코드 앞자리 1) 관측소
    if HRFCO_SITE.exists():
        h = pd.read_csv(HRFCO_SITE, dtype=str, encoding="utf-8-sig")
        h = h[h["code"].str.startswith("1")]
        print(f"  [대체] 홍수통제소 수위관측소 제원에서 한강 관측소 {len(h)}곳을 씀")
        return pd.DataFrame({"obscd": h["code"], "name": h["name"], "bsncd": "10"})
    sys.exit("[오류] 관측소 목록을 만들 수 없습니다. --codes 로 관측소를 지정하세요.")


# ------------------------------------------------------------------
# 수집
# ------------------------------------------------------------------
def log_row(rec: dict):
    new = not LOG_FILE.exists()
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG_FILE, "a", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["obscd", "code", "msg", "n", "time"])
        if new:
            w.writeheader()
        w.writerow(rec)


def fetch_station(obscd: str, key: str, refresh: bool) -> tuple[str, int]:
    out = RAW_DIR / f"{obscd}.json"
    if out.exists() and not refresh:
        return "skip", -1
    params = {"stationCodes": obscd}
    if YEAR_FROM:
        params["pSYY"] = str(YEAR_FROM)
    if YEAR_TO:
        params["pEYY"] = str(YEAR_TO)
    code, msg, js, text = call(API_FLOW, params, key)
    stop_if_fatal(code, msg)
    n = 0
    if js is not None and code in ("00", ""):
        rows = find_rows(js) or []
        n = len(rows)
        RAW_DIR.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")          # 받은 그대로(자료 없음도 저장 → 다시 안 받음)
    log_row(dict(obscd=obscd, code=code, msg=msg, n=n, time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    return code, n


def collect(codes: list[str], key: str, refresh: bool):
    t0 = time.time()
    got = empty = skip = fail = blocked = 0
    for i, c in enumerate(codes, 1):
        code, n = fetch_station(c, key, refresh)
        if code == "skip":
            skip += 1
            continue
        if code in ("00", ""):
            got += n > 0
            empty += n == 0
            blocked = 0
        else:
            fail += 1
            blocked = blocked + 1 if code == "BLOCKED" else 0
            if blocked >= MAX_BLOCKED:
                print(f"\n[중단] 서버가 {MAX_BLOCKED}번 연달아 요청을 막았습니다(Request Blocked). 받은 곳은 저장돼 있으니 "
                      "잠시(몇 시간) 뒤 같은 명령으로 이어 받으세요. 계속되면 SLEEP_SEC 를 늘리세요.")
                break
            print(f"  [실패] {c}: {code}")
        if i % 20 == 0 or i == len(codes):
            print(f"  {i}/{len(codes)}  자료 있음 {got} · 없음 {empty} · 건너뜀 {skip} · 실패 {fail}  ({time.time() - t0:.0f}초)")
        time.sleep(SLEEP_SEC)
    print(f"수집 끝: 자료 있음 {got}, 측정성과 없음 {empty}, 이미 받음 {skip}, 실패 {fail}")


# ------------------------------------------------------------------
# 결합
# ------------------------------------------------------------------
def merge(names: dict | None = None):
    files = sorted(RAW_DIR.glob("*.json")) if RAW_DIR.exists() else []
    frames = []
    for p in files:
        try:
            js = json.loads(p.read_text(encoding="utf-8"))
        except ValueError:
            print(f"  [경고] 읽을 수 없는 파일: {p.name}")
            continue
        rows = find_rows(js) or []
        if not rows:
            continue
        df = pd.DataFrame(rows)
        df.columns = [str(c).lower() for c in df.columns]
        df = df.rename(columns=RENAME)
        df.insert(0, "obscd", p.stem)
        frames.append(df)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    cols = [c for c, *_ in COLUMNS]
    if not frames:
        print("결합할 자료가 없습니다(raw_data/flowMeasurement 가 비었거나 모두 '측정성과 없음').")
        return None
    D = pd.concat(frames, ignore_index=True)
    for c in cols:
        if c not in D:
            D[c] = pd.NA
    D["source"] = "MULMOA_flowMeasurement"
    D["date"] = pd.to_datetime(D["date"].astype(str).str.replace(r"\D", "", regex=True).str[:8], format="%Y%m%d", errors="coerce").dt.strftime("%Y-%m-%d")
    for c in NUM_COLS:
        D[c] = pd.to_numeric(D[c], errors="coerce")
    for c in ("t_start", "t_end"):
        s = D[c].astype("string").str.replace(r"\D", "", regex=True)
        D[c] = s.where(s.str.len() > 0).str.zfill(4)
    for c in ("obs_name", "method", "ref"):
        D[c] = D[c].map(lambda x: nfc(x).strip() if isinstance(x, str) else x)
    extra = [c for c in D.columns if c not in cols]          # 안내문에 없던 열이 오면 뒤에 그대로 둔다
    D = D[cols + extra].sort_values(["obscd", "date", "t_start"], na_position="last")
    D.to_csv(DATA_DIR / "유량측정성과_한강.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame(COLUMNS, columns=["column", "api_name", "설명", "단위"]).to_csv(
        DATA_DIR / "유량측정성과_columns.csv", index=False, encoding="utf-8-sig")
    S = D.groupby("obscd").agg(obs_name=("obs_name", "first"), n=("date", "size"), first=("date", "min"), last=("date", "max"),
                               n_since2024=("date", lambda s: (s >= "2024-01-01").sum()),
                               q_min=("flow_cms", "min"), q_med=("flow_cms", "median"), q_max=("flow_cms", "max"),
                               v_min=("vel_ms", "min"), v_med=("vel_ms", "median"), v_max=("vel_ms", "max")).reset_index()
    S.to_csv(DATA_DIR / "유량측정성과_관측소요약.csv", index=False, encoding="utf-8-sig")
    print(f"결합: {len(D):,}행, 관측소 {D.obscd.nunique()}곳 → data/유량측정성과_한강.csv"
          + (f"  (안내문에 없던 열: {extra})" if extra else ""))
    return D


# ------------------------------------------------------------------
def test(key: str):
    print(f"[시험] 키 {mask(key, key)}")
    code, msg, js, text = call(API_LIST, {"bsncd": BASINS[0]}, key)
    print(f"  관측소 목록: 결과코드 {code} {msg}")
    stop_if_fatal(code, msg)
    rows = find_rows(js) or []
    print(f"  관측소 {len(rows)}곳, 앞 3개: {rows[:3]}")
    time.sleep(SLEEP_SEC)
    code, msg, js, text = call(API_FLOW, {"stationCodes": TEST_CODE}, key)
    print(f"  유량 측정성과({TEST_CODE}): 결과코드 {code} {msg}")
    stop_if_fatal(code, msg)
    if js is None:
        print("  [실패] 응답을 받지 못했습니다(네트워크·차단). 잠시 뒤 다시 시도하세요. 'Request Blocked'(HTTP 400)이면 "
              "짧은 시간에 요청이 많았거나 서버가 막은 것이니 SLEEP_SEC 를 늘리고 다음에 다시 실행합니다.")
        return
    rows = find_rows(js) or []
    print(f"  최상위 키: {list(js.keys()) if isinstance(js, dict) else type(js)}")
    print(f"  행 {len(rows)}개, 열: {list(rows[0].keys()) if rows else '-'}")
    for r in rows[:3]:
        print("   ", r)
    if rows:
        d = pd.DataFrame(rows)
        ycol = next((c for c in d.columns if c.lower() == "obsrvn_ymd"), None)
        if ycol:
            print(f"  측정 날짜 범위: {d[ycol].min()} ~ {d[ycol].max()}  (연도 지정 없이 요청)")
    t = BASE_DIR / "raw_data" / "_test"
    t.mkdir(parents=True, exist_ok=True)
    (t / f"{TEST_CODE}.json").write_text(text, encoding="utf-8")
    print(f"  원문 저장: raw_data/_test/{TEST_CODE}.json")


def main():
    ap = argparse.ArgumentParser(description="물모아 유량 측정성과 수집")
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--codes", nargs="+")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--merge-only", action="store_true")
    a = ap.parse_args()
    if a.merge_only:
        merge()
        return
    key = read_key()
    if a.test:
        test(key)
        return
    if a.codes:
        codes = [str(c) for c in a.codes]
    else:
        S = station_list(key)
        codes = list(dict.fromkeys(list(S["obscd"].astype(str)) + MUST_CODES))
    print(f"수집 대상 {len(codes)}곳 (요청 간격 {SLEEP_SEC}초 → 대략 {len(codes) * (SLEEP_SEC + 0.5) / 60:.0f}분)")
    collect(codes, key, a.refresh)
    merge()


if __name__ == "__main__":
    main()
