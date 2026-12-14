# CMP 최종발표 작업 이어받기 (2026-12-14 기준)

노트북의 Claude가 이 문서 하나로 지금까지의 작업을 이어갈 수 있게 정리한 것입니다.

---

## 0. 다른 컴퓨터에서 시작하는 순서

GitHub 공개 저장소 `ckdydgh901/cmp-final-presentation`으로 두 컴퓨터를 맞춥니다. 처음 세팅은 `노트북_첫_프롬프트.md`, 평소 작업 방식과 규칙은 `CLAUDE.md`에 있습니다.

| 항목 | 다른 컴퓨터에서 |
|---|---|
| 작업 문서, 그림, 노트북, 데이터, 스크립트 | 저장소로 맞춤 |
| 미리캔버스 디자인, 드라이브, 노션 | 온라인에 있어 그대로. 커넥터 연결 확인 |
| 디자인 주소(`로컬_링크.md`) | 올라가지 않음. 처음 한 번 사용자가 알려 줌 |
| 이전 대화 내용 | 따라오지 않음. 이 문서와 일지로 대신함 |
| 파이썬 환경(`venv/`) | 컴퓨터마다 새로 만듦(5번) |

커넥터: MiriCanvas(팀 `호야`, 필수), Google Drive(필수), Notion(권장).

---

## 2. 작업 방식 (메모리에 저장할 내용)

- 대화는 한국어로, 쉬운 말로 설명한다.
- 먼저 **파악하고 설명**한다. 요청하기 전에는 PPT를 만들거나 디자인·내용을 제안하지 않는다. (이후 2026-12-14에 "시연 PPT를 만들어 달라"는 요청이 있어 시연본을 한 번 만들었음)
- 분석과 발표자료는 계속 수정 중이다. 지금 내용으로 PPT를 꼭 만들어야 하는 것은 아니다. 숫자와 결론은 날짜가 찍힌 스냅샷으로 보고, 쓰기 전에 최신 파일을 다시 읽는다.
- 정확성에 영향을 주는 사실 문제는 바로 알린다.
- PPT를 만들 때: 세련되고 깔끔하게, 지금 디자인의 글꼴 분위기 유지, 한 슬라이드에 주제 하나, 사용자가 이미 완성한 슬라이드는 그대로, 사용자의 개요와 틀을 활용.
- 원본 디자인은 요청 없이 수정하지 않는다.
- 작업할 때마다 `CMP_작업_일지.md`에 한 일과 시행착오를 이어서 적는다(일지 맨 위의 기록 규칙을 따른다).
- 모식도는 핵심만 담아 글 없이 읽히게 그린다. 청중이 공정을 깊게 알 필요는 없다. 기준은 시연본 8페이지(`그림/README.md`).
- 간격과 정렬은 화면에서 재 본 뒤에 보고한다.

---

## 3. 프로젝트와 자료 위치

- 과정: 구로구-숭실대 "AI를 활용한 반도체 공정 장비 데이터분석 전문가 양성과정" (더인에듀)
- 팀: 1조 "일하고 싶조" — 고인혁, 김규린, 김서진, 배준호, 차용호
- 주제: CMP 공정 데이터 분석 (PHM Society 2016 Data Challenge)
- 할 일: 최종발표 PPT

### 미리캔버스

| 이름 | 식별자 | 설명 |
|---|---|---|
| 원본 `더인에듀_1조_CMP 프로젝트` | 주소는 `로컬_링크.md` | 작업 중인 18페이지. **수정한 적 없음.** 마지막 확인한 수정 시각 2026-12-14T07:10:50Z |
| 시연본 `더인에듀 1조 CMP 프로젝트 (시연본)` | 주소는 `로컬_링크.md` | 2026-12-14 생성. 현재 25페이지(4번 표) |
| 브랜드 키트 `CMP 1조 발표` | brandKitIdx `91914` | 원본을 양식으로 쓰려고 새로 만듦 |
| 등록한 양식 | templateKey `brandkit:10926` | 원본 PPTX를 올려 등록한 17페이지 양식 |
| 양식 디자인 파일 2개 | 이름으로 확인 | 내 드라이브에 생긴 것. 앞의 것은 처음 등록(14페이지)의 흔적 |

