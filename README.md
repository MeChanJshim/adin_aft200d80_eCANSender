# eCAN Sender Python

TCP/IP 기반 eCAN 장치와 통신하여 CAN 데이터를 송신/수신하고, 통신 로그를 CSV로 저장하며, 저장된 로그를 시각화하는 Python 프로젝트입니다.

기존 ROS2 기반 C++ 코드를 **ROS 없이 사용할 수 있는 Python 코드**로 정리한 버전이며, 주요 설정값은 `config.py`에서 쉽게 수정할 수 있습니다.

---

## 폴더 구조

```bash
.
├── can_sender.py
├── config.py
├── logs
├── plot_logs.py
├── plots
└── requirements.txt
```

---

## 주요 기능

- TCP/IP 기반 eCAN 장치 연결
- CAN 프레임 1회 송신
- 지정 주기로 CAN 데이터 수신
- CAN ID별 sampling period 계산
- 송수신 로그 CSV 저장
- 저장된 로그 시각화

---

## 파일별 역할

### `config.py`

프로젝트의 주요 설정값을 관리하는 파일입니다.

수정 가능한 대표 항목은 다음과 같습니다.

- TCP/IP 연결 정보
  - `TCP_IP`
  - `TCP_PORT`
  - `BUF_SIZE`
  - `SOCKET_TIMEOUT_SEC`
- 루프 설정
  - `LOOP_FREQUENCY_HZ`
  - `PRINT_RX`
  - `PRINT_TX`
  - `AUTO_SEND_ON_START`
- CAN 송신 설정
  - `CAN_ID`
  - `CAN_DATA`
  - `DEFAULT_SENDBUF`
- 로그 저장 설정
  - `SAVE_LOG`
  - `LOG_DIR`
  - `TX_LOG_FILENAME`
  - `RX_LOG_FILENAME`
- 플롯 설정
  - `PLOT_SHOW`
  - `PLOT_SAVE`
  - `PLOT_DIR`

실행 전에 먼저 이 파일에서 통신 IP/포트, 송신할 CAN ID 및 데이터, 로그 저장 여부 등을 설정합니다.

---

### `can_sender.py`

실제 TCP 연결 및 CAN 데이터 송수신을 수행하는 메인 실행 파일입니다.

주요 기능:

- eCAN 장치에 TCP 연결
- 시작 시 CAN 패킷 1회 송신
- 이후 지정된 주기로 수신 루프 실행
- 수신 데이터 출력
- CAN ID별 sampling period 계산
- 송신/수신 로그를 CSV로 저장

가장 먼저 실행하는 파일입니다.

---

### `plot_logs.py`

`logs/` 폴더에 저장된 CSV 로그를 불러와 시각화하는 파일입니다.

주요 기능:

- 송신 로그(`tx_log.csv`) 플롯
- 수신 로그(`rx_log.csv`) 플롯
- CAN ID 변화 확인
- 수신 sampling period 확인
- 송수신 데이터 값 변화 시각화

통신이 끝난 뒤, 저장된 로그를 분석할 때 사용합니다.

---

### `requirements.txt`

가상환경에서 필요한 Python 패키지를 한 번에 설치하기 위한 파일입니다.

현재 프로젝트에서 사용하는 외부 의존성은 다음과 같습니다.

- `pandas`
- `matplotlib`

설치 명령:

```bash
pip install -r requirements.txt
```

---

### `logs/`

송수신 로그가 CSV 형식으로 저장되는 폴더입니다.

예상 저장 파일:

- `tx_log.csv`
- `rx_log.csv`

`config.py`에서 `SAVE_LOG = True`로 설정되어 있어야 로그가 저장됩니다.

---

### `plots/`

플롯 이미지를 저장하는 폴더입니다.

`config.py`에서 `PLOT_SAVE = True`로 설정한 경우, `plot_logs.py` 실행 시 생성된 그래프가 이 폴더에 저장됩니다.

---

## 실행 전 준비

### 1. Python 설치 확인

Ubuntu/WSL 기준으로 Python 3가 설치되어 있어야 합니다.

```bash
python3 --version
```

---

### 2. 가상환경 생성

프로젝트 폴더에서 아래 명령을 실행합니다.

```bash
python3 -m venv .venv
```

그러면 `.venv` 폴더가 생성됩니다.

---

### 3. 가상환경 활성화

Ubuntu/WSL 기준:

```bash
source .venv/bin/activate
```

가상환경이 활성화되면 터미널 앞부분에 `(.venv)`가 표시됩니다.

비활성화할 때는 아래 명령을 사용합니다.

```bash
deactivate
```

---

## 의존성 설치

가상환경을 활성화한 뒤 아래 명령으로 필요한 패키지를 한 번에 설치합니다.

```bash
pip install -r requirements.txt
```

설치 후 사용 가능한 주요 패키지:

- pandas
- matplotlib

설치된 패키지 확인:

```bash
pip list
```

---

## 실행 순서

이 프로젝트는 아래 순서로 사용하는 것을 권장합니다.

### Step 1. `config.py` 설정

