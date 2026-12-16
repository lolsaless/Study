# GC/MS User Guide — Agilent MassHunter Workstation Software for 5975/5977 Series GC/MSD (한글 매뉴얼)

> 원본: GCMS597X_Masshunter한글메뉴얼.pdf (103쪽). `<!-- PDF p.N -->` 주석은 원본 PDF의 쪽 번호이며, 목차의 (p.N)은 원본 하단 인쇄 쪽 번호입니다. 그림(스크린샷·사진)은 포함되지 않았습니다.

<!-- ===== PDF p.1 ===== -->

*(표지)* Agilent MassHunter Workstation Software for 5975/5977 Series GC/MSD — GC/MSD User Guide

<!-- ===== PDF p.2 ===== -->

## 목차

- 장비 점검 사항 (Maintenance) (p.3)
- MassHunter Acquisition Software (p.20)
- MSD Chemstation Software (p.42)
- MassHunter Qualitative Analysis (p.62)
- MassHunter Quantitative Analysis (p.80)

<!-- ===== PDF p.3 ===== -->

# 장비 점검 사항 (Maintenance)

**목차**

- MSD 하드웨어 설명 (p.3)
- Column 세팅 (p.4)
- GC/MSD 전원키기 (MSD Pump down) (p.6)
- GC/MSD 전원끄기 (MSD Vent) (p.7)
- GC/MSD AutoTune 하기 (p.8)
- AutoTune 체크 사항 (p.10)
- Air/Water 체크 (p.12)
- MSD parameter 변경 (filament, source Temp.) (p.13)
- Early Maintenance Feedback (EMF) 설정 (p.14)
- Septum 교체 (p.15)
- Liner 교체 (p.16)
- Parts Finder Tool 활용하기 (p.17)
- Ion Source Cleaning (p.18)

<!-- ===== PDF p.4 ===== -->

## MSD 하드웨어 설명

*(원본 페이지는 그림만 있음)*

<!-- ===== PDF p.5 ===== -->

## Column 세팅

펌프 종류별 기기 유량 정보

| 2차 펌프 종류 | 최적 유량 | 최대 권장 | 최대 유량 | 최대 컬럼 id |
|---|---|---|---|---|
| Diffusion Pump | 1 mL/min | 1.5 mL/min | 2 mL/min | 250 mm |
| Turbo Pump | 1 ~ 2 mL/min | 4 mL/min | 6.5 mL/min | 530 mm |

정상적으로 컬럼을 연결하고 MSD를 Pumpdown을 하여 진공이 안정화 되었을때 다음과 같은 진공도를 기대 할 수 있다. 아래에 표시 되어 있는 압력수치와 많이 차이가 난다면, MSD 쪽의 컬럼 장착 길이가(1 ~ 2mm 노출) 길거나 짧게 연결 되어 있을 수 있다.

또는 Air Leak(system leak)를 의심하여 볼 수 있다.

단, 기기별 또는 노후화 정도의 차이로 아래의 압력 기대치보다 30% 까지 다를 수 있다.

| 컬럼 유속 mL/min | Turbo Pumpo 이온게이지 압력 기대치 | Diffusion Pumpo 이온게이지 압력 기대치 |
|---|---|---|
| 0.5 | 3.18E-06 | 2.18E-05 |
| 0.7 | 4.42E-06 | 2.59E-05 |
| 1 | 6.26E-06 | 3.66E-05 |
| 1.2 | 7.33E-06 | 1.46E-05 |
| 2 | 1.24E-05 | 7.33E-05 |
| 3 | 1.86E-05 | 1.12E-04 |
| 4 | 2.48E-05 |  |
| 6 | 3.75E-05 |  |

가장 많이 사용하는 S/SL(split/splitless) Inlet의 경우 아래와 같이 페럴(ferrule)위로 컬럼이 4 ~ 6 mm 노출되도록 연결한다.

연결을 보다 쉽게 하기 위해서는 아래 표시되어 있는 격막(사용한 septum)을 밑에 끼워 너트 등이 움직이지 않게 고정하고 장착할 수 있다.

MMI(Multi-Mode Inlet)의 경우 페럴(ferrule)위로 컬럼이 10 mm 노출되도록 연결한다. (길이가 상이함)

<!-- ===== PDF p.6 ===== -->

Transfer Line으로 GC로 부터 연결된 MSD의 경우 다음과 같이 컬럼을 세팅한다.

컬럼을 연결하기 위해 기기를 Vent 시키고 난 이후에 옆의 side panel을 열였다면 정면의 유리 부분에서 위에 표시된 부분이 보인다.

Transfer line 끝으로 컬럼이 1 – 2 mm 정도 노출 되게 길이를 조절 후에 column nut를 조여 준다.

세라믹 팁(흰색) 부분을 기준으로 하는 것이 아니라 Transfer line 끝을 기준으로 길이를 맞 춘다. 또한 기존의 5973 또는 5975 의 경우 세라믹 팁이 없는 Inert Source 연결과 동일 함으로 5977의 Inert source와 동등하게 장착하면 된다.

5977 MSD의 경우 장착되는 Ion Source의 종류에 따라 Transfer line의 팁을 다르게 장착하여야 한다.

**Extraction Source**

**Inert Source**

poly groove 등을 사용하여 손으로 조여 준다 도구를 사용하지 않는다

**CI Source**

1,2,3 순서로 Transfer line에 끼우고 손으로 나사를 조여준다.

<!-- ===== PDF p.7 ===== -->

## GC/MSD 전원키기 (MSD Pump down)

MSD 에서 배출 밸브(VENT VALVE) 손잡이를 시계방향으로 돌려 밸브를 닫는다.

소스 전원 케이블과 측면 기판 케이블을 연결하고, 소스전원 케이블 옆, 또는 가운데 부분의 FAN이 있는 부분을 손으로 눌러주어 사이드 패널이 밀착되게 하면서 아래의 전원 버턴을 눌러준다. (대각선으로 위치한 나비나사는 안 조여주어도 된다.)

로터리 펌프에서 콸콸 소리가 나면서 압력이 떨어지기 시작한다. 이때 로터리 펌프 에서 나는 소리가 1분이내 작아져야 정상적으로 압력이 떨어지는 것이다.

만약 계속해서 소리가 난다면 측면 기판이나 컬럼 연결 부위에서 다량의 공기가 새어 들어가는 것이므로 전원을 끄고 연결이나 밀폐상태를 확인 후 다시 전원을 켜준다.

MassHunter 아이콘을 클릭하여 소프트웨어를 실행시킨 후에 우측에 있는 Vacuum control 아이콘을 클릭하고 Pump Down 을 눌러준다. 이후에 안내 메세지에 따라 OK 를 클릭한다. 최소 2시간 이후에 Autotune을 수행 후 사용한다.

터보펌프는 3 ~ 4 단계로 가속을 하여 약 30분걸쳐 속도가 100%에 도달한다.

(기존은 5분 이내에 100% 도달)

장비 전원을 먼저 키고(Auto pump down) 소프트웨어를 실행시키면 하얀 화면이 나타나면서 터보 스피드가 100% 도달할 때까지 실행이 안된다. (Computer down이 아니다)

– 약 30분 간(Auto pump down이 완료되고나서) 기다리며 된다

<!-- ===== PDF p.8 ===== -->

## GC/MSD 전원끄기 (MSD Vent)

MassHunter Acquisition 화면에서 맨 우측 아이콘을 클릭하고 Vacuum Control 창이 나타나면 VENT를 클릭하고, 다음 안내 메세지에 따른다.

Vent Cycle은 터보펌프를 천천히 감속하고, MSD 내부 온도(Ion source, Quadurupole)를 천천히 떨어뜨린(100도 이하) 후에 종료 된다.

5973, 5975 MSD의 Vent cycle 은 약 40분이 소요 되며, 5977 MSD의 경우 fast vent mode를 지원 함으로 약 25분 소요가 된다.

Vent cycle이 완료 되었다는 메세지가 나오면, 장비 전체의 전원을 차단 시킨다.

빠른 Maintenance (Column 교체, Ion source cleaning, filament 교체 등)를 위해 아래 사진의 배출 밸브(Vent valve)를 반시계 방향으로 돌려 열어 준다.

(MSD Chamber 내부는 장비 전원을 차단해도 안전할 정도로 압력이 높아진 것이지 대기압과 같은 상태가 아니라 MSD 측면이 열리지 않는다.)

<!-- ===== PDF p.9 ===== -->

## GC/MSD AutoTune 하기

Auto tune은 기기의 현재 상태에서 최적의 질량 정확도와 감도를 가지기 위해 PFTBA를 이용하여 기기를 보정 하는 작업을 말한다.

기기 전원을 처음 켰을때는 반드시 Autotune을 해주어야 한다.

많은 시료를 분석하고 나면 Ion source 부분이 오염되므로 이전의 autotune을 수행했을 당시와 장비의 상태가 변하게 된다. 변화된(또는 오염된) 기기 상태에 맞는 최적의 감도를 위해 autotune을 정기적으로 수행하고 분석하여야 한다.

(주기는 분석량또는 시료의 상태에 다라 상이하다)

Autotune 수행이 후에는 반드시 STD를 다시 분석하여 검량선을 재 작성해야 한다.

#### 방법 #1

<!-- ===== PDF p.10 ===== -->

#### 방법 #2

1. 상단 메뉴 View 에서 Tune and Vacuum Control을 클릭하여 Tune을 할 수 있는 창으로 이동
2. Autotune을 클릭하여 Tune 을 수행한다
3. Tune이 끝나면 상단 메뉴 View 에서 Instrument Control을 클릭 하여 원래의 창으로 돌아간다.

MSD의 앞의 유리창에 보이는 Source 종류에 따라 Tune 메뉴 선택을 다르게 한다.

왼쪽에 보이는 source는 Extraction Ion Source로 반드시 **Extraction Source Tune(Etune.U)를 선택**

왼쪽에 보이는 source는 Inert Ion Source로 반드시 **Autotune(Atune.U)를 선택**

<!-- ===== PDF p.11 ===== -->

## AutoTune 체크 사항

5977MSD의 경우 EI mode Ion source가 두가지 타입이다. (Inert source, Extractor source)

Inert source의 경우 Atune.U로, Extractor source의 경우 Etune.U로 자동 저장되며 분석 method를 작성할 때 Tune file을 지정해야 하므로 어떠한 이름으로 저장되는지 기억해야 한다.

Repeller의 경우 Extractor source의 경우 “0” 값을 가지며, Inert source의 경우 대략 “20 ~ 32” 사이값을 가진다. 33이 넘어을 경우 Source의 오염 가능성을 의심할 수가 있다 (33 이상의 값이라고 무조건 source cleaning을 해야 하는 것은 아니다.)

EM volts의 경우 초기값 또는 source cleaning 이후 초기 EM setting 값보다 500 ~ 600이 높아지면 Source가 오염 된 것으로 보이며 이때 source cleaning을 해주는 것이 좋다.

예) 위의 세팅인 1200을 초기 값으로 보고 다음에 autotune을 수행시 1700~1800 값이 나오면 MSD Vent 후에 source cleaning을 수행한다.

M/Z 18(H2O), 28(N2)의 양이 Y축으로 보았을때 0.1(10%) 이하로 존재하여야 한다.

<!-- ===== PDF p.12 ===== -->

Source의 종류에 따라 Rel Abound 의 비율이 다르다. (자세한 비율의 영문메뉴얼 또는 엔지니어에게 문의한다.)

둘중 하나의 비율 을 확인하여 기기 상태를 판단한다.

Mass 69의 Rel Abound 항목이 항상 100% 로 표기되어 이를 기준으로 다른 질량에 대한 높이 비율이 계산된다.

Inert Source의 경우 M/Z 219가 통상 70~120% 값을 가지며 이보다 낮으면 오염을 의심

Extraction Source의 경우 M/Z 219가 100%이상의 값을 가진다 80%이하의 경우 오염을 의심.

<!-- ===== PDF p.13 ===== -->

## Air/Water 체크

앞선 Autotune을 통하여 Air/Water check도 가능 하지만 Air/Water check를 통해 따로 장비의 테스트도 가능하다.

View → Tune and Vacuum Control 을 눌러 창을 전환하고 다시 상단의 메뉴에서 Tune → Air / Water Check를 눌러 수행한다.

약 3분의 시간이 경과 후에 아래와 같이 결과와 Print 출력이 된다.

<!-- ===== PDF p.14 ===== -->

## MSD parameter 변경 (filament, source Temp.)

5977MSD의 경우 filament가 두개가 존재하여 하나가 끊어지면 다른 filament로 변경하여 사용할 수 있다.