- 디자인 주소는 이 공개 저장소에 적지 않고, 각 컴퓨터의 `로컬_링크.md`(올라가지 않음)에 둡니다. 없으면 사용자에게 미리캔버스 편집 화면 주소를 받아 만듭니다.
- 양식 글꼴: Gmarket Sans, Pretendard

### 구글 드라이브

- 팀 폴더 `1조 CMP 프로젝트`
  - `CMP_DATA분석_김규린.ipynb`, `CMP_모델링_1차_김규린.ipynb`, `CMP_모델링_2차_김규린.ipynb`
  - `261214_반도체 팀프로젝트 회의` 문서
- `data` 폴더
  - `cmp_{train,val,test}_X.csv.gz`, `cmp_{train,val,test}_y.csv`, `cmp_step4.pkl`
  - `PHM-Data-Challenge-master.zip` (커넥터 10MB 제한으로 받지 못함)

링크와 파일 ID는 적지 않습니다(공개 저장소). 드라이브 커넥터에서 이름으로 찾습니다.

### 노션

- `팀 프로젝트 준비` 페이지 (2026-12-14에 드라이브에만 있던 내용을 여기로 옮겨 동기화함)
- 과정 페이지

링크는 적지 않습니다. 노션 커넥터에서 이름으로 찾습니다.

---

## 4. 현재 상태

### 한 일

1. 원본 PPT, 팀 노트북 3개, 데이터를 읽고 분석을 다시 실행해 이해 노트를 작성 (부록 A)
2. 드라이브 → 노션 동기화
3. 원본을 PPTX로 내려받아 브랜드 키트 양식으로 등록하고, 새 시연본 생성
4. 시연본 보정: 적용 분야 페이지 제목 줄바꿈, 용어 설명·분석 절차 페이지의 설명 글 위치
5. 목차(2)와 간지(6)에 `CMP 적용 분야` 반영, 번호와 간격 맞춤
6. 공정 소개의 사진 3개를 직접 그린 모식도로 바꾼 판 작성(8페이지)

### 시연본 25페이지

| 페이지 | 내용 | 확인할 점 |
|---|---|---|
| 1 | 표지 "공정 데이터 기반 CMP 이상 탐지" | 제목은 임시 |
| 2 | 목차 | CMP 공정 아래 3항목 |
| 3 | 간지 01 프로젝트 개요 |  |
| 4 | 주제 선정 배경 | "공정 데이터 기반"은 임시 |
| 5 | 프로젝트 목표 |  |
| 6 | 간지 02 CMP 공정 | 목록 01·02·03 |
| 7 | 01 공정 소개 (사용자 완성본, 사진) | 그림 출처 필요 |
| 8 | 01 공정 소개 (단순한 모식도) | **그림의 좋은 예시.** 7과 둘 다 남김 |
| 9 | 01 공정 소개 (이름표 있는 이전 모식도) | 사용자가 추가한 페이지. 예시 아님 |
| 10 | 02 CMP 적용 분야 4분류 | 설명 문구는 Claude의 일반 지식 |
| 11 | 03 장비 구성 요소 | 설명 문구는 Claude의 일반 지식, 그림 출처 필요 |
| 12 | 간지 03 Data 분석 |  |
| 13 | 용어 설명 | 사진은 원래 양식의 예시 |
| 14 | 분석 절차 | 사진은 원래 양식의 예시 |
| 15 | 데이터 구성 |  |
| 16 | 이상 판정 기준 |  |
| 17 | 센서 정보의 한계 |  |
| 18 | 경보 모델 성능 | **직전 측정값을 안다는 가정** |
| 19 | 방법별 비용 비교 | **같은 가정** |
| 20 | 간지 04 결론 |  |
| 21 | 결과 요약 | "모델 비용이 가장 낮음"은 **확인 필요** |
| 22 | 한계와 과제 | 사진은 원래 양식의 예시 |
| 23 | Reference | 데이터 출처만 있음 |
| 24 | Q&A |  |
| 25 | Thank you |  |