가장 먼저 `config.py`를 열어서 통신 및 로그 옵션을 설정합니다.

예시:

```python
TCP_IP = "192.168.0.44"
TCP_PORT = 4001
LOOP_FREQUENCY_HZ = 2000.0

CAN_ID = 1
CAN_DATA = [3, 1, 0, 0, 0, 0, 0]

SAVE_LOG = True
PRINT_RX = True
PRINT_TX = True
AUTO_SEND_ON_START = True
```

설정 항목 설명:

- `TCP_IP`, `TCP_PORT`: eCAN 장치 주소
- `LOOP_FREQUENCY_HZ`: 수신 루프 주기
- `CAN_ID`, `CAN_DATA`: 시작 시 송신할 CAN 프레임
- `SAVE_LOG`: 송수신 로그 저장 여부
- `PRINT_RX`, `PRINT_TX`: 터미널 출력 여부
- `AUTO_SEND_ON_START`: 실행 직후 자동 송신 여부

---

### Step 2. `can_sender.py` 실행

실제 통신을 시작합니다.

```bash
python3 can_sender.py
```

동작 순서:

1. TCP 서버 연결
2. 시작 시 CAN 패킷 송신
3. 지정 주기로 수신 반복
4. 수신 데이터 출력
5. 로그 저장

중지하려면 `Ctrl + C`를 누르면 됩니다.

---

### Step 3. 로그 확인

`SAVE_LOG = True`인 경우 `logs/` 폴더에 CSV가 생성됩니다.

예:

- `logs/tx_log.csv`
- `logs/rx_log.csv`

---

### Step 4. `plot_logs.py` 실행

저장된 로그를 시각화합니다.

```bash
python3 plot_logs.py
```

동작 내용:

- TX CAN ID 그래프 표시
- TX 데이터 바이트 그래프 표시
- RX sampling period 그래프 표시
- RX 데이터 바이트 그래프 표시

---

## 로그 파일 설명

### `tx_log.csv`

송신 로그 파일입니다.

컬럼:

- `timestamp`
- `can_id`
- `d0 ~ d6`

즉, 송신 시각과 송신한 CAN ID 및 7개 데이터 바이트가 저장됩니다.

---

### `rx_log.csv`

수신 로그 파일입니다.

컬럼:

- `timestamp`
- `can_id`
- `sampling_period_ms`
- `d0 ~ d5`

즉, 수신 시각, 수신된 CAN ID, 같은 ID 기준 수신 주기(ms), 그리고 수신 데이터 6개가 저장됩니다.

---

## 센서 설정 참고

### CAN Line Wiring

- Gray_dot: GND
- Orange_dot: VCC
- Pink_dot: CAN_Low
- Yellow_dot: CAN_High

### Gravity Compensation

- `Python G_Comp_Matrix.py`로 추정한 값을 보고 설정합니다.
- `TOOL_MASS` 에 질량 `[kg]`
- `TOOL_COG` 에 FT frame 기준 CoM `[m]`를 채워 넣습니다.

예시:

```cpp
static double TOOL_MASS = 1.234;
YMatrix TOOL_COG =
{
    { 0.015 },  // r_x
    { 0.002 },  // r_y
    { 0.120 }   // r_z
};
```

- `GRAVITY_COMPENSATION_MODE` 를 `1`로 둡니다.

---

## CAN ID 변경 방법

센서 CAN ID를 변경할 때는 아래 순서로 진행합니다.

1. `MeChanJshim` Git에서 `NRS_FT_AQ`를 다운로드합니다.
2. 그 안의 `CAN_sender`를 사용합니다.
3. 실행 후 현재 CAN ID(DEC)를 입력합니다.
4. 첫 번째 데이터에 `1`(DEC)을 입력합니다.
5. 두 번째 데이터에 변경할 ID(DEC)를 입력합니다.
6. 나머지 데이터는 모두 `0`을 입력하고 전송합니다.

예시:

- 현재 CAN ID 입력
- Data[0] = `1`
- Data[1] = `바꿀 ID`
- Data[2] ~ Data[6] = `0`

이후 변경된 ID로 다시 접근하여 아래 명령을 보내면 데이터가 정상적으로 출력됩니다.

- 첫 번째 데이터 = `3`
- 두 번째 데이터 = `1`

즉, 예시 송신 데이터는 다음과 같습니다.

```text
ID: <변경된 ID>
DATA: 3, 1, 0, 0, 0, 0, 0
```

---

## CAN Sampling Frequency 변경 방법

실제로는 sampling **frequency**가 아니라 sampling **time**을 설정하는 방식입니다.

- Data field `[1]` 값을 `0x05`로 설정
- Data field `[2]`, `[3]`에 sampling time 값을 설정

예시:

- `Data field [2]: 0x03`, `Data field [3]: 0xE8`
  - Ts = 1 ms
  - 1000 Hz
  - 현재 Python 프로그램에서는 DEC 입력이므로 `3, 232`

- `Data field [2]: 0x07`, `Data field [3]: 0xD0`
  - Ts = 2 ms
  - 500 Hz
  - 현재 Python 프로그램에서는 DEC 입력이므로 `7, 208`