아래의 그림과 같이 클릭하고 필라멘트 번호를 바꾸어 주고 변경 사항에 대해서 save를 해준다.

1에서 2(또는 2에서 1)로 변경

PAH, PCB, Phthalate,또는 농약류 분석등 고온의 B.P. 를 가지는 물질을 분석할 경우, Source 온도를 높여주어 분석하는 것이 감도의 안정성과 Source의 오염을 줄일 수 있다.

Source 230, Quad 150이 기본 설정 온도이며, 위의 물질을 분석시 권장되는 온도는 Source 250(또는 270), Quad 180(또는 200) 이다.

아래의 그림과 같이 Source의 온도를 변경 할 수 있다.

<!-- ===== PDF p.15 ===== -->

## Early Maintenance Feedback (EMF) 설정

다음과 같이 Early Maintenance Feedback를 통해 기기 유지 보수에 관한 알림을 지정 할 수 있다.

Instrument → Maintenance를 선택

나타난 화면의 항목을 수정, 추가 및 기존 count reset을 통해 다음 알림에 관한 시점을 지정 할 수 있다.

이를 통해 기기 유지 보수를 사전 알림을 통해 미리 조치 할 수 있다.

<!-- ===== PDF p.16 ===== -->

## Septum 교체

Syringe를 이용하여 분석을 수행하게 되면 주입 횟수가 많아 짐에 따라 Septum의 구멍이 커져서 Leak가 발생하여 Pressure가 저하되어 분석 진행이 안된다.

따라서 Septum 교체를 해주어야 한다.

새로운 Septum

1 injection

100 injections 700 injections

이 부분을 손으로 풀어서 안에 있는 Septum을 교체 한다.

교체할 Septum은 손으로 만지는 것이 아니라 핀셋등을 이용하여 오염 물질이 묻지 않게 교체 한다.

교체 하기 전에 Inlet의 온도 때문에 화상을 입을 수 있으므로 GC의 Panel에서 Inlet Temp 및 갑작스런 압력 변화로 기기의 무리를 주지 않기 위해 Pressure를 OFF 로 만들고 나서 약 30분 시간이 경과한 이후에 교체 한다.

교체 주기는 분석 약 200개 정도를 주기로 하지만 분석 주기에 따라서 짧아 질 수도 있다.

<!-- ===== PDF p.17 ===== -->

## Liner 교체

시료의 주입 횟수가 많아 지거나 Matrix가 지저분한(유색의 smaple)을 분석시에 Liner의 오염에 의하여 Baseline이 지져분 해져서 분석의 감도가 저하될 수 있다. 이때 Liner를 교체 해주어야 한다.

Liner 의 교체 주기는 필요시에 따라서 한다.

Ghost peak 가 나타나거나, Baseline 이 상승 또는 Liner 확인 시 좌측과 같이 오염된 spot이 나타 나면 교체 하여 준다.

오염된 Liner 교체 하기 전에 Inlet의 온도 때문에 화상을 입을 수 있으므로 GC의 Panel에서 Inlet Temp 및 갑작스런 압력 변화로 기기의 무리를 주지 않기 위해 Pressure를 OFF 로 만들고 나서 약 30분 시간이 경과한 이후에 교체 한다.

아래의 사진과 같이 노란색 손잡이를 잡고 앞쪽으로 당겨주면(7시 방향) 위로 들어 올릴 수 있다.

핀셋 등을 이용하여 Liner를 교체 하고 Inlet 상단 부분을 홈에 맞추어 잘 끼운다음, 노란색 손잡이 부분을 뒤로 돌려준다(10시 방향)

최대한 밀착 시키기 위해 힘을 주어서 돌리는 것이 아니고, 90도 이상의 각도로 꺽이는 정도(10시 방향) 로 조여 주면 된다.

<!-- ===== PDF p.18 ===== -->

## Parts Finder Tool 활용하기

사용하는 기기의 필요한 소모품 사진(그림) 및 Part No.를 찾기 쉽게 만들어 놓은 보조 소프트웨어 이다.

기존의 두꺼운 책자의 카탈로그를 소프트웨어와 한 것이며, 또한 찾기 쉽게 소모품이 장착 되는 위치의 사진 설명까지 포함되어 있다.

바탕화면의

아이콘을 클릭하고 각 기기의 사진을 클릭하여 확인 할 수 있다

<!-- ===== PDF p.19 ===== -->

## Ion Source Cleaning

이온 소스 cleaning은 분해도와 같이 소스를 분해하고 다음 페이지의 사진에 있는 부품들을 깨끗이 cleaning 한다.

Alumina powder 를 메탄올에 섞어서 면봉을 이용하여 모든 표면을 깨끗이 닦아 준다.

일부 Alumina powder가 표면에 묻어 있을 수 있으므로 흐르는 물또는 증류수에서 면봉을 이용하여 닦아준다.

각 부품을 비이커에 담고 Methylene Chloride, Acetone, Methanol 순으로 용매를 바꾸어 가면서 Ultrasonication 을 각 15 – 20분씩 해준다. (또는 휘발성이 강한 HPLC grade의 solvents)

Dry oven(60 – 80도) 또는 He gas purge를 통해 각 소수 부품을 빠르게 말려준다. (Dry oven에서 장시간 방치시에 공기로부터 재오염이 가능하다)

분해도를 보면서 조립 이후에 MS에 장착한다.

Extractor Source 분해도 (5977MSD only)

<!-- ===== PDF p.20 ===== -->

Inert Source 분해도 (5973, 5975,5977 MSD)

Inert Source Body

**Inert Source Cleaning Part**

Repeller

Entrance Lens Drawout Cylinder

Ion Focus Lens

Drawout Plate

Interface Socket

Source Body

Extractor Source Body

**Extractor Source Cleaning Part**

Repeller

Entrance Lens

Ion Focus Lens

Extractor Lens

Insulator

<!-- ===== PDF p.21 ===== -->

# MassHunter Acquisition Software

**목차**

- 분석 Method 만들기 (p.21)
  - 1. ALS (p.24)
  - 2. Inlet (p.25)
  - 3. Column (p.27)
  - 4. Oven (p.29)
  - 5. Aux Heater (p.29)
  - 6. GC Calculators (p.30)
  - 7. GC 관련 기타 설정 (p.31)
  - 8. MSD 관련 설정 (p.32)
  - 9. Display 설정 (p.36)
- 분석하기 (p.37)
  - Single Run (하나의 시료만 분석하기) (p.38)
  - Sequence Run (여러개의 시료를 분석하기) (p.39)

<!-- ===== PDF p.22 ===== -->

## 분석 Method 만들기

#### 방법 #1

기존에 불러져 있는 Method를 확인하고 각 기기별 설정 값(instrument parameter) 를 수정하고, 다른 이름으로 저장 후 사용하는 것이다.

기존에 기기에 적용되어(load) 있는 Method 및 sequence는 실행되어 있는 소프트웨어의 Window 상단 테두리를 보면 명시되어 있다.

(본 예시에서는 Test.M 이라는 method와 20130808.sequence.xml 이라는 sequence가 불러져 있다)

Sample Injection 방법을 설정 바로가기 아이콘

- manual, CTC autosampler, Agilent ALS, Agilent Headspace, External deivice 등

Agilent ALS parameter 설정 바로가기 아이콘 (CTC 사용시 아이콘 모양 바뀜)

- 주입량 및 실린지 wash 횟수 설정

GC parameter 설정 바로가기 아이콘

- Inlet 온도, Flow/Pressure 모드, 오븐 온도, 인터페이스 온도 등 설정
- 아이콘 우측하단에 색깔로 기기의 상태를 알 수 있다
- 녹색 : Ready, 빨강 : Not ready, 노랑 : 안정화 중

MSD parameter 설정 바로가기 아이콘

- SIM, Scan mode 설정
- 아이콘 우측하단에 색깔로 기기의 상태를 알 수 있다
- 녹색 : Ready, 빨강 : Not ready, 노랑 : 안정화 중

<!-- ===== PDF p.23 ===== -->

#### 방법 #2

기본적으로 본 소프트웨어에서는 New method 라는 메뉴는 없다. 항상 기존 Method를 기반 으로 수정하여 Save as.. 개념으로 되어 있다.

New method 처럼 새로 이름을 저장하고 모든 항목에 대해 설정하는 하는 방법은 다음과 같다.

상단의 메뉴에서 Method → Edit Entrie Method 를 클릭하거나 아이콘 모음 중에서 표시한 아이콘은 클릭한다.

아래와 같이 새로운 창이 나타나면 두항목을 모두 체크하고 OK 를 선택한다.

<!-- ===== PDF p.24 ===== -->

Method Comment에 필요한 정보를 입력(선택사항) 하고 OK를 클릭한다.

Save Copy of Method With Data 항목은 예시 그림에서 체크되어 있으나, Single MSD 분석에서는 큰 영향이 없으며, Data Acquisition , Data Analysis 항목은 반드시 체크되어 있어야 한다.

7000 series GC/MS/MS 사용시 Save Copy of Method With Data 를 체크하면 데이타 처리시 많은 이점이 있으므로 체크를 권장한다.

Injection Source 에서 사용할 autosampler를 선택 후 OK를 클릭한다.

- Manual(직접주입), GC ALS(Agilent 7693 Auto Liquid Sampler), Extermal Device (외부기기 연동, 예 TD, Purge and Trap 등), CTC Autosampler(CTC autosampler, SPME 등 사용), Headspace 등 시료 주입방법 선택.

<!-- ===== PDF p.25 ===== -->

### 1. ALS

Autosampler(Agilent 7693ALS) 항목에서 다음과 같이 설정한다.

**Injection volumn 설정 (1-2uL)**

**Wash 횟수 설정 (각 2-3회)**

아래와 같이 아래의 창을 확장 시켜 Syringe가 작동되는 속도 및 기타 세부 설정도 할 수 있으며 7693ALS는 sandwich injection 도 설정 할 수 있다

<!-- ===== PDF p.26 ===== -->

### 2. Inlet

Inlet은 다음과 같은 mode로 설정 할 수 있으며 이로 인하여 결과 값이 달라질 수 있으므로 여러 가지로 테스트 이후에 분석 모드를 결정 하는 것이 좋다.

#### Split Injection (분할 주입)

Heater, Pressure, Septum Purge Flow 를 체크하고, Pressure, Septum purge flow, Total flow 등은 자동계산 되므로 설정을 바꾸지 않고 Heater 온도만 설정한다.

Mode에서 Split으로 설정하고 Spilt Ratio 값을 입력한다.

Split mode는 시료 주입시 기기적으로 일종의 dilution 효과를 주는 것이다.

- 하지만 Split ratio 5 : 1 과 10 : 1 의 피크의 차이가 2배 만큼 차이가 나는 것은 아니다.

Gas saver mode 는 분석 시간 동안 흐르는 carrier gas를 일시적으로 줄여주어 Gas의 소비량을 줄여주는 기능이다. 따라서 Gas saver mode가 실행될 시간과 소비될 가스의 유량을 입력하면 된다.

Gas saver mode를 통해 제어되는 가스는 Total flow 이다. 기본 Split ratio에 의해 Total Flow가 Gas saver mode의 유량 보다 작을 경우에는 오히려 gas 소모량이 늘어 나므로, 일반적으로 Column flow 1mL/min 이며, Split ratio가 30:1 이상일때 사용한다.

#### Pulsed Split

기본 Split mode의 응용 형태로 시료 주입시 순간적인 가압을 통해 시료가 inlet에 머무르는 시간을 작게 하고 또한 Column안에 짧은 band 모양으로 시료가 주입되길 원할때 사용한다. 일반적으로 injection Pulse Pressure 은 5 – 25 psi, 시간은 0.5min 정도 사용한다.

일부 농약 분석시 사용할 수 있다.

<!-- ===== PDF p.27 ===== -->

#### Splitless Injection (비분할 주입)

Heater, Pressure, Septum Purge Flow 를 체크하고, Pressure, Septum purge flow, Total flow 등은 자동계산 되므로 설정을 바꾸지 않고 Heater 온도만 설정한다.

Mode에서 Splitless로 설정한다.

Purge Flow to Split Vent는 20-50mL/min에 시간은 0.5-1.5min을 설정하고 Gas saver 를 체크하고 purge flow to split vent 유량 보다 적은 값(15-30mL/min)유량과 보다 많은 시간(3-5min)을 설정한다.

Purge flow to split vent 에서 설정된 유량은 vent로 빠져 나가는 유량을 의미하며, 이는 시료 주입 이후에 inlet 을 split mode로 전향되어 소모되는 gas를 통해 inlet을 cleaning 하는 효과를 준다. Purge 로 인하여 많은 gas 소모량은 gas saver mode를 통해 줄여 준다.