7~9페이지 오른쪽 아래 번호는 복제한 페이지라 모두 `07`입니다.

### 발표 전에 남은 확인

1. **가장 중요:** 팀 모델은 직전 웨이퍼의 측정값을 연마 전에 안다고 가정합니다. Claude가 확인용으로 연마가 끝난 웨이퍼만 써서 다시 계산하면 모델 비용 577, EWMA 513으로 순위가 뒤집힙니다(부록 A의 6번). 팀 결과가 아니므로 분석 담당 팀원과 상의합니다.
2. 1·4페이지 임시 문구 확정
3. 10·11페이지 설명 문구 확인
4. 7·11페이지 그림 출처를 Reference에 추가
5. 13·14·22페이지 사진 교체 여부
6. 원본이 그 사이 바뀌었으면 시연본에는 반영돼 있지 않음

### 미리캔버스 수정 요령 (Claude용)

- 시연본 고치기: `get_design_info` → `get_design_preview` → `get_design_structure`(페이지 하나씩) → `update_design`. 사용자 요청 수정은 `userRequested=true`. 작업 전 `design/edit-request` 안내서를 읽는다.
- 처음부터 다시 만들기: `brandkit:10926`으로 `get_template_structure` → `design/create-from-template` 안내서 순서. 양식은 2026-12-14의 원본 기준이라, 원본이 많이 바뀌었으면 다시 내려받아 등록해야 한다.
- 이전 세션의 `planRef`는 다시 쓸 수 있다고 가정하지 않는다.
- 목차·간지·표지는 글상자 추가와 이동이 막혀 있다. 요령은 일지의 시행착오 표를 본다.
- 직접 그린 그림은 `register_svg_image`로 올려 `add_image`로 놓는다. 그림 안에는 글자를 넣지 않는다.

---

## 5. 분석을 실행하는 환경

`venv/`와 `run/`을 뺀 나머지는 저장소에 들어 있습니다. PPT 작업만 할 때는 실행하지 않아도 됩니다.

### 5-1. 구성

```text
cmp-final-presentation/
├─ CMP_작업_이어받기.md
├─ 팀_분석노트북/   ← ipynb 3개
├─ data/        ← csv.gz 3개, csv 3개
├─ 그림/         ← 모식도 SVG, 좋은 예시, 그리는 규칙
├─ run/         ← 실행 결과가 생기는 빈 폴더
├─ scripts/     ← run_nb.py, timing.py (내용은 부록 B, C)
└─ venv/
```

### 5-2. 파이썬

이 컴퓨터에서는 Python 3.14.6을 썼습니다. 팀의 Colab과 버전이 같지는 않을 수 있습니다.

`requirements.txt` (폴더에 있음):

```text
numpy==2.5.5
pandas==2.3.3
scikit-learn==1.7.2
scipy==1.18.1
matplotlib==3.11.2
seaborn==0.13.2
xgboost==3.4.1
Jinja2==3.1.6
```

macOS:

```bash
python3 -m venv venv && ./venv/bin/pip install -r requirements.txt
```

Windows (PowerShell):

```bash
py -m venv venv; .\venv\Scripts\pip install -r requirements.txt; $env:PYTHONUTF8=1
```

macOS에서는 xgboost가 `libomp`를 찾지 못해 2차 노트북이 중간에 멈춥니다. 따로 설치하지 않고 scikit-learn에 들어 있는 것을 쓰면 됩니다(이 컴퓨터에서 쓴 방법). 아래 2차 실행 명령에 이미 넣어 두었습니다. `brew install libomp`로 설치해도 됩니다.