예시 송신 형태:

```text
DATA[0] = 5
DATA[1] = 3
DATA[2] = 232
...
```

또는

```text
DATA[0] = 5
DATA[1] = 7
DATA[2] = 208
...
```

주의:

- 여기서 설정하는 것은 sampling **frequency**가 아니라 sampling **time**입니다.
- 문서 메모 기준 단위는 `nano-second`로 적혀 있으므로 장비 문서와 함께 다시 확인하는 것이 좋습니다.
- 주파수 설정을 바꾼 뒤에는 센서 선을 한 번 뺐다가 다시 연결하는 것이 권장됩니다.

---

## 공장 초기화 방법

공장 초기화는 아래 순서로 진행합니다.

### 1. 초기화 명령 전송

- ID: `FF` (16진)
- Data: `FF, 0, 0, 0, 0, 0, 0`

즉:

```text
ID: 255
DATA: 255, 0, 0, 0, 0, 0, 0
```

### 2. 이후 데이터 출력용 명령 전송

초기화 후 아래 명령을 보내야 값이 다시 출력됩니다.

- ID: `102` (16진), `258` (10진)  
  - 터미널에서는 `258` 입력
- DATA: `3, 1, 0, 0, 0, 0, 0`

즉:

```text
ID: 258
DATA: 3, 1, 0, 0, 0, 0, 0
```

---

## 자주 수정하는 설정

### 자동 송신 대신 직접 입력하고 싶을 때

`config.py`에서 아래 값을 변경합니다.

```python
AUTO_SEND_ON_START = False
```

그러면 실행 시 CAN ID와 데이터를 직접 입력할 수 있습니다.

---

### 로그를 저장하지 않고 테스트만 하고 싶을 때

```python
SAVE_LOG = False
```

---

### 플롯 창만 띄우고 이미지 저장은 하지 않을 때

```python
PLOT_SHOW = True
PLOT_SAVE = False
```

---

### 플롯 이미지만 저장하고 창은 띄우지 않을 때

```python
PLOT_SHOW = False
PLOT_SAVE = True
```

---

## 빠른 시작

아래 순서대로 실행하면 됩니다.

### 1. 프로젝트 폴더로 이동

```bash
cd ~/adin_aft200d80_eCANSender
```

### 2. 가상환경 생성

```bash
python3 -m venv .venv
```

### 3. 가상환경 활성화

```bash
source .venv/bin/activate
```

### 4. 의존성 설치

```bash
pip install -r requirements.txt
```

### 5. 설정 수정

```bash
nano config.py
```

### 6. 통신 실행

```bash
python3 can_sender.py
```

### 7. 로그 플롯

```bash
python3 plot_logs.py
```

---

## 예시 작업 흐름

1. `config.py`에서 IP, 포트, CAN ID, CAN DATA 설정
2. `SAVE_LOG = True`로 설정
3. `python3 can_sender.py` 실행
4. 데이터 수신 후 `Ctrl + C`로 종료
5. `logs/` 폴더에 생성된 CSV 확인
6. `python3 plot_logs.py` 실행
7. 그래프로 sampling period 및 데이터 변화 확인

---

## 주의사항

### 1. 버퍼 크기

현재 프로젝트는 원본 코드 기준으로 `BUF_SIZE = 14`를 사용합니다.

장치 프로토콜이 실제로 16바이트를 요구하는 경우 `config.py`에서 아래 값을 수정해야 합니다.

```python
BUF_SIZE = 16
```

이 경우 수신 데이터의 인덱스 구조도 함께 점검해야 합니다.

---

### 2. CAN 데이터 범위

`CAN_DATA`의 각 값은 `0 ~ 255` 범위의 정수여야 합니다.

예:

```python
CAN_DATA = [3, 1, 0, 0, 0, 0, 0]
```

---

### 3. 연결 오류

장치가 연결되지 않았거나 IP/포트가 다르면 TCP 연결에 실패할 수 있습니다.

이 경우 아래를 확인합니다.

- 장치 전원 상태
- PC와 장치의 네트워크 연결 상태
- `TCP_IP` 주소
- `TCP_PORT` 번호
- 방화벽 설정

---

## 향후 확장 가능 기능

현재 버전은 기본 송수신 및 로그/플롯 기능에 집중되어 있습니다. 이후 아래 기능을 추가할 수 있습니다.

- 주기적 송신 모드
- 다중 CAN ID 송신
- 실시간 플롯
- 연결 끊김 시 자동 재접속
- 로그 파일명에 날짜/시간 자동 추가
- 수신 데이터별 개별 그래프 옵션

---

## 문의/수정 포인트

실제 장비 프로토콜에 따라 아래 항목은 조정이 필요할 수 있습니다.

- `BUF_SIZE`
- 수신 패킷 내 CAN ID 위치
- 수신 데이터 바이트 위치
- 시작 시 송신 패킷 구조

장비 사양서와 실제 수신 프레임 형식에 맞추어 `config.py`와 `can_sender.py`를 조정하면 됩니다.