Septum Purge Flow Mode는 Standard 사용 권장.

Switched 는 Splitless 가 되는 시간동안(Purge flow to split vent 설정시간 전까지) Septum purge flow 를 멈추는 기능이다. 시료를 과량 주입시 일부 기화된 시료가 역류하여 septum purge flow 에 섞여 배출되며 이에 재현성이 현저히 떨어지는데 septum purge flow를 멈추고, septum purge flow가 나가는 valve를 잠그므로 기화된 모든 시료가 column에 들어가도록 하는 기능이다.

**Pulsed Split less**

기본 Splitess mode의 응용 형태로 시료 주입시 순간적인 가압을 통해 시료가 inlet에 머무르는 시간을 작게 하고 또한 Column안에 짧은 band 모양으로 시료가 주입되길 원할때 사용한다. 일반적으로 injection Pulse Pressure 은 5 – 25 psi, 시간은 0.5min 정도 사용한다.

일부 농약 분석시 사용할 수 있다.

<!-- ===== PDF p.28 ===== -->

### 3. Columns

Column에 흐르는 Gas를 Flow mode 또는 Pressure mode로 설정 할 수 있다.

Control Mode 옆의 On 에 체크 하고,Constant Flow 또는 Constant Pressure를 선택하고 우측 박스에 파란색 글자로 변한 부분에 적절 한 값을 적어준다

GC/MS system에서는 0.25mm 내경 또는 그 이하의 Column을 사용하며, 적정 유량은 Constant flow mode로 0.8 – 1.5 mL/min을 사용한다.

Post Run 항목에는 일반적으로 column에 흐르는 유량과 동등한 값을 적어준다.

장착된 column에 정확한 gas control을 위해서 Change Column 을 눌러 정확한 Column 정보를 입력하여야 한다..

<!-- ===== PDF p.29 ===== -->

Change Column 을 눌러 아래와 같은 화면이 나타나면 상단의 column 정보를 직접 입력하거나 하단의 Agilent Column을 사용시 Select from Catalog 를 눌러 아래와 같이 목록이 나타나면 제품 번호를 이용하여 검색하여 하단의 Install을 눌러 선택할 수 있다.

Column을 선택하고 길이 보정을 위해서 Calibrate column(최신버젼은 Calibrate) 눌러준다

좌측 하단의 창이 새로 나타나면 Set Length 또는 Adjust Length 를 눌러서 보정된 길이를 입력

만약 컬럼을 연결시 많은 길이를 잘라 주었다면 잘라준 길이 만큼 입력해주어야 정확한 Gas control 이 된다.

- Set Length : 전체 길이 입력
- Adjust Length : 전체에서 잘라준 길이 입력

둘중의 하나만 설정하면 된다.

<!-- ===== PDF p.30 ===== -->

### 4. Oven

Column Oven의 온도를 설정 해주는 곳으로 온도를 Control함에 따라 분석 물질의 분리도 달라지므로 최적의 분리 조건이 되도록 설정한다.

총 20단계의 온도 변화가 가능하다.

### 5. Aux Heater

GC와 MSD를 연결하는 Interface의 온도를 설정 하는 곳이다. .

- 비극성 column (HP-1, HP-5 계열) : 250 – 300 도 설정
- 중간극성 Column (DB-1701, DB 624계열) : 230 – 250 도 설정
- 극성 Column (DB-Wax, FFAP 계열) : 230 도 설정

<!-- ===== PDF p.31 ===== -->

### 6. GC Calculators

GC Calculators 의 경우 분석에 직접적인 영향을 주는 사항이 아니라 분석 Method의 일부 항목을 확인, 계산 해보기 위한 메뉴 이다.

- Method Translator : 다른 기기 및 다른 구성 요소에서 분석했었던 사항을 본 기기로 분석시 Method를 어떻게 변화를 주어야 하는지 계산 해보는 곳이다.
- Pressure Flow Calculator : Carrier gas의 Flow 등을 계산하고 이론상의 최적 flow 등을 계산해 볼수 있는 곳이다.
- Solvent vent Calculator : MMI inlet 을 사용시 solvent 종류에 따라 Vent 시간등 최적의 inlet method를 계산하는 곳이다. 일반 S/SL inlet 사용시 고려할 필요 없음.
- Vapor Volume Calculator : 가장 유용한 툴이다. 실제로 분석시 시료량을 증가 시키면 보다 많은 시료가 주입되므로 감도가 증가 할 수 있다. 그러나 기기의 내부 면적등의 제약 요소가 있으므로 무한정 시료를 주입할 수는 없다. 따라서 이 도구를 사용하여 현 분석 method에서 사용할 수 있는 이론적인 최적, 최대의 시료 주입량을 계산 할수 있다.
- 기화된 시료 부피 : 90% 이하 부피에서 사용 권장

희석 용매

장착된 Liner

- Method setting 값 : 주입량, inlet 온도, inlet에 가해지는 압력

<!-- ===== PDF p.32 ===== -->

### 7. GC 관련 기타 설정

Mass 분석 이외에 기타 GC Detector를 사용시 위의 아이콘을 눌러 각 Detector에 맞는 설정 값을 입력하면 된다.

GC 관련 모든 parameter이 끝나면 아래와 같은 메세지가 나온다.

GC Detector를 이용한 분석이 아니라면 아래와 같이 모두 Check를 해제 하고 OK를 누른다.

<!-- ===== PDF p.33 ===== -->

### 8. MSD 관련 설정

#### SCAN

MSD를 이용한 Scan 분석은 측정하고자하는 질량 범위를 지정하고 그 범위에 대한 모든 질량 Spectrum을 얻는 방법이다 .

일반적으로 ppm level의 농도에서 측정가능하다.

주요 사용 용도는 분석 조건을 찾기위해 (RT check, spectrum library search) 사용하거나, Unknwon Analysis 분석에 사용된다.

- Tune file : 가장 최근에 autotune 하고 저장된 tune file을 불러온다.
- Solvent delay : matrix solvent가 나오는 동안 데이타 수집을 안하겠다는 뜻으로 대략 3 – 5min 지정
- Trace Ion Detection : LOD 수준의 낮은 농도의 물질을 분석시 데이타를 digital filtering에 의해 더욱 뚜렷하고 sharp한 피크가 형성되도록 하는 것이다. 낮은 농도 분석시 사용 권장
- Gain Factor : Autotune에 의해 설정된 EMV 값을 일정 배수만큼 증폭시켜주는 것. Scan 분석시 일반적으로 1-5 사이 값을 사용한다.
- Acquisition Type : SCAN 으로 지정 (scan 분석이므로)
- Scan Time Segments : Start Mass 와 End Mass에 측정할 질량 범위를 각각 입력한다.

Threshlod에는 기본값 150으로 고정하고 사용. Scan speed의 경우 일반적으로 1.562(N=2)등을 사용하며, 이보다 큰 숫자를 쓸경우 감도가 저하되고, 작은 숫자를 사용하면 데이타 포인트가 부족하여 peak 인식이 안될수 있으므로 기본 값(1562) 사용을 권장한다.

<!-- ===== PDF p.34 ===== -->

#### SIM(selected ion monitoring)

MSD를 이용한 SIM 분석은 측정하고자하는 질량만을 선정하여 지정된 질량만 측정하는 방법 이며, 일반적으로 scan 분석으로 분석 조건을 설정하고 더 낮은 농도의 정량 분석을 위해 사용 한다.

- Tune file : 가장 최근에 autotune 하고 저장된 tune file을 불러온다.
- Solvent delay : matrix solvent가 나오는 동안 데이타 수집을 안하겠다는 뜻으로 대략 3 – 5min 지정 첫번째 물질이 검출되기 최소 0.5분 이전 시간으로 설정하여야 한다.
- Trace Ion Detection : LOD 수준의 낮은 농도의 물질을 분석시 데이타를 digital filtering에 의해 더욱 뚜렷하고 sharp한 피크가 형성되도록 하는 것이다. 낮은 농도 분석시 사용 권장
- Gain Factor : Autotune에 의해 설정된 EMV 값을 일정 배수만큼 증폭시켜주는 것. SIM분석시 일반적으로 1-10 사이 값을 사용한다.
- Acquisition Type : SIM 으로 지정 (sim 분석이므로)
- SIM Time Segments : 이전 버전에서는 group이라는 표현을 사용하였다. 우측에는 측정할 질량과 dwell time을 입력하고 좌측하단에는 측정 시간 segment를 나눈다.

동시간대에 많은 질량을 측정하면 감도가 저하의 요인이 되므로 일반적으로 하나의 segment당 20-30개를 넘지 않도록 시간 분배를 하며, 각 이온의 측정시간인 dwell time은 10-50msec를 부여한다.

많은 물질(예, 40종이상)을 동시간에 분석한다면 Cycle time의 시간이 최소 1 이상의 값을 갖도록 dwell time 및 time segment를 조절한다.

<!-- ===== PDF p.35 ===== -->

#### SIM and Scan

MSD를 이용한 SIM and Scan분석은 앞서 설명한 Scan 분석과 SIM 분석을 동시에 측정하는 분석 방법이다. 사용 목적은 다음과 같다.

- 알고 있는 물질(SIM)과 unknow 물질(Scan)을 동시 분석하고 싶을 경우
- Scan 분석후에 SIM 분석을 만드는 것이 아니라 분석 조건을 사전에 알고 있을 경우 동시 분석으로 STD 테스트 할 경우
- 그외 필요시에 따라 사용 할 수 있으며, 일반적인 정량 분석에는 권장하지 않는다.

앞서 설명한 Scan 분석 설정법에 따라 한번 설정하고, 다시 SIM 분석 설정법에 따라 설정 하여 두번의 설정이 필요하다.

<!-- ===== PDF p.36 ===== -->

#### SIM and Scan

MassHunter 버젼에서의 SIM and Scan 동시분석 데이타는 아래와 같이 나타난다.

실제 데이타 분석시에는 Scan 데이타 또는 SIM 데이타를 따로 추출(Extrac Chromatogram)하여 처리하여야 한다.

**Scan data point**

**SIM data point**

Chemstation 버젼에서의 SIM and Scan 동시분석 데이타는 아래와 같이 나타난다. 실제 데이타 분석시에는 필요한 데이타 창을 선택하여 처리하여야 한다.

**Scan data**

**SIM data**

<!-- ===== PDF p.37 ===== -->

### 9. Display 설정

소프트웨어 제어화면(기본 화면)에서 보통 초록색으로 표시되어진 숫자(계기판)들이 있다. 이것은 기기의 각 부분의 실제 가동 수치를 표시한 것이다.

기기의 제어판을 확인하지 않아도 소프트웨어 화면에서 한눈에 볼수 있도록 필요 항목을 선택하여 (왼쪽 항목에서 오른쪽항목으로) 하단의 OK 버튼을 클릭한다.

마지막으로 하단의 창이 나타나면 지금까지 설정한 분석 Method를 특정이름을 주고 저장한다.

<!-- ===== PDF p.38 ===== -->

## 분석하기 (Single run, Sequence run)

시료 분석하기에 앞서 본 소프트웨어 구성은 다음과 같다.

- MassHunter Acquisition Software : 시료 분석하기 (분석Method, Sequence, Autotune등)
- MSD Chemstation : 데이타 처리하기 (검량선 작성, 정량/정성, 보고서 작성)

MassHunter Quantitative/Qualitative Analysis : 데이타 처리하기 (검량선 작성, 정량/정성, 보고서 작성)

두가지 데이타 처리 소프트웨어를 공급하여 둘 중에 사용하기 편한(또는 필요한) 소프트웨어를 선택하여 데이타 처리를 하면 된다.

기본적으로 MassHunter 방식으로 데이타가 저장되므로 MSD Chemstation으로 데이타를 처리하고자 하면 아래와 같이 Acquisition Software 상단의 Method에서 Use MSD Chemstation Data Analysis 클릭하고 분석을 하여야 한다. (두 소프트웨어의 데이타 저장 방식이 다르다)

<!-- ===== PDF p.39 ===== -->

### Single Run (하나의 시료만 분석하기)

분석 시료가 하나 인 경우 사용 하는 분석 방법으로 Method -> Run Method 을 실행하거나 Run Method 아이콘을 클릭한다

아래의 창이 나타나면 Data Path, Data File Name, Vial Number 등을 입력하고 OK and Run Method를 눌러 분석을 시작한다

<!-- ===== PDF p.40 ===== -->

### Sequence Run (여러개의 시료를 분석하기)

분석 시료가 여러 개인 경우 사용 하는 순차 분석 방법이며 Sequence -> Edit Sequence 또는 아이콘을 클릭한다.