### 5-3. 실행 (macOS 기준, 저장소 폴더에서)

`run_nb.py`는 실행 중에 `run/`으로 이동하므로 **절대 경로**를 넘겨야 합니다. Windows에서는 `./venv/bin/python`을 `.\venv\Scripts\python`으로 바꾸고, `$PWD`는 그대로 쓰며, 2차 명령 앞의 `DYLD_LIBRARY_PATH=...` 부분은 뺍니다.

```bash
./venv/bin/python scripts/run_nb.py "$PWD/팀_분석노트북/CMP_DATA분석_김규린.ipynb" "$PWD/data" "$PWD/run" "$PWD/run/eda.json"
```

```bash
DYLD_LIBRARY_PATH="$(ls -d "$PWD"/venv/lib/python*/site-packages/sklearn/.dylibs)" ./venv/bin/python scripts/run_nb.py "$PWD/팀_분석노트북/CMP_모델링_2차_김규린.ipynb" "$PWD/data" "$PWD/run" "$PWD/run/m2.json"
```

```bash
./venv/bin/python scripts/timing.py "$PWD/data" "$PWD/run/cmp_step4.pkl"
```

`timing.py`는 pickle 파일을 읽으므로 **방금 직접 만든** `run/cmp_step4.pkl`만 넘깁니다.

기대 결과: 2차 Test AUC 0.740, 비용 482 (EWMA 499) / 끝난 웨이퍼만 쓰면 AUC 0.713, 비용 577 (EWMA 513).

---

## 부록 A. 분석 이해 노트

작성 2026-12-14. 팀 노트북 3개와 데이터를 읽고 다시 실행한 결과입니다.

### 1. 한 문장으로

> CMP에서 얼마나 깎였는지(제거율)는 연마가 끝나야 알 수 있으니, **직전 웨이퍼들의 측정 결과를 보고 다음 웨이퍼가 평소와 다를지 미리 경보**해 보자.

### 2. 먼저 알아야 할 말

| 말 | 뜻 |
|---|---|
| 제거율 (RR) | 웨이퍼를 깎아낸 속도. 이 분석의 정답값 |
| MODE | 공정 단계(A/B) + 챔버 묶음. A_1~3(약 150), A_4~6(약 73), B_4~6(약 82) |
| drift | 평소 수준 자체가 시간이 지나며 움직이는 것 |
| MED | 같은 MODE의 직전 200장 중앙값 = "요즘 평소 수준" |
| DEV | 제거율 − MED = 평소보다 얼마나 높거나 낮은가 |
| 이상 | 직전 200장의 5~95% 범위를 벗어남. **실제 불량 판정이 아님** |
| AUC | 이상과 정상을 가르는 능력. 0.5는 찍기, 1은 완벽 |
| 재현율 | 실제 이상 중에서 경보로 잡은 비율 |
| 정밀도 | 경보 중에서 실제 이상이었던 비율 |
| MAE | 예측이 평균적으로 빗나간 크기. 작을수록 좋음 |

### 3. 데이터

- PHM Society 2016 Data Challenge의 CMP 데이터
- 센서(X): 약 1초 간격 기록, 웨이퍼당 약 342줄, 25개 열, 총 973,154줄, 장비 1대
- 정답(y): 웨이퍼당 제거율 1개. 2,829장 중 측정 오류 4장(4,000대 값)을 빼고 2,825장
- 결측치는 없음. 완전히 똑같은 줄이 2,351개 있고 노트북에서는 따로 처리하지 않음

### 4. 분석 흐름 (왜 → 무엇을 → 결과)