아래와 같이 Sample Table이 나타나면 New Sample 버튼을 눌러 분석할 시료 수 만큼 입력 창을 늘린다.

기본적으로 나타나 있는 항목을 입력하면 된다. 필요에 따라 항목을 추가 하거나 없어진 항목을 나타나게 할 경우 Tools 메뉴에서 Add/Remove column 를 클릭하여 Sequence 입력할 항목을 설정한다.

주의 : 본 소프트웨어에서 저장되는 Data file 및 Method file의 경우 일반적으로 file 이라고 말은 하지만 실제 컴퓨터(내컴퓨터 항목)에서는 folder 형태로 존재한다. 따라서 저장 경로나 File을 불러올 경로 지정시 해당 Method나 data를 지정하여 불러올 file을 못찾는 경우가 있다.

컴퓨터상에서는 Folder로 인식, 소프트웨어에서는 Data file로 인식한다.

<!-- ===== PDF p.41 ===== -->

아래와 같이 화면이 나타나면 왼쪽의 항목 중 필요한 항목만을 오른쪽으로 옮겨 놓는다.

권장 항목(최소 필요 항목)

- Type : sample type, sample, Cal, Blank 등을 분석전 사전에 지정할 수 있음. 일반적으로 Sample사용
- Name : Sample name, sample 정보 문자열 제한 없음
- Method path : 분석할 Method가 저장되어 있는 폴더 지정(앞장의 주의사항 필독)

추가 수정이 없다면 기본 폴더를 지정한다. D:\MassHunter\GCMS\1\methods

- Method file : 해당 항목 칸의 우측의 버튼을 클릭하면 불러오기 창이 나타나서 지정한다.
- Data file : 컴퓨터에 실제로 저장되는 파일명 ‘_”를 제외한 특수키(예, +,-,*-)는 입력이 안된다. 입력이 된다하더라도 분석중 멈추거나 저장된 파일을 불러올수 없다.

따라서 ‘영문’, ‘숫자’, ‘_’ 등으로만 입력한다.

- Tray : 오토 샘플러 사용시 선택할 수 있다. 특히 CTC combiPAL 등을 사용시 Tray1, Tray2 등 지정
- Vial : 분석할 시료가 있는 번호를 입력한다.

-이전 버전에서는 Data file 저장 경로가 Sequence 화면에 있었으나 최신 버젼(Masshunter)에서는 분석 전에 설정하는 것으로 변경되었다.

(Sequence column에서 data path 항목을 이용 개별 지정도 가능하다.)

- 좌측 버튼 : Fill Down 아이콘
- 우측 버튼 : Fill Increment 아이콘

Sequence Table 블럭을 지정하여 복사(Ctrl + c) 및 붙여 넣기(Ctrl + v)가 가능하나 일부 버젼 (MassHunter acquisition B 0.7.X)에서는 지원을 안한다.

<!-- ===== PDF p.42 ===== -->

Sequence 작성이 다 끝났으면 Sequence 저장하기를 눌러 sequence 폴더에 이름을 지정하여 저장한다.

모든 과정이 끝났으면 Run Sequence를 눌러 중앙의 Data file 저장 위치를 지정하고 좌측 하단의 Run Sequence를 눌러 분석을 시작한다.

분석을 시작되면 소프트웨어 상단에 아래와 같은 노란색 줄이 생기며 분석 진행 사항을 표시한다.

분석 중 추가 할 시료가 생기면 Edit 항목을 눌러 sequence를 추가하고 OK를 눌러준다

주의 : edit 이후에 Sequence table이 떠있으면 다음 분석 진행이 안된다.

<!-- ===== PDF p.43 ===== -->

# MSD Chemstation Software

**목차**

- MSD Chemstation 분석 데이타 보기 (p.43)
  - 데이타 불러오기 (p.43)
  - Extract Ion Chromatograms(EIC), EASY EIC 설정 (p.44)
  - Library Search 설정 (p.46)
  - User Library Search 만들기 (p.47)
  - Signal-to-noise 확인하기 (p.48)
- MSD Chemstation 검량선 작성 및 출력하기 (p.50)
  - 검량선 작성하기 (p.50)
  - 검량선 살펴보기 (p.55)
  - 검량선의 재 작성하기 (p.56)
  - 데이타 계산 및 리포트 하기 (p.57)
  - Qedit 활용 하기 (p.58)
  - Custom Report 작성 하기 (p.59)

<!-- ===== PDF p.44 ===== -->

## MSD Chemstation 분석 데이타 보기

### 데이타 불러오기

바탕화면의

아이콘을 클릭하여 MSD Chemstation Data Analysis 창을 연다

**Menu icon**

**Chromatogram**

**Navigator**

**MS Spectrum**

Navigator(탐색창)에서 각 폴더를 열어 필요한 데이타 파일(폴더처럼 보임)을 불러오거나 File → Load Data File 을 선택하여 원하는 데이타 파일(파일목록으로 보임)을 불러온다.

<!-- ===== PDF p.45 ===== -->

### Extract Ion Chromatograms(EIC), EASY EIC 설정

처음 데이타를 불러 왔을 때 보여지는 데이타는 TIC(Total ion Chromatogram)이라고 한다. 이는 분석 중에 얻어진 모든 질량별 크로마토그램의 누적 크로마토그램으로 전체적인 데이타 형태를 보여주는 데이타이다. 이 크로마토그램도 데이타 표현 방법 중의 하나이지만 실제로 데이타 정량을 할때는 이 데이타를 가지고 하는 것이 아니라 이 크로마토그램에 포함된 일부 질량 데이타만을 따로 추출하여 계산을 한다.

TIC 상에 데이타가 잘 표현(보이지)되지 않았다고해서 피크(peak)가 존재 안하는 것이 아니며 TIC 상에서 가장 큰 피크라고해서 실제 데이타에서 가장 큰 피크가 아닐 수도 있다.

또한 피크 적분(integration)을 할때 TIC 데이타에서 적분이 되었으나 실제 데이타 정량시 피크가 적분되지 않을 수도 있다.

실제 처리되는 질량 크로마토램을 따로 추출하여 확인하여야 한다.

분석한 데이터 중에서 특정 질량의 크로마토그램을 따로 추출 하여 보는 기능은 다음과 같다.

#### 1. Extract Ion Chromatograms

Chromatogram -> Extract Ion Chromatograms 을 선택한다

새로운 창이 나타나면 원하는 질량(m/z) 값을 쓰고 OK를 눌러준다 최대 6개의 질량과 상단의 시간 설정을 할 수 있다.

<!-- ===== PDF p.46 ===== -->

#### 2. EASY EICS

Easy EICs 기능을 기존의 EIC 기능을 마우스 클릭으로 좀더 편리하게 만든 기능이다.

Chromatogram -> EASY EICS를 선택한다.

크로마토그램 상에서 특정 피크를 더블 클릭하고 밑에 나타난 Mass spectrum 창에서 원하는 질량 spectrum에서 키보드 SHIFT 키와 마우스 왼쪽 버튼을 더블 클릭한다.

SHIFT + 마우스 좌 더블클릭 EIC 표시되면서 중간에 조그만 ‘+’ 가 생긴다.

<!-- ===== PDF p.47 ===== -->

### Library Search 설정

데이터를 SCAN Mode로 분석을 하였을 경우 상용(NIST, Willy 등) 또는 User Library를 이용하여 확률적으로 미지 시료에 대한 정보를 얻을 수 있다.

Spectrum -> Select Library 를 선택하고 새로 나타난 창(우측 하단)에서 검색할 Library Database를 우선 순의 별로 선택한다.

Chromatogram 에서 Peak의 정점을 더블 클릭하여 Mass spectrum을 나타나게 한다. (또는 마우스 우 클릭 후 Select 선택. 설정에 따라 다름)

Mass Spectrum 화면에서 더블 클릭을 하면 자동적으로 Library Search 가 이루어 진다 (또는 마우스 우 클릭 후 Search 선택. 설정에 따라 다름)

아래의 그림과 같이 검색된다.

<!-- ===== PDF p.48 ===== -->

### User Library Search 만들기

기존 상용화된 library이외에 실제 STD를 가지고 user library(사용자 라이브러리)를 작성 할 수도 있다.

Spectrum -> Edit Library 를 선택하고 User Library 목록을 우선 만들기 위해 Create Library를 선택하고, ***.L 이라는 원하는 Library 목록을 저장한다.

Spectrum -> Edit Library 를 선택하고 해당 스펙트럼을 등록하기 위하여 Add New Entry를 선택하고, 나타난 화면에 Spectrum이 가지고 있는 정보를 입력한다.

Molecular formula, Weight, Molecular weigh를 모를 경우 9999 라고 입력한다.

주의 : 한번입력된 molecular weight, Formula는 수정할 수 없다.

<!-- ===== PDF p.49 ===== -->

### Signal-to-noise 확인하기

#### 1.Performance report 이용하기

Chromatogram → Performance Report 를 클릭하면 아래와 같은 노이즈 영역을 입력하는 창이 나타난다.

크로마토그램상의 깨끗한 노이즈 영역의 시작 시간 과 끝나는 시간은 적어 주면 자동으로 프린트 설정에 따라 Report가 출력된다.

<!-- ===== PDF p.50 ===== -->

#### 2.Signal to noise Check 를 이용하여 간단히 확인하기

Tools → Signal to Noise Check를 클릭하고 아래와 같은 입력 창이 나타나면 S/N를 확인할 질량 Ion 값을 입력한다.

새로 나타난 크로마토그램에서 signal 영역(peak가 있는 부분)을 마우스 우 클릭하고 Drag 한다.

다음에 noise 영역(깨끗한 크로마토그램 부분 또는 피크가 없는 부분)을 마우스 우 클릭하고 Drag 한다.

<!-- ===== PDF p.51 ===== -->

## MSD Chemstation 검량선 작성 및 출력하기

### 검량선 작성하기

분석 Method를 작성 Standard(표준품) 분석을 완료 하였으면 정량분석을 위한 검량선을 작성할 수 있다.

MSD Chemstation Data Analysis 창을 실행 시키고, File -> Load Data File을 눌러 STD를 분석한 데이타 file 중 하나를 불러온다.

Method -> Load Method 를 클릭하여 분석 Method를 불러온다. (일반적으로 자동으로 Method가 불러오지만, 다시 한번 확인한다.)

아래의 그림처럼 윈도우 상단에 Load 된 Method와 Data File이 나타난다.

(정량 Method를 따로 관리할 경우 해당 Method를 따로 불러오거나 검량선 작성이 완료된 다음 다른 이름으로 저장하면 된다.)

Peak를 적분(Integration) 하기 위한 조건을 설정 한다. Chromatogram -> MS Signal Integration Parameters을 선택

Peak 적분을 위한 최소 조건을 입력한다.

GCMSD 데이타에서는 peak Width 의 경우 보통 0.02 ~ 0.06, Threshold 3 ~ 10 정도 사이 값을 가지며 실제 데이타의 peak에 맞추어 알맞는 값을 설정한다.

입력을 원할 경우 키보드의 ENTER 키를 누르는 것이 아니고 위 메뉴중 ‘Enter’라는 버튼을 클릭한다.

적분할 peak의 형태에 따라 Possible Events 밑의 integration events를 추가 할 수 있다.

<!-- ===== PDF p.52 ===== -->

앞서 설명 드린 것과 다른 화면이 나온다면, RTE integrator 옵션을 사용한 것이다.

Chromatogram → Select Integrator 를 클릭하여 Chemstation Integrator 를 선택하여 events를 설정한다. (Chemstation Integrator가 GC Chemstation integration 와 유사하여 기존 유저를 위하여 본 메뉴얼 에서는 Chemstation Integrator 만 설명하였다.)

Integration events parameter 값의 설정이 어렵다면, Chromatogram → Autointegrate 를 눌러 자동 적분을 이용 할 수 있다.

Integration events를 모두 설정하였으면, Save 를 눌러 저장한다.

(peak의 events 값이 상이 할 경우 여러 parameter를 저장한 후에 개별로 사용가능하다.)

Calibrate -> Set up Quantitation을 선택

아래의 예시와 같이 적절한 값을 입력하고 OK를 클릭한다.

제목

Chemstation integrator 사용시 체크해제

앞서 저장한 integration events file

STD 의 농도 단위. 예)ppb, ppm, ug/L ISTD 사용시 ISTD의 농도 기입

<!-- ===== PDF p.53 ===== -->

검량선 작성에 관한 기본적인 사항을 체크하고(앞장) OK를 체크하면 아래와 같은 화면이 나타난다. 이는 검량선을 그릴 STD 물질에 대한 정보를 입력하고 확인하는 화면이다. Insert Above를 눌러 STD 물질을 추가 한다.

Insert above를 눌러 아래와 같은 화면이 나타나면, 크로마토그램에서의(또는 EIC로 추출해서) Peak의 꼭지점 부분을 더블 클릭한다. 이때 화면 우측하단에 나온 조그만 창의 Ret Time. 에 클릭한 부분의 시간(RT)가 자동으로 입력된다. 밑에 스펙트럼이 나타나면 정량과 확인(정성) 이온을 마우스 좌우 버튼을 동시에 클릭하여 입력한다.

STD 물질을 하나 이상일 경우 추가 해야 하는데 이떄는 Save 버튼을 눌러 위와 같은 방법으로 추가를 하고 모든 STD 입력이 끝났으면, Exit를 눌러준다.

<!-- ===== PDF p.54 ===== -->

ISTD를 사용하는 검량선을 그릴떄는 주의할 점이 있다.

일반적으로 RT 순서에 의해 STD를 입력하지만 ISTD를 사용시에는 ISTD가 제일 먼저 나오고 그다음에 ISTD로 보정할 STD가 나열되어야 한다

검량선 작성에 관한 기본적인 사항을 체크하고(앞장) OK를 체크하면 아래와 같은 화면이 나타난다. 이는 검량선을 그릴 STD 물질에 대한 정보를 입력하고 확인하는 화면이다. Insert Above를 눌러 STD 물질을 추가 한다.

Bromochloromethane 을 ISTD로 사용하여 Vinyl Chloride 와 Chloroform을 보정하고, 1,4-Difluorobenzene ISTD를 사용하여 Bromodichloromethane과 1,1,2-Trichloroethane를 보정한다는 뜻이다.

추후에 정량 분석하는 STD의 추가를 원할 경우, STD 추가를 원하는 위치 다음 STD 를 클릭하고 Insert Above를 눌러 앞장에서 설명한 것과 같이 추가를 하면 List 중간에 STD를 추가할 수 있다.

Exit를 눌러 다음 단계로 넘어간다.

<!-- ===== PDF p.55 ===== -->

우측의 Level IDs 밑에 STD 농도 번호를 입력하고, Add Level(supply new Calibration Level ID) 밑의 Compound Concentration에 농도를 입력한다. ISTD 사용시 ISTD Concentration 에 농도 입력한다.

하단의 Do Update를 눌러 계산한다.

다음 농도의 STD data를 데이타 불러오기를 통해 불러오고, Calibrate → Update 를 누르고, Update One Level을 선택하고 위와 같은 화면이 나오면 Level ID와 Compound Concentration 을 입력하고 Do Update를 누른다.

검량선을 위한 데이타 수 만큼 위 작업을 반복한다.

검량선이 다 작성(계산)하였으면, 검량선을 저장하기 위하여 Method → Save Method를 눌러 저장할 파일 이름을 확인(또는 변경)하고 저장한다.

<!-- ===== PDF p.56 ===== -->

### 검량선 살펴보기

검량선에 관한 자세한 정보나 검량선을 출력하고 싶은 경우에는 Calibrate -> Edit Compound 를 클릭한다.

아래의 예시와 같이 검량선에 관한 자세한 정보가 나오는 창이 나타난다. 또한 Compound 별로 일부 항목 수정도 가능하나 신중한 선택을 요한다.

기본 첫 화면에서 RT 정보 및 peak를 찾는 범위, 정성 이온의 오차 범위, 각 STD별 농도 단위가 다를 경우 수정 할 수 있으며, 검량선의 원점 포함여부 및 일차 또는 이차 함수 (기타 로그함수) 등을 수정할 수 있다. (물질별 필요시 수정)

붉은색 박스로 표시된 부분의 Calibration Tab을 누르면 검량선의 수식 및 R2 값을 확인 할 수 있으며, Advanced Tab에서 피크별로 Integration parameter 값을 다른 저장값으로 변경 가능하다.

하단의 Print Calibration curve를 통해 검량선 출력이 가능하다. (단, 한장에 하나의 검량선이 출력된다.)

<!-- ===== PDF p.57 ===== -->

### 검량선의 재 작성하기

기존 작성된 검량선의 데이타가 오래 되었거나 수정이 필요 할 경우 다음과 같이 재작성이 가능하다.

새로 분석한 STD 데이타를 불러오고 메뉴에서 Calibrate → Clear 를 클릭한다.

같은 농도로 재 분석하였다면 Clear Compound Responses 를 선택하고, 다른 농도로 재 분석 하였다면 Clear Calibration Levels을 선택한다. (기존 검량선 지우기)

Clear Calibration Levels을 선택하였다면 앞선 설명 처럼 Calibrate → Update를 이용하여 검량선 작성을 다시 수행 한다.

Clear Compound Responses를 선택하였다면, Calibrate → Update 이후 Update One Level를 선택하고 아래와 같이 창이 나타나면, 중간의 Update Level(select existing Calibration Level ID)를 선택한다. 우측의 STD 농도 번호를 지정하고, 중간의 Responses 와 Replace를 선택한다. 하단의 Do Update를 눌러 계산하고 다른 농도도 반복 계산하여 검량선을 작성한다.

<!-- ===== PDF p.58 ===== -->

### 데이타 계산 및 리포트 하기

앞서 자료에서 STD Data를 이용하여 검량선 작성 하는 방법에 대해 알아봤다 분석 한 시료는 다음과 같이 농도 계산 및 출력이 가능하다.

분석한 시료 데이터를 불러오고, Quantitate -> Calculate를 선택하면 데이터 계산을 해준다.

화면이 순간적으로 몇차례 바뀌고 나서 화면의 하단에 Text 문서 형태로 결과 값이 나타난다. 이는 출력에 대한 기본 설정이 Screen 으로 화면 출력으로 선택되어 있어서이다.

이를 Printer를 이용한 종이 출력을 원할 경우 Quantitate → Generate Report 를선택하여 Printer로 선택 출력이 가능하다.

또한 Chemstation에서 제공하는 몇가지 형태의 Report(Summary, Detailed 등)로도 출력 선택을 할 수 있다.

일부 Report Option을 수정 후 출력 할 수도 있다. Quantitate -> Report Options

<!-- ===== PDF p.59 ===== -->

### Qedit 활용 하기

출력한 데이타 중 일부 항목에 대해서 Manual Re-integration이 필요하다고 생각하면, Qeidt를 활용하여 수정할 수 있다.

View → Qedit Quant Result 를 눌러 준다.

위와 같이 화면이 나타나면 마우스 Drag를 통해 피크를 Manual 적분을 할 수 있다.

피크별 수정이 끝나면 Exit를 눌러 기본 Data Analysis 화면으로 나간 후에 Generate Report를 통해 수정된 결과를 출력할 수 있으며 Report 상에 ‘m’ 이라는 표시로 물질명에 수정되었다는 표시가 남는다

Qedit를 통해 수정이후에 다시 Quantitate → Calculate를 누른다면 기존에 설정된 integration parameter에 의해 다시 재 계산되므로 데이타 결과 값이 복구 된다.

주의 : Qedit 이후에는 바로 출력해야 한다.

<!-- ===== PDF p.60 ===== -->

### Custom Report 작성 하기

Chemstation은 기본 출력 양식 외에 Excel base의 편집할 수 있는 custom Report도 만들 수 있다. (Excel 이 아니므로 제한된 기능만을 활용하여 한다.)

Quantitate -> Custom Reports를 선택한다.

Create New Report Template 을 선택한다.

<!-- ===== PDF p.61 ===== -->

왼쪽은 Report에 표시 할 수 있는 항목이고, 오른쪽은 실제 Report에 출력되는 내용으로 원하는 항목을 오른쪽에 Add 시킨다.

아래와 같이 Report 가 형성 된다.

추가할 항목이 있다면 View -> Edit Box를 눌러 Drag and Drop형식으로 추가 할 수 있다. (Graphics 항목에서 Chromatogram도 추가 가능)

항목 추가 이외에 상단의 메뉴를 통하여 Text 추가 및 글자 크기 조절, 합계, Image 등을 추가 할 수 있다.

File → Print Preview 및 File → Set Print Area를 통하여 출력 예시 및 출력 범위를 지정해야 실제 Report 출력 양식을 확인해야 한다.

File -> Save 를 통해 Report 양식을 저장 할 수 있다.

<!-- ===== PDF p.62 ===== -->

여러 Data File을 출력 할 때는 다음의 기능을 사용할 수 있다.

Custom Reports 창에서 File -> Multiple File Select를 선택

아래의 창이 나타나면 왼쪽의 Data file 중에 출력이 필요한 Data File을 오른쪽 창으로 옮기고 OK를 누른다.

이외에도 Method 기본 Report 방식을 Custom Report로 지정해 놓으면 매 분석이 끝나고 나서 Custom Report로 자동 출력이 가능하다.

<!-- ===== PDF p.63 ===== -->

# MassHunter Qualitative Analysis

**목차**

- Qualitative Analysis Layout (p.63)
- 데이터 불러오기 (p.65)
- Chromatogram/Spectrum Window Icon 설명 (p.66)
- Overlay mode 와 List mode Chromatograms (p.67)
- Annotation Mouse Tool (p.68)
- Chromatogram 추출 (EIC, BPC) (p.69)
- Integrate Chromatogram (p.70)
- Background Subtract (p.72)
- Signal to Noise 계산하기 (p.74)
- Library search (p.76)
- User Library 만들기 (p.78)

<!-- ===== PDF p.64 ===== -->

## MassHunter Qualitative Analysis

Qualitative Analysis는 분석된 데이터를 기반으로 Chromatogram Peak 확인, Mass spectrum 확인, Library search등의 정성 분석을 위한 소프트웨어이며, 검량선 등의 정량 분석은 할 수 없다.

## Qualitative Analysis Layout

상단의 메뉴에서 Configuration → Window Layout → Restore Default Layout 을 클릭하여 배열을 재정렬할 수 있다 (사용중에 창이 이동되어 있는 경우가 있다. 원래대로 되돌릴 경우 실행)

바탕화면에서 아이콘을 실행 하면 아래와 같은 창이 실행 되고 각 창에 대한 설명은 다음과 같다.

**Compound List**

**Data Navigator**

**Method Explorer**

**Chromatogram / Spectrum ID / Compound ID Results**

**Method Editor**

**Spectrum Results**

다음은 자주 나타나는 기호들로 각 의미는 다음과 같다.

수정된 사항이 있음

추가 정보 입력 요함

잘못된 값을 입력함

수정된 값으로 재적용, 재계산 실행

<!-- ===== PDF p.65 ===== -->

다른 배열을 원할 경우 각 창의 테두리 부분을 마우스로 클릭하고 좌우로 흔들면 아래와 같이 고정된 창 배열에서 이동 시킬 수 있도록 바뀐다 .

또한 이때 화면 중앙에 나타나는 화살표 등의 위치에 마우스를 포인트를 가져가면 다른 위치에 해당 창을 고정 시킬 수도 있다.

이를 이용하여 사용하기 편한 화면 배치를 만들고 Qualitative Analysis 소프트웨어를 사용한다.

Configuration → Window Layouts → Save Layout 등을 이용하여 나만의 화면 배열을 저장 시킬 수 도 있다.

<!-- ===== PDF p.66 ===== -->

## 데이터 불러오기

상단의 메뉴에서 File -> Open Data File을 클릭 또는 Icon을 클릭한다.

분석 데이터 파일의 확장자는 XXXX.D 의 폴더 형태로 되어 있다.

필요한 파일을 클릭 또는 Drag 하여 Open을 눌러 불러온다.

<!-- ===== PDF p.67 ===== -->

## Chromatogram/Spectrum Window Icon 설명

- Autoscale Icon : Full scale / X축 Autoscale / Y축 Autoscale

Unzoom / 선택된 peak의 Y축 자동맞춤 / 다수의 데이타 Y축을 Link

- Anchor : 데이터를 선택하고 Anchor를 지정하면 해당 데이터가 창 상단에 고정되며, 다른 데이터와 비교할 수 있다

다수의 데이터의 List mode / Overlaid mode

다수의 데이터의 List mode 에서 한 화면에 표시 수 (최대 10개)

- 커서 모드 : 범위선택 / 피크선택/ 매뉴얼 적분 / walk chromatogram (방향키로 이동하면서 spectrum을 볼수 있음) / Annotation 표시

크로마토그램의 X축의 표시 방법

현재 화면에서 Scale 맞춤 (Autoscale 이 아님)

- 커서 모드 : 범위 선택 / Annotation 표시 / spectrum 상 질량 차이 자동계산