1. **웨이퍼 1장 = 1줄로 요약.** 센서가 꺼져 있을 때의 0이 평균을 흐려서, 켜진 구간 평균과 켜진 비율을 따로 만듦. 중복을 빼고 46개 변수.
2. **시간순으로 나눔.** 드레서 교체를 기준으로 Train 1,027 / Val 998 / Test 800. 과거로 배워 미래를 맞히는지 보려는 것.
3. **센서·소모품만으로 예측 → 실패.** 미래 구간 R² −1.66. 제거율 수준이 올라갔기 때문 (B_4~6 평균 71.6 → 82.2 → 87.0). 시간을 섞어 평가하면 R² 0.80으로 좋아 보임.
4. **직전 웨이퍼의 제거율을 사용.** 회귀 모델 Test MAE 2.65. 다만 "직전 3장 평균"도 2.75라 차이는 약 4%.
5. **연마 전 이상 경보.** 입력 4개(직전 편차, 직전 3장 편차, 직전 이상 여부, 직전 5장 중 이상 수), Logistic 회귀.
   - Test AUC 0.740
   - 이상 96장 중 68장 경보(70.8%), 경보 270번 중 실제 이상 25.2%
   - 경보 기준 0.29는 "놓침 1건 = 헛경보 10건"이라는 **가정** 아래 Val 비용이 최소인 값
   - 비용: 모델 482 < EWMA 관리도 499 < 직전 이상 규칙 671
6. **추가 확인.** 드레서 교체 직후(사용량 0~100) 이상 비율 30%, 제거율 약 +7. 센서만 쓴 모델의 Test AUC는 0.44~0.55로 찍기 수준.

### 5. 노트북이 3개인데 숫자가 다른 이유

`DATA분석`(전처리) → `모델링 2차`가 이어지는 한 쌍이고, `모델링 1차`는 그 이전 버전입니다. 2차가 최신이라는 것은 파일 이름과 내용으로 본 판단입니다.

| 항목 | 1차 | 2차 |
|---|---|---|
| 제거율 예측 Test MAE | 2.77 | 2.65 |
| 경보 모델 | 랜덤포레스트 | Logistic |
| 경보 기준 | 0.35 | 0.29 |
| Test AUC / 재현율 | 0.751 / 69.8% | 0.740 / 70.8% |
| EWMA 비용 (모델은 둘 다 482) | 559 | 499 |
| 30·60·120초 센서 실험 | 있음 | 없음 (연마 전체만) |

- EWMA 비용이 다른 것은 EWMA 점수를 만들고 기준을 찾는 코드가 서로 다르기 때문입니다. 그래서 "모델이 EWMA보다 14% 낫다(1차)"와 "3% 낫다(2차)"가 갈립니다.
- 재실행 결과: DATA분석과 2차는 저장된 수치가 그대로 나왔고, 팀의 `cmp_step4.pkl`도 새로 만든 것과 값이 같았습니다.
- 1차는 처음부터 순서대로 실행하면 두 곳에서 멈춥니다(`dup`, `roc_auc_score` 정의 없음). 고쳐서 돌리면 랜덤포레스트 경보 기준이 0.36, 재현율이 67.7%로 조금 달라집니다.

### 6. 꼭 알아야 할 점: "직전 웨이퍼 결과를 연마 전에 알 수 있는가"

팀 모델은 **먼저 시작한 웨이퍼의 제거율은 모두 이미 측정됐다**고 가정합니다. 데이터의 시간을 보면, 같은 MODE의 직전 웨이퍼가 **아직 연마 중일 때 다음 웨이퍼가 시작된 경우가 52.6%** (Test 50.2%)입니다.

"이미 연마가 끝난 웨이퍼"만 쓰도록 바꿔서 2차 방식을 다시 계산했습니다. 이건 **팀 결과가 아니라 제가 확인용으로 돌린 것**입니다.