현재 화면 출력

화면 표시 옵션(데이터 선 색, RT 표시, 데이터 창 크기 등의 추가 설정 변경)

Chromatogram display option

Spectrum display option

<!-- ===== PDF p.68 ===== -->

## Overlay mode 와 List mode Chromatograms

여러개의 데이타를 불러온 다음에 다음의 두가지 모드로 데이타를 비교 할 수 있다

**List Mode**

**Overlay Mode**

**Anchoring (앵커 모드)**

STD를 기준으로 여러 샘플을 비교할 경우 상단에 STD 데이타를 고정 시켜놓고 다른 데이타를 바꾸어 가면서 비교 할 수 있다.

이때 사용하는 것이 Anchor 기능이다. 데이타 옆에 Anchor(닻) 표시가 되어 있는 것이 고정된 데이타 이다. 해제 시에는 해당 데이타의 마우스 우측 클릭하여 Clear Anchor를 선택하여 해제한다.

**Anchored**

**Scroll through other chromatograms**

<!-- ===== PDF p.69 ===== -->

## Annotation Mouse Tool

크로마토그램의 피크나 스펙트럼 상에서 글씨나 그림을 추가하여 데이타를 표시를 원할 경우 사용하는 기능이다.

아이콘을 누르고 크로마토그램 또는 스펙트럼의 글씨를 추가 할 위치에서 마우스 우 클릭을 한다.

Add Image Annotation(그림 추가) 또는 Add Text Annotation(글씨 추가)를 필요에 따라 선택한다.

Image의 경우 상단의 Data Path를 선택하여 그림 화일을 불러 오고 밑에 크기나 테두리 등을 수정 한다.

Text의 경우 상단의 Text에 원하는 문구를 입력하고 밑에 글자 크기나 색깔, 테두리 및 화살표등을 수정 한다.

<!-- ===== PDF p.70 ===== -->

## Chromatogram 추출 (EIC, BPC)

분석한 데이터(TIC, Total Ion Chromatogram)로부터 목적한 성분의 질량값에 대한 크로마토그램을 추출하여 표시할 수 있다.

- EIC (Extract Ion Chromatogram) : 선택된 질량에 대한 크로마토그램.
- BPC (Base Peak Chromatogram) : 각각의 스캔 포인트의 Base peak(가장 큰 감도를 가지는 질량 피크)에 대한 크로마토그램

아래와 같이 3가지 방법으로 추출 할 수 있다.

- 상단 메뉴에서 Chromatogram -> Extract Chromatogram 클릭, 또는 크로마토그램 에서 마우스 우 클릭하여 Extract Chromatogram 클릭한다.

-Type에서 EIC 또는 BPC를 선택하고 EIC를 선택한 경우, m/z value에서 추출을 원하는 질량을 입력하고 OK를 눌러주면 크로마토그램이 추출된다.

Method Explore에서 추출을 할 경우 Chromatogram tap -> Define Chromatogram을 클릭하고 Method Edit에서 위와 같이 원하는 내용을 수정하고 상단의 아이콘을 눌러 추출한다.

<!-- ===== PDF p.71 ===== -->

## Integrate Chromatogram

분석한 데이터로부터 나온 피크들이 적분이 되는지 판단하고 적분 변수를 바꾸어 볼 수 있다. 여기서의 적분은 TIC, BPC, EIC등 다양한 크로마토그램에서 할 수 있지만 Quantitation 에서 계산된 면적은 Quant Ion으로 지정된 chromatogram (EIC 상태)의 적분값이므로 결과값은 다를 수 있다.

적분을 원하는 크로마토그램(TIC, EIC, BPC) 데이터를 불러온다.

상단의 메뉴에서 Chromatogram -> Integrate Chromatogram을 클릭 또는 크로마토그램 에서 마우스 우 클릭 하여 나타내는 메뉴에서 Integrate Chromatogram을 선택하면 자동 계산되어 각 피크의 정점에 면적이 표시 된다.

Chromatogram Display option에서 Peak label을 Area로 선택하면 위의 예시 처럼 적분된 면적값을 볼 수 있으며, 마우스 우클릭을 통해 Integration Peak List 를 선택하면 화면 우측 또는 상단에 Peak list를 통하여 적분된 peak의 자세한 사항을 확인 할 수 있다.

<!-- ===== PDF p.72 ===== -->

Method Explore를 통해 Integration을 하며 세부 설정등을 변경하면서 할 수 있다.

Chromatogram tap -> Integrate(MS) (MRM Data는 Integrate(MS/MS))을 클릭하고 Method Edit에서 변수를 변경하면서 적분 할 수 있다.

Integrator selection 을 통해 다양한 적분방법을 설정 할 수 있다.

- Chemstation : UV 데이타를 적분 시 유용하다.
- General : MSD Chemstation 에서 RTE Integrator 와 동일한 적분 방법
- Universal : MSD Chemstation 에서 Chemstation Integrator와 동일한 적분 방법 (Chemstation 데이타 처리하기 참고)
- MS/MS, MS/MS(GC) : 1세대 MS/MS 용 자동 적분 방법. 피크를 넓게 잡아서 권장 하지 않는다.
- Agile : GC/MS 용으로 만든 2세대 자동 적분 방법. 사용 권장
- Agile 2 : GC/MS 용으로 만든 3세대 자동 적분 방법. 사용 권장(B.07버젼 이후 버젼 지원)

다양한 적분 방법이 존재하여 사용이 편리한 방법을 선택하여 사용할 수 있으며, Universal, Agile, Agile 2 등을 권장 한다. Chemstation과 비교하여 MassHunter에서 처리되는 면적값이 약 10배 정도 작다.(소프트웨어가 다르기 때문에 단위 계산법이 조금 다르다)

기본적인 적분방법 설정하는 것 이외에서 peak filters를 통해 적분되는 peak 를 제한 할 수 있다. Default 설정으로 가장 큰 피크를 기준으로 면적이 1% 이하이면 적분이 되지 않는다.

따라서 peak의 면적 차이가 많이 나는 물질을 동시 분석시에는 이 filter의 기본 설정값에 의해 적분이 안될 수도 있으므로, 일정 수치의 절대 면적으로 바꾸어 설정하는 것이 좋다.

Qualitative Analysis 소프트웨어에서는 단순히 적분의 여부를 확인하기 위하여 하는 적분이기는 하지만 추후 데이타 처리를 위해 Quantitative Analysis에서도 동일한 parameter를 적용하게 되므로 미리 설정값을 아는 것이 좋다.

<!-- ===== PDF p.73 ===== -->

## Background Subtract

Background Subtract의 의미는 베이스라인으로 항상 나오는 일정 질량을 제외하고 순수하게peak로 형성되는 질량 스펙트럼만을 보기위한 방법이다.

위의 예시 크로마토그램처럼 피크는 적분이 된다 하더라도 이 피크의 스펙트럼은 ‘1’ 이라고 표시한 높이의 질량 스펙트럼을 보여주는 것이다. 그러나 ‘3’ 이라고 표시한 높이 만큼 일정 한 높이의 질량들이 꾸준히 나와서 베이스 라인을 형성하고 있다. 따라서 이 피크를 이루고 있는 물질만의 질량 스펙트럼은 ‘1’ 번 스펙트럼에서 ‘3’번 스펙트럼은 빼주어야 한다. 그러면 이 피크를 이루고 있는 물질만의 질량 스펙트럼인 ‘2’번 스펙트럼을 얻을 수 있다. 이를 통해 베이스라인으로 부터의 간섭을 최소화하고 또한 Library Search를 좀 더 정확히 확인 할 수 있다.

1 번 스펙트럼

2 번 스펙트럼

3번 스펙트럼

<!-- ===== PDF p.74 ===== -->

Background Subtract을 하기 위해서는 먼저 Background 스펙트럼을 지정해야 한다.

어느 한 지점의 스펙트럼을 가지고 전체에 적용을 하지 않고 해당 피크의 앞, 뒤, 또는 앞 뒤의 평균 스펙트럼을 지정한다. (한 포인트의 스펙트럼 또는 범위 스펙트럼 둘다 가능)

해당 영역이 지정되었으면 마우스 좌 더블 클릭으로 스펙트럼을 추출 한다.

**Background 영역**

추출된 스펙트럼에서 마우스 우클릭은 하여 메뉴를 생성 시키고 난 후, Move to Background Spectrum을 선택한다.

해당 피크의 스펙트럼을 추출 하고 난 후, 스펙트럼에서 마우스 우클릭하여 Subtract Background Spectrum을 선택하여 주면, Subtract라고 명시된 스펙트럼을 확인 할 수 있다.

<!-- ===== PDF p.75 ===== -->

## Signal to Noise 계산하기

Signal to Noise의 계산도 Integration 값을 설정 하는 것과 마찬가지고 TIC, EIC 등 모든 크로마토그램에서 수행 할 수 있다. 하지만 실질적인 데이타는 측정된 모든 질량의 누적 크로마토그램인 TIC를 기준으로 하는 것이 아니라 피크를 구성하고 있는 질량 중에 그 물질을 대표하는 하나의 질량 크로마토그램(Targeted EIC)에서 수행하는 것이 정확한 데이타이다.

따라서 Signal to Noise를 계산하기 위해서는 EIC를 우선 수행하고, Peak를 Integration을 하여야 한다.

아래의 그림 처럼 Method Explore → calculate Signal to Noise 에서 Calculate를 하거나 마우스 우클릭하여 Calculate Signal to Noise를 하여도 자동으로 Integration이 되기는 하지만 기본 설정값으로 되기 때문에 사전에 정확한 integration parameter를 설정하고 하는 것이 정확하다.

Signal 은 Height와 Area 둘중에 하나를 선택할 수 있으나 일반적으로 Height를 많이 사용한다.

Noise는 Peak to Peak(실제 peak를 기준으로) 를 권장하나, ASTM 시험법에 의한 실험은 ASTM을 반드시 사용하여야 한다. RMS(Root Mean Square)방법도 많이 사용한다.

Noise 영역또한 자동으로 설정 또는 Specific noise regions 을 선택하여 시간 영역을 설정하여 지정할 수도 있다.

<!-- ===== PDF p.76 ===== -->

앞장에서 설명드린 것 처럼 마우스 우 클릭하여 calculate signal to noise 를 선택하여 계산하였더니 아래와 같은 결과를 얻었다.

크로마토그램상에서 다른 곳보다 조금 굵은 선으로 표시 되어 있는 부분이 Noise 영역이다.

Chromatogram display option에서 peak Label을 Signal to Noise 로 바꾸어 크로마토그램상에서도 표시 가능하다.

Integration Peak List 창을 통해서 Signal to Noise를 확인 할 수 있으며 List 상의 column에서 SNR 이라고 표시 된다.

<!-- ===== PDF p.77 ===== -->

## Library search

데이터를 SCAN Mode로 분석을 하였을 경우 상용(NIST, Willy 등) 또는 User Library를 이용하여 확률적으로 미지 시료에 대한 정보를 얻을 수 있다.

Method explorer의 Identify Compound에서 Search Unit Mass Library를 선택한다.

Method Editor 창에서 Spectral library path에 상용(NIST, Willy 등) 또는 User library List 중 하나의 Library를 선택한다. ( .L 또는 .XML 등의 확장자를 지원한다.)

MassHunter B 0.6 이후 버젼 부터는 Search Library로 제목이 바뀌었으며, 여러개의 Library를 동시에 불러와서 Multi Library search를 할 수 있다.

**B 05. 버젼**

**B 06. 버젼**

크로마토그램 상의 Peak에서 더블 클릭하여 스펙트럼을 불러온다.

MS Spectrum Results 창(스펙트럼 창)위에서 마우스 포인트를 놓고 우클릭하여 Search Library for Spectra를 선택하거나,Search Using NIST MS Program를 선택한다

<!-- ===== PDF p.78 ===== -->

Search Library for Spectra를 선택하였다면 아래와 같이 검색창이 나타나며 검색 결과를 확인 할 수 있다.

검색 결과 표시 창에서 마우스 우 클릭하여 결과 항목들을 추가 할 수 있다.

Search Library for Spectra를 선택하였다면 MassHunter 소프트웨어 자체적으로 검색을 하여 표시 한 것으로 한 소프트웨어만을 사용한다는 장점이 있으며, Search Using NIST MS Program을 선택하였다면, NIST에서 공급되는 MS Search 2.0 이라는 소프트웨어세 검색하는 것이다. Library 데이타베이스는 같은 것을 사용하지만 검색(매치)시키는 방법이 달라 결과 및 매치율이 상이 할 수 있다.

<!-- ===== PDF p.79 ===== -->

## User Library 만들기