| Test 결과 | 팀 가정 | 끝난 웨이퍼만 |
|---|---|---|
| Logistic AUC | 0.740 | 0.713 |
| 재현율 | 70.8% | 57.3% |
| 모델 비용 | 482 | 577 |
| EWMA 비용 | 499 | 513 |
| 단순 규칙 비용 | 671 | 740 |
| 제거율 MAE (회귀 / 직전 3장 평균) | 2.65 / 2.75 | 2.85 / 2.92 |

- 경보는 여전히 찍기보다 낫지만(AUC 0.71), 성능이 내려가고 **EWMA가 모델보다 비용이 낮아집니다.**
- 연마가 끝나는 즉시 측정 결과가 나온다고 친 것이라, 계측 시간까지 있으면 더 내려갈 수 있습니다.
- 한계: 데이터의 시간 단위를 초로 보았고, 변수나 모델은 새로 고르지 않았습니다. 팀원(분석 담당)과 확인이 필요합니다.

### 7. 말할 수 있는 것과 조심할 것

| 말할 수 있음 | 조심 |
|---|---|
| 시간을 섞어 평가하면 성능이 부풀려진다 | "센서로 이상을 탐지한다" → 센서만으로는 안 됐음 |
| 공정 변수만으로는 미래 제거율 예측이 어려웠다 | "불량을 잡는다" → 통계적으로 평소와 다른 웨이퍼일 뿐 |
| 이상은 연달아 나타난다 (직전 정상 10% vs 직전 이상 57%, Train) | "70%를 연마 전에 잡는다" → 6번의 가정이 붙음 |
| 첫 번째 이상은 잡기 어렵다 | "모델이 훨씬 낫다" → EWMA와 차이가 작고 조건에 따라 뒤집힘 |

### 8. 이번에 확인하지 못한 것

- `PHM-Data-Challenge-master.zip`(17MB)은 커넥터의 10MB 제한 때문에 받지 못했습니다. 노트북은 CSV만 쓰므로 재실행에는 영향이 없지만, CSV가 원본과 같은지는 대조하지 않았습니다.
- 라이브러리 버전은 팀의 Colab과 같지 않을 수 있습니다.

---

## 부록 B. `scripts/run_nb.py` — 팀 노트북 다시 실행

```python
"""usage: run_nb.py notebook.ipynb datadir rundir outjson"""
import sys, os, json, io, re, contextlib, traceback, warnings
warnings.filterwarnings("ignore")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd, numpy as np
nb_path, data_dir, run_dir, out = sys.argv[1:5]
os.chdir(run_dir)
_read = pd.read_csv
def read_csv(p, *a, **k):
    if isinstance(p, str) and not os.path.isabs(p):
        p = os.path.join(data_dir, p)
    return _read(p, *a, **k)
pd.read_csv = read_csv
pd.set_option("display.width", 200)
plt.show = lambda *a, **k: plt.close("all")
def display(*objs):
    for o in objs:
        o = getattr(o, "data", o)   # Styler -> DataFrame
        print(o.to_string() if hasattr(o, "to_string") else repr(o))
ns = {"display": display, "__name__": "__main__"}
FIX = {"roc_auc_score": "from sklearn.metrics import roc_auc_score", "dup": "dup = drop",
       "np": "import numpy as np", "pd": "import pandas as pd", "plt": "import matplotlib.pyplot as plt"}
nb = json.load(open(nb_path, encoding="utf-8"))
res = []
for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "code": continue
    src = "".join(c["source"])
    src = "\n".join(l for l in src.split("\n")
                    if not re.match(r"\s*(from google\.colab|drive\.mount|os\.chdir|[!%])", l))
    saved = ""
    for o in c.get("outputs", []):
        if o.get("output_type") == "stream": saved += "".join(o.get("text", ""))
        elif "data" in o: saved += "".join(o["data"].get("text/plain", "")) + "\n"
    fixes, err = [], None
    for attempt in range(4):
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                exec(compile(src, f"cell{i}", "exec"), ns)
            err = None
            break
        except NameError as e:
            err = str(e); name = e.name
            if name in FIX:
                exec(FIX[name], ns); fixes.append(f"{err} -> {FIX[name]}")
                continue
            break
        except Exception as e:
            err = f"{type(e).__name__}: {e}"; break
    res.append({"cell": i, "fixes": fixes, "error": err, "new": buf.getvalue(), "saved": saved})
    plt.close("all")
json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False)
print(os.path.basename(nb_path), "code cells", len(res), "| errors", sum(bool(r["error"]) for r in res), "| needed fixes", sum(bool(r["fixes"]) for r in res))
for r in res:
    if r["error"] or r["fixes"]: print("  cell", r["cell"], r["fixes"], r["error"] or "")
```