크로마토그램에서 Background Subtract 등을 이용하여 깨끗한 질량 스펙트럼을 추출한다.

추출된 스펙트럼 창에서 마우스 우클릭을 하여 Copy to Clipboard 또는 Ctrl + C 를 눌러 스펙트럼을 복사한다.

바탕화면의

(Library Editor) 아이콘을 클릭한다.

메뉴에서 New 클릭하여 새로운 Library 이름을 만든다

Edit → New Compound 눌러 Compound Table에 새로운 칸이 형성이 되면 새로운 물질의 대한 정보를 입력한다.

화면의 좌측 하단의 Spectrum View 에서 마우스 우측 버튼을 눌러 Paste를 선택하거나, Ctrl + V 를 눌러주어 Clipboard에 복사되어 있는 스펙트럼을 붙여 넣기 한다.

<!-- ===== PDF p.80 ===== -->

여러개의 스펙트럼을 등록하여 user 고유의 Library를 쉽게 생성할 수 있으며, 기존 (상용) Library를 불러와서 편집할 수 도 있다.

등록된 Compound 목록 및 정보 확인창

**Library Spectrum**

**Spectrum 정보**

<!-- ===== PDF p.81 ===== -->

# MassHunter Quantitative Analysis

**목차**

- Batch File 만들기 (p.83)
- Quantitation Method 만들기 (p.84)
- Compound Setup 및 Qualifier Setup (p.86)
- Retention Time Setup (p.87)
- ISTD Setup (p.87)
- Concentration Setup (p.88)
- Calibration Curve Setup (p.89)
- Globals Setup (p.89)
- Integration Parameters Setup (p.90)
- Smoothing Setup (p.91)
- 추가 수정 사항 (p.92)
- Validate (p.92)
- Quant Method Save (as) (p.93)
- Exit (p.93)
- Analyze Batch (p.84)
- 검량선 재 작성하기 (p.95)
- 리포트 만들기 (p.96)

<!-- ===== PDF p.82 ===== -->

## MassHunter Quantitative Analysis

Quantitative Analysis 는 아이콘은 똑같지만 다음과 같이 4개의 아이콘으로 나누어 진다.

- (아이콘) : Quadrupole Single MS 분석데이타 정량 (SIM, Scan)
- (아이콘) : Quadrupole MS/MS (Tandom MS) 분석 데이타 정량 (MRM)
- (아이콘) : Q-TOF MS/MS 분석 데이타 정량 (MRM)
- (아이콘) : TOF single MS 분석 데이타 정량 (Accurate mass Scan)

분석하여 얻어진 데이타의 형태의 따라 아이콘을 선택/실행 하여 검량선 작성 및 정량 데이타를 계산한다.

원하는 아이콘은 찾을 수 없을 경우 Window 의 버튼을 클릭 하고 다음의 경로로 찾을 수 있다.

Window (Start) → All Program → Agilent → MassHunter Workstation → Quant Tool → Setup Desktop Icons 을 찾아서 클릭한다.

아래와 같은 창이 나타나면 필요한 항목을 체크하고 OK를 눌러 주며 아이콘이 새로 나타난다.

<!-- ===== PDF p.83 ===== -->

프로그램을 실행하면 아래와 같이 나타나며, 화면 구성은 3개의 창으로 구별되며, 아이콘 모음 중앙에 있는 단축아이콘으로 창 구성을 다르게(회전) 시킬 수 있다.

원래대로 복구를 원할 경우 Restore Default Layout를 선택하여준다.

- Batch Table : 계산할 데이터 파일 리스트가 표시되는 장소이다.

Sample type(Cal, Sample, Blank)등을 수정 할 수 있으며, 계산 후에는 Compounds-at-a-Glance 기능으로 결과값을 간략히 표시 한다.

- Compound Information : 계산된 각 Compound의 Peak, Mass spectrum등을 확인
- Calibration Curve : 검량선을 작성되면 각 Compound 별로 표시 되는 창

**Batch Table**

**Compound Information**

**Calibration Curve**

<!-- ===== PDF p.84 ===== -->

## Batch File 만들기(정량 계산할 데이터 파일 리스트 만들기)

상단의 메뉴에서 File -> New Batch 누르고 아래와 같은 창이 나타나면, 저장할 이름을 적고 Open 한다

Batch file은 정량 계산할 데이터가 저장되어 있는 폴더에 만들어야 한다. 기본적으로 Batch file 있는 저장된 곳과 같은 폴더의 데이타를 불러 올 수 있다.

File -> Add Samples 를 선택하고 정량 계산한 데이터 파일을 선택한다.

다른 폴더의 데이터를 추가 할 경우 우측 하단은 Browse to Copy Samples를 선택하고 추가할 데이터를 불러 올 수 있다. (데이타를 복사해 오는 것으로 같은 데이타가 서로 다른 폴더에 저장되어 중복될 수 있다.)

MassHunter Quantitative B 0.7 이후 버젼의 경우 Batch file 을 만들면 자동으로 Add Samples이 실행 된다.

<!-- ===== PDF p.85 ===== -->

## Quantitation Method 만들기

상단의 메뉴에서 Method -> New ->New Method from Acquired SIM data 을 선택한다. 일반적으로 정량 분석은 SIM 데이타를 기반으로 한다

(Scan 데이타와 비교하여 감도가 20-100배 낮은 검출 한계를 갖는다)

필요에 따라 Scan 데이타일 경우, New Method from Acquired Scan data 등을 선택하여 주고, 7000 Series GC/MS/MS를 이용하여 수집한 MS/MS (MRM) 데이타의 경우 QQQ Quantitative 아이콘을 실행하여 Method -> New ->New Method from Acquired MRM data 을 선택한다.

데이타 선택 창이 나타나면 STD 데이타 중의 하나의 데이타를 선택하여 Open 한다. 선택된 데이타의 크로마토그램을 보면서 Quant Method 를 선정해야 하므로 모든 물질의 피크가 보여야 한다.

7000 Series GC/MS/MS 를 이용하여 분석시 Method 작성할 때 Save Copy of Method With Data 항목이 체크되어 MRM 데이타를 얻었다면, 편리하게 Quant Method를 만들 수 있다.

GC/MS/MS는 MRM 질량을 입력할때 각 질량의 Compound Name을 적게 되어 있다.

분석이 다 끝나고 Quantitative Analysis에서 데이타를 불러오면 이미 입력되어 있는 Compound Name별로 자동 정렬되어 Compound Table 이 자동 완성 된다. 따라서 정량한 물질들을 일일이 입력하는 것이 아니라 자동 완성된 List를 기반으로 Quant Method 세부 사항(RT, Qualifier ion, integration parameter) 들을 확인하기만 하면 된다.

<!-- ===== PDF p.86 ===== -->

Single MS 데이타(SIM, Scan, GC/MS/MS를 이용하여 얻어진 SIM, Scan)의 경우 선택된 데이타를 기반으로 직접 입력 해주어야 한다.

Scan 데이타의 경우 자동으로 Peak Deconvolution 에 의해 Compound Table이 만들어지지만, 원치 않는 데이타가 포함되는 경우도 있어 전체 목록을 삭제하고 수자업으로 입력하는 것을 추천한다.

**Method Table**

**Sample Information**

**Method Tasks**

**Compound Information**

Quant하기 전에 Qualitative analysis 를 통해 STD 들의 RT, 정량이온, 정성이온 등의 정보를 미리 확인 하는 것을 추천하며, 또한 이 list를 Excel file 등으로 관리하면 Method (Compound) 정보 관리가 편리하다.

<!-- ===== PDF p.87 ===== -->

## Compound Setup 및 Qualifier Setup

Sample Information 창에 불러온 STD 데이타의 크로마토그램이 표시된다.

크로마토그램의 확대/축소 등을 하면서 정량을 원하는 피크를 찾아 마우스 더블 클릭하여 스펙트럼을 추출 한다.

추출된 스펙트럼에서 정량 이온의 질량 스펙트럼을 선택하여 마우스 우 클릭하면 위의 그림처럼 메뉴가 나타나고 New Compound를 선택한다.

(질량 선택시 질량 값 위에 파란색의 역삼각형이 표시 된다.)

다시 정성이온의 질량 스펙트럼을 선택하고 마우스 우 클릭하여 New Qualifier를 선택한다.

Method table의 새로 생성된 칸에 STD 물질명을 적어준다. (STD,ISTD 구별 없이 편의에 따라 입력한다)

정량할 물질의 수만큼 반복한다.

<!-- ===== PDF p.88 ===== -->

## Retention Time Setup

Left RT Delta, Right RT delta는 RT가 흔들릴 경우에 Peak를 찾고 peak Integration 이 되는 범위를 설정하는 것으로 기본값이 1min으로 설정되어 있으나 GC/MS 데이타의 peak가 Sharp한 것을 감안하여 0.2-0.5min 정도로 설정하여 준다.

## ISTD Setup (ISTD 법으로 분석 시)

ISTD Flag 항목에서 ISTD에 해당하는 물질에 체크를 하여 주고 TYPE 항목에 ISTD 또는 Target 을 선택하여 준다.

ISTD Compound Name에서 각 Compound별 해당 ISTD 선택하고, ISTD Conc. 에서 각 ISTD의 농도를 적어준다.(Mutil ISTD 를 사용한 분석도 쉽게 설정할 수 있다.)

<!-- ===== PDF p.89 ===== -->

## Concentration Setup

Units 항목에 STD의 농도 단위를 선택 또는 입력하여 준다. (예, ppm, ppb, ug/L)

Compound Name 에서 마우스 우 클릭을 하여 나타난 메뉴에서 New Calibration Level을 클릭하여 준다. 분석한 STD 수 만큼 반복한다.

또는 좌측의 Method Task → Manual Setup Tasks 에서 New Calibration Level을 STD 수 만큼 눌러 준다.

Compound Name 밑으로 생성된 Calibration Level 입력창에 Level (STD 번호)과 Conc.(분석 농도)을 입력한다.

하나의 STD에 대한 STD 농도 입력이 끝났으므로 다른 STD의 농도를 반복하여 생성 하거나 기존 것을 복사한 후 필요시 일부 항목을 수정할 수도 있다.

마우스 우 클릭을 하여 나타난 메뉴에서 Copy Calibration Level To.. 를 선택한다.

새로 나타난 창에서 Calibration level을 복사할 다른 STD 항목을 선택하여 주면 해당 STD에도 같은 Calibration Level 및 농도 들이 복사되어 입력되어 있다.

<!-- ===== PDF p.90 ===== -->

## Calibration Curve Setup

작성할 검량선에 대해 추세선을 어떻게 그릴지 설정을 할 수 있다.

**Curve Fit**

- Linear
- Quadratic
- Power
- 1st order ln
- 2nd order ln
- Average response factors

**Curve Fit Origin**

- Ignore
- Include
- Force
- Blank offset

**Curve Fit Weight**

- None (equal wt.)
- 1/x
- 1/x²
- 1/y
- 1/y²
- Log
- 1/SD²

위와 같이 설정을 바꿀수 있지만 검량선 작성시 추천 사항은 다음과 같다. 최소 3 point 이상, Linear, Ignore, None를 추천한다.

## Globals Setup

복잡한 Matrix의 시료를 분석할 경우, 순수한 STD 만을 이용한 검량선 작성이 아니라 시료 Blank Matrix에다 STD를 추가하여 검량선을 그리는 Standard Addition 방법을 사용할 수 있다.

이때 Globals Setup에서 Standard Addition 을 체크 하여 준다.

<!-- ===== PDF p.91 ===== -->

## Integration Parameters Setup

Integrator selection 을 통해 다양한 적분방법을 설정 할 수 있다.

- Chemstation : UV 데이타를 적분 시 유용하다.
- General : MSD Chemstation 에서 RTE Integrator 와 동일한 적분 방법
- Universal : MSD Chemstation 에서 Chemstation Integrator와 동일한 적분 방법 (Chemstation 데이타 처리하기 참고)
- MS/MS, MS/MS(GC) : 1세대 MS/MS 용 자동 적분 방법. 피크를 넓게 잡아서 권장 하지 않는다.
- Agile : GC/MS 용으로 만든 2세대 자동 적분 방법. 사용 권장
- Agile 2 : GC/MS 용으로 만든 3세대 자동 적분 방법. 사용 권장(B.07버젼 이후 버젼 지원)

다양한 적분 방법이 존재하여 사용이 편리한 방법을 선택하여 사용할 수 있으며, Universal, Agile, Agile 2 등을 권장 한다. Chemstation과 비교하여 MassHunter에서 처리되는 면적값이 약 10배 정도 작다.(소프트웨어가 다르기 때문에 단위 계산법이 조금 다르다)