## 부록 C. `scripts/timing.py` — 직전 측정값 가정 확인 (Claude 작성, 팀 코드 아님)

```python
import sys, pickle, pandas as pd, numpy as np
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, mean_absolute_error as mae
d, pkl = sys.argv[1], sys.argv[2]
X = pd.concat([pd.read_csv(f"{d}/cmp_{s}_X.csv.gz") for s in ["train","val","test"]], ignore_index=True)
pc = [c for c in X.columns if c.endswith("PRESSURE")]
act = X[(X[pc] != 0).any(axis=1)].groupby(["WAFER_ID","STAGE"]).TIMESTAMP.agg(P0="min", P1="max").reset_index()
a = pickle.load(open(pkl,"rb"))["allw"]  # written by our own re-run
a = a.merge(act, on=["WAFER_ID","STAGE"], how="left").sort_values("START_TIME").reset_index(drop=True)
a["END"] = a.START_TIME + a.DURATION
a["P0"] = a.P0.fillna(a.START_TIME); a["P1"] = a.P1.fillna(a.END)
g = a.groupby("MODE").AVG_REMOVAL_RATE
r = lambda q: g.transform(lambda s: s.shift(1).rolling(200, min_periods=50).quantile(q))
a["LO"], a["HI"], a["MED"] = r(.05), r(.95), r(.5)
rr = a.AVG_REMOVAL_RATE
a["ANOMALY"] = np.where(a.LO.isna(), np.nan, ((rr < a.LO) | (rr > a.HI)).astype(float))
a["DEV"] = rr - a.MED

def build(start, end):
    z = a.copy()
    cols = ["DEV_lag1","DEV_mean3","ANOM_lag1","ANOM_cnt5","RR_mean3","EW"]
    for c in cols: z[c] = np.nan
    for m, gi in z.groupby("MODE"):
        ids = gi.index.to_numpy(); S = gi[start].to_numpy(); E = gi[end].to_numpy()
        dev = gi.DEV.to_numpy(); an = np.nan_to_num(gi.ANOMALY.to_numpy()); v = gi.AVG_REMOVAL_RATE.to_numpy()
        for k, i in enumerate(ids):
            av = np.arange(k) if start is None else np.flatnonzero(E[:k] <= S[k])
            if len(av) == 0: continue
            z.at[i,"DEV_lag1"] = dev[av[-1]]
            if len(av) >= 3: z.at[i,"DEV_mean3"] = dev[av[-3:]].mean(); z.at[i,"RR_mean3"] = v[av[-3:]].mean()
            z.at[i,"ANOM_lag1"] = an[av[-1]]
            if len(av) >= 5: z.at[i,"ANOM_cnt5"] = an[av[-5:]].sum()
            past = pd.Series(dev[av][~np.isnan(dev[av])])
            if len(past): z.at[i,"EW"] = past.ewm(alpha=.2, adjust=False).mean().iloc[-1]
    return z

class AsIs:  # team method: every earlier-started wafer is assumed measured
    pass
def build_team():
    z = a.copy(); b = z.ANOMALY.fillna(0); gm = z.groupby("MODE")
    z["DEV_lag1"] = gm.DEV.shift(1); z["DEV_mean3"] = gm.DEV.transform(lambda s: s.shift(1).rolling(3).mean())
    z["RR_mean3"] = gm.AVG_REMOVAL_RATE.transform(lambda s: s.shift(1).rolling(3).mean())
    z["ANOM_lag1"] = b.groupby(z.MODE).shift(1); z["ANOM_cnt5"] = b.groupby(z.MODE).transform(lambda s: s.shift(1).rolling(5).sum())
    z["EW"] = gm.DEV.transform(lambda s: s.shift(1).ewm(alpha=.2, adjust=False).mean())
    return z

FA = ["DEV_lag1","DEV_mean3","ANOM_lag1","ANOM_cnt5"]
def cost(y, al): return int(10*((~al)&(y==1)).sum() + (al&(y==0)).sum())
def evaluate(z, tag):
    dc = z.dropna(subset=FA+["ANOMALY"]); tr, va, te = [dc[dc.SPLIT==s] for s in ["train","val","test"]]
    yv, yt = va.ANOMALY.values, te.ANOMALY.values
    def pick(sv, st, grid):
        t = grid[int(np.argmin([cost(yv, sv>=t) for t in grid]))]
        al = st >= t; tp = (al&(yt==1)).sum()
        return t, tp/(yt==1).sum(), tp/al.sum(), al.mean(), cost(yt, al)
    m = LogisticRegression(class_weight="balanced", max_iter=1000).fit(tr[FA], tr.ANOMALY)
    pv, pt = m.predict_proba(va[FA])[:,1], m.predict_proba(te[FA])[:,1]
    t, rec, pre, rate, c = pick(pv, pt, np.arange(.05,.96,.01))
    print(f"\n## {tag}  (n train/val/test {len(tr)}/{len(va)}/{len(te)})")
    print(f"Logistic AUC val {roc_auc_score(yv,pv):.3f} test {roc_auc_score(yt,pt):.3f} | th {t:.2f} recall {rec:.1%} precision {pre:.1%} alarm {rate:.1%} cost {c}")
    sd = z.loc[z.SPLIT=="train","DEV"].std()
    ev, et = [np.nan_to_num(np.abs(x.EW.values/sd)) for x in (va,te)]
    k, rec, pre, rate, c = pick(ev, et, np.arange(.05,3.0,.01))
    print(f"EWMA     AUC test {roc_auc_score(yt,et):.3f} | recall {rec:.1%} precision {pre:.1%} alarm {rate:.1%} cost {c}")
    al = te.ANOM_lag1.values >= .5
    print(f"rule     recall {(al&(yt==1)).sum()/(yt==1).sum():.1%} cost {cost(yt,al)}")
    dd = z.dropna(subset=["MED","DEV_lag1","DEV_mean3"]); C = ["MED","DEV_lag1","DEV_mean3"]
    lr = LinearRegression().fit(dd[dd.SPLIT=="train"][C], dd[dd.SPLIT=="train"].DEV); x = dd[dd.SPLIT=="test"]
    print(f"RR test MAE: LR {mae(x.AVG_REMOVAL_RATE, x.MED+lr.predict(x[C])):.3f} | mean of last 3 {mae(x.AVG_REMOVAL_RATE, x.RR_mean3):.3f} | MED only {mae(x.AVG_REMOVAL_RATE, x.MED):.3f}")

for nm,(s,e) in {"record": ("START_TIME","END"), "pressure-on": ("P0","P1")}.items():
    prevE = a.groupby("MODE")[e].shift(1); ok = prevE.notna()
    ov = (a[s] < prevE)[ok]
    print(f"overlap with previous same-MODE wafer ({nm}): all {ov.mean():.1%}  test {ov[a.SPLIT[ok]=='test'].mean():.1%}")
evaluate(build_team(), "team assumption (reproduction)")
evaluate(build("START_TIME","END"), "only wafers whose record ended before this one started")
evaluate(build("P0","P1"), "only wafers whose pressure-on ended before this one's began")
```