기본적인 적분방법 설정하는 것 이외에서 peak filters를 통해 적분되는 peak 를 제한 할 수 있다. Default 설정으로 가장 큰 피크를 기준으로 면적이 5% 이하이면 적분이 되지 않는다.

따라서 peak의 면적 차이가 많이 나는 물질을 동시 분석시에는 이 filter의 기본 설정값에 의해 적분이 안될 수도 있으므로, 일정 수치의 절대 면적으로 바꾸어 설정하는 것이 좋다.

기본값으로 설정된 Filter를 확인하고 수정한다.

정량이온(Quantifier) 와 정성이온(Qualifier) 등 모든 이온에 대해서 개별로 Integration parameter 값을 설정할 수도 있다.

Apply All 또는 Apply를 눌러 하나의 STD또는 전체 STD 물질에 공통으로 적용 시킬수 있다.

<!-- ===== PDF p.92 ===== -->

## Smoothing Setup

크로마토그램은 Scan time 간격으로 얻어진 데이타 포인트들을 연결한 꺽은선 그래프이다. Scan Time이 짧을 경우 수많은 포인트들로 인하여 곡선처럼 보이는 경우도 있고, scan time이 늘어날 경우 sharp한 피크로 안보일 수도 있다. 이로 인하여 피크의 중간 부분에서 일자의 직성이 이어지거나, spike 형태를 보이기도 한다. 이를 주변 데이타 포인트의 평균 값을 기준으로 재구성하는 것을 Smoothing이라고 한다.

피크 Integration할때 의도치 않게 피크를 일부분만 Integration이 되는 경우가 있으므로, 아래의 예시와 같이 Smoothing을 주고 피크 Integration을 할 수 있다.

실제 다른 물질이 포함되어 반영된 데이타 일 수도 있으므로 Smoothing 기능을 남용하는 것은 좋지 않다.

**Smoothing 전의**

데이타

**Smoothing 후의**

데이타

좌측 Method Tasks에서 Advanced Tasks → Smoothing Setup 을 선택하고 우측에 Method Table 상의 Compound 목록에서 각 물질별 또는 각 질량별 Smoothing Setup을 지정할 수 있다.

Smoothing 항목을 눌러 평균값을 계산할 계산 방법을 설정하는데 있어서 Gaussian 방법을 권장한다.

<!-- ===== PDF p.93 ===== -->

## 추가 수정 사항

기본적인 Quant Method 입력이 끝났으면 Detail 부분을 일부 수정할 수 있다.

Retention time의 정확한 피크 꼭지점 시간 및 Qualifier 의 정확한 비율 자동 계산하기이다.

상단 메뉴에서 Update → Update Retention Times 또는 Update Qualifier Rations 을 눌러준다.

아래와 같이 나타나며 Select All 하고 OK를 눌러주면 실제 데이타상에서 정확한 RT와 Qualifier ratio가 수정된다.

## Validate

앞선 내용을 모두 확인 및 설정 하였다면, Method의 오류가 없는지(필수 입력항목 체크) 확인 할 수 있다.

Method Tasks → Save/Exit 에서 Validate를 눌러 확인한다.

오류가 발견되지 않으면 아래와 같은 안내 메세지가 나타난다.

오류가 발견되었다면 다음의 메세지와 함께 화면 하단에 Error list가 나타나고, List 항목을 마우스 더블 클릭하면 바로 수정할 수 있도록 항목이 이동된다.

<!-- ===== PDF p.94 ===== -->

## Quant Method Save (as)

지금까지 설정한 Quant Method를 저장한다.

저장 할 수 있는 확장자는 ****.m 이라는 Acquisition Method 와 같은 확장자로 저장 할 수도 있고,

***.quantmethod.xml 이라는 확장자로 저장 할 수도 있다.

Acquisition Method 같은 확장자를 사용시에는 같은 이름으로 저장하여 Acqu +Quant 내용이 모두 포함된 Method를 만들 수도 있다.

확장자와 상관없이 Quant Method를 다른 이름으로 저장시에는 데이타가 존재하는 폴더 또는 Quant Method만 저장하는 폴더를 따로 생성하여 관리하는 것이 좋다.

## Exit

모든 Method 설정 및 저장까지 완료가 되었다면, Method Tasks → Exit 를 눌러 Quantitative Analysis 기본 화면으로 나올 수 있다.

위와 같은 안내 메세지가 나오면 Yes를 눌러서 빠져 나온다.

메시지 하단의 선택하는 창은 추후 Batch Table 수정 후에 재 설정할 수 있으므로 선택을 안 해주어도 된다.

- Analyze : Batch Table 에 Calibration 데이타를 이용하여 검량선을 새로 작성후, 시료 데이타를 정량 계산 하기
- Quantitate : Method에 저장되어 있는 검량선을 이용하여 시료 데이타만을 계산하기
- Integrate : 정량 계산은 하지 않고 피크 적분하여 Area만 계산하기
- None : 아무것도 하지 않기

<!-- ===== PDF p.95 ===== -->

## Analyze Batch

Batch Table의 Type에서 각 시료에 맞게 선택한다.

Calibration STD시료는 Cal 선택, 시료는 Sample를 선택, 바탕시료는 Blank 선택 Level에서는 Cal 선택한 항목에 대해 STD Level을 입력한다.

Analyze Batch 를 눌러 계산하고 저장 한다.

데이타를 확인하고 일부 데이타에서 수정이 필요한 사항이 있다면 Method → Edit를 눌러 Quant Method 설정을 수정하고 다시 계산하여 준다.

Calibration curve Fit 을 변경하고 싶으면 Method를 새로 작성 또는 Edit를 하는 것이 아니라 우측 하단의 Calibration Curve에서 마우스 우 클릭하여 Curve Fit Assistant를 선택하여 알맞은 curve fit을 선택하고, 원하는 Curve fit을 선택한 후 마우스 우클릭하여 Accept Assistant Curve를 선택하여 바꾸어 준다.

- Curve Fit Assistant : Calibration Curve를 그릴 수 있는 모든 경우의 수로 계산한 다음 가장 좋은 상관계수를 가지로 있는 것부터 나열된다.

모든 과정이 끝나면 File → Save Batch를 눌러 저장한다.

<!-- ===== PDF p.96 ===== -->

## 검량선 재 작성하기

기존에 분석하였던 Quant Method가 있다면 매번 새로 만드는 것이 아니라 기존 것을 불러와서 검량선 또는 시료만을 다시 계산할 수 있다.

Quantitative Analysis 실행하기

File → New Batch 만들기

File → Add samples 를 이용하여 새로 분석한 데이타를 불러 오기

Method → Open → Open Method From Existing File 을 눌러 기존의 저장된 Quant Method를 불러온다.

필요시 일부 Quant Method 내용을 수정하고 (STD 농도 등) Method 를 save 또는 Save as하고 빠져 나온다.

Batch table에서 Type 항목을 수정하고(Cal, Sample, Blank, QC등) 상단 아이콘 모음에서 Analyze Batch 버튼을 눌러 계산하여 준다.

모든 과정이 끝나면 File → Save Batch를 눌러 저장한다.

리포트 를 작성한다 (Batch file이 저장되어야지만 리포트 프린트 할 수 있다.)

<!-- ===== PDF p.97 ===== -->

## 리포트 만들기

MassHunter 는 분석 방법(ESTD, ISTD)이나 리포트의 목적(Sample report, Summary)등에 따라 수 많은 Report Templates을 제공한다.

실제 출력 해보거나 Report Index를 보고 알맞은 Report Template를 선택 편집한다.

Window 의 바탕화면에 Report Index 가 없다면 MassHunter Quantitative Analysis Software CD의 다음의 경로의 폴더를 (F:/Supplemental/ReportINDEX) 바탕 화면에 복사 한다.

폴더 안에 INDEX_QuantReports_B_0XXX.xlsm을 클릭하면 아래와 같은 Excel 화면이 나타나고 하이퍼링크를 통해 각 Report Template별 출력예시를 볼 수 있다.

하이퍼링크를 통해 열어본 Report 예시 파일중 일부

<!-- ===== PDF p.98 ===== -->

모든 리포트는 Analyze Batch가 끝나고 File → Save Batch가 되어야만 수행 할 수 있다.

상단의 메뉴에서 Report → Generate 를 클릭한다.

아래와 같은 창이 나타나면 Report Method를 불러와서 OK를 눌러 리포트를 생성한다.

Report Folder를 따로 수정하지 않았다면, Batch File에 QuantReports라는 Sub 폴더가 생성되고, 다시 Batch file 명으로 Sub 폴더가 생성되어 리포트 파일 들이 저장된다.

여러번 리포트를 하였다면 ‘-1’, ‘-2’ 등의 숫자가 더 표시되어 저장된다.

기존의 사용하던 Report Method가 있다면 Choose를 눌러 주어 불러 오면고, 새로 작성할 경우에는 New 를 눌러 Report Method를 만들어 준다.

<!-- ===== PDF p.99 ===== -->

Templates Tab 의 하단에 Add Template를 눌러 원하는 리포트 양식(***.xltx)을 불러 온다.

일반적으로 다음의 폴더 밑에 기본 제공되는 리포트 양식이 저장되어 있다

D:\ MassHunter \ Report Templates \ Quant \ en-US \ A4 \ 이하의 폴더에서 원하는 양식 선택

외부 표준법(또는 표준물 첨가법)일 경우는 ESTD 폴더 내부 표준법일 경우는 ISTD 폴더

권장하는 리포트 양식은 Part_Graphics 폴더의 리포트 양식이나, Sample report의 경우 ND 로 표시 되는 데이타는 출력이 되지 않는다.

따라서 Sample Report는 NotDetected_Graphics 폴더에 있는 Sample Report 양식을 추천한다.

리포트 양식이 선택 되었다면, Publish format를 선택하여 준다.

모든 리포트는 먼저 Execl 파일로 저장이 되고 추가적으로, Publish format 설정에 따라서 PDF, Text, XPS, CSV 등으로 출력도 가능하며, Printer 설정을 선택해주어야지만 종이로 리포트가 출력이 된다.

Results Tab을 눌러 Instrument type를 선택하고 Auto로 선택한다.

<!-- ===== PDF p.100 ===== -->

리포트에 출력되는 크로마토그램과 스펙트럼은 기본값에 의하여 자동 추출되어 저장되는데 그래프의 색이나 피크 상단의 이름 표시등 원하는 수정 사항 등이 있으면, Graphics settings Tab을 항목별로 수정한다.

모든 설정이 끝났으면, File → Save Method As를 눌러 Report Method를 저장한다.

저장 할 수 있는 확장자는 ****.m 이라는 Acquisition Method 와 같은 확장자로 저장 할 수도 있고,

***.quantreportmethod.xml 이라는 확장자로 저장 할 수도 있다.

Acquisition Method 같은 확장자를 사용시에는 같은 이름으로 저장하여 Acqu +Quant + Report 내용이 모두 포함된 Method를 만들 수도 있다.

Report Method 의 경우 분석하는 방법이 아니라 데이타 출력을 어떠한 양식으로 하는지 양식을 연결해주는 Method 이므로 다른 분석에도 공동으로 적용 시킬 수 있다.

따라서 Report method는 별도의 폴더를 생성하여 저장하여 관리하는 것이 편리하다.

<!-- ===== PDF p.101 ===== -->

Sample/Compounds 에서 Choose Samples 또는 Choose compound 를 눌러 Batch Table 의 일부시료나 분석한 STD 물질중에 일부 항목만을 선택적으로 리포트 할 수 있다.

동시 분석을 하였으나, 리포트를 따로 하여야 하는 항목이나, Blank 시료 등을 리포트 항목에서 제외 시킬 경우에 많이 사용한다.

마지막으로 OK 버튼을 눌러 리포팅을 한다.

<!-- ===== PDF p.102 ===== -->

## Spectroscopy Product Line

**7900 ICP-MS**

**280 AAS**

**8800 ICP-MS/MS**

**4200 MP-AES**

**5100 ICP-OES**

**Molecular Product Line**

**CARY 630 FTIR**

**CARY 4000/5000/6000i/7000 UN-VIS NIR**

**CARY 600 Series FT-IR Microscope**

**Chromatography Product Line**

**5977A GC/MSD**

**6500 Series LC/Q-TOF**

**7000 Series GC/MS/MS**

**7200 Series GC/Q-TOF**

**6400 Series LC/MS/MS**

<!-- ===== PDF p.103 ===== -->

이책은 Agilent의 영업 및 기술, 교육 지원을 제외한 어떠한 용도로도 배포 및 복사를 할 수 없는 비매품입니다.
