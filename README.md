# Gaesin Frontier - Smart Factory Automation System

이동형 매니퓰레이터(TurtleBot3 + OpenManipulator)와 고정형 매니퓰레이터(MiRobot), 컨베이어 벨트를 ROS 2로 통합하여 주문 접수부터 충진·포장·배송까지 자동으로 수행하는 스마트 팩토리 공정 시스템입니다.

## 1. Project Overview

- **과제명:** 이동형, 고정형 매니퓰레이터를 활용한 자동화 공장 시스템 기획 및 개발
- **교과:** 충북대학교 2026학년도 1학기 개신프론티어 Ⅰ (지식탐구형)
- **팀명:** Double Click (지능로봇공학과 4인)
- **목적:** 멀티 로봇 협업 기반 주문형 자동화 공정 데모 구축
- **개발 언어:** C++, Python
- **주요 기술:** ROS 2 Humble, OpenCV, YOLOv5, LeRobot(ACT 모방학습), FastAPI, Docker, Arduino, Raspberry Pi
- **하드웨어:** TurtleBot3 기반 4WD + OpenManipulator, MiRobot, 컨베이어 벨트, Astra 3D 카메라
- **실행 환경:** Ubuntu 22.04, ROS 2 Humble, Jetson / Raspberry Pi
- **개발 기간:** 2026년 3월 - 6월 (4개월)

## 2. Key Features

- **Order & Control Server**
  - 앱 인벤터 기반 주문 앱과 FastAPI 서버 HTTP 연동 (색상·수량 주문, START / E-STOP)
  - 상태 머신 기반 공정 제어: 컨베이어 이동 → 로봇팔 충진 → 포장 → 터틀봇 배송
  - WebSocket 기반 공정·로봇 상태 모니터링 웹페이지, Docker 기반 서버 실행
- **Mobile Manipulator**
  - Astra 3D 카메라와 YOLO 기반 물체 인식, 근거리 인식 한계를 보완한 Hybrid Depth Perception
  - 로봇 전체 TF 체인 구성, IBVS·CSRT 기반 물체 추적
  - 물체 인식 시 정지 후 파지·운반, 매니퓰레이터 트레젝토리 최적화
- **Marker-based Navigation**
  - C++ ROS 2 ArUco 마커 검출 노드 (마커 ID, 중심 좌표, 화면 중심 대비 오차 발행)
  - 오차 기반 회전·전진·정지 판단 및 `/cmd_vel` 주행 제어
- **Fixed Manipulator & Conveyor**
  - MiRobot ROS 2 구동, YOLOv5 기반 객체 좌표 추출 및 Pick & Place
  - LeRobot ACT 모방학습 기반 OpenManipulator 작업 정책 학습
  - 스텝모터·모터드라이버·Arduino 컨베이어 제어, Raspberry Pi ROS 2 Serial Bridge

## 3. Team

| 구분 | 이름 | 담당 분야 | 주요 구현 | GitHub |
|:---:|:---:|---|---|---|
| 팀장 | 권택주 | 총괄 / 시스템 통합, 이동형 매니퓰레이터 | 시스템 아키텍처 설계, 이동형 플랫폼 제작, 3D 카메라·Hybrid Depth 인식, TF 구성, 파지·트레젝토리 최적화, 로봇 상태 서버, YOLO 탑재 | [KweonTJ](https://github.com/KweonTJ) |
| 팀원 | 김사림 | 모방학습 / 컨베이어 / 서버 통합 | LeRobot ACT 모방학습, 컨베이어 모터 제어 회로, Raspberry Pi–Arduino 통신, 서버 상태 머신 및 MiRobot·GUI 통합 | [kim-salim](https://github.com/kim-salim) |
| 팀원 | 신하나 | 이동 로봇 / 비전 주행 | TurtleBot 플랫폼 구성, C++ ArUco 검출 노드, 마커 기반 주행 제어, 실주행 튜닝, 통합 구조 설계 및 통합 테스트 | [d09bb](https://github.com/d09bb) |
| 팀원 | 김정윤 | 고정형 매니퓰레이터 / 주문 서버 | MiRobot ROS 2 구동, YOLOv5 Pick & Place, 주문 앱·FastAPI 서버, Docker, 모니터링 웹, 전체 파트 통합 시연 | [Jeong-Yun-Kim](https://github.com/Jeong-Yun-Kim) |

## 4. Monthly Progress

### 3월 - 기획 및 플랫폼 구축
- **공통:** 교과 OT, 전체 시스템 구조 논의, 역할 분담 및 학기 개발 계획 수립
- **권택주:** AI 연산·3D 물체 인식을 위한 이동형 플랫폼 설계 변경 및 제작, 플랫폼별 독립 구동과 ROS 2 통합, 3D 카메라 물체 인식 패키지 프로토타입 완성 및 메모리 병목 완화
- **김사림:** 모방학습 이론 학습, OpenManipulator–가상환경 토픽 구성 및 Dynamixel 제어 환경 세팅, 가상환경 한계로 실물 학습 환경으로 전환
- **신하나:** 자율주행·매니퓰레이터 연동을 고려한 TurtleBot 하드웨어 배치, 3D 카메라 패키지 및 ArUco 마커 인식 기초 실험
- **김정윤:** MiRobot ROS 2 구동 패키지 설치 및 RViz 조인트 확인, YOLOv5 학습, 객체 좌표 기반 Pick & Place 및 위치 오차 보정

### 4월 - 기능별 패키지 개발
- **권택주:** Python 패키지의 C++ 전환, 센서 TF2 체인 구성 및 플랫폼 보완(매니퓰레이터 위치, IMU), IBVS·CSRT 기반 추적 패키지, Hybrid Depth 패키지 및 물체 인식 → 정지 → 파지 → 운반 시뮬레이션
- **김사림:** 모방학습 모델 분석, LeRobot 기반 데이터셋 수집·학습 패키지 구성, ACT 모델 학습 정책(episode, epoch) 실험 및 공장 작업 적용
- **신하나:** Python ArUco 검출 코드를 C++ ROS 2 노드로 전환, Astra 카메라 토픽 연동, 마커 ID·중심 좌표·오차 발행, 마커 기반 주행 방향 판단 노드 및 `cmd_vel` 연동
- **김정윤:** 앱·서버 동작 구조도 작성, 앱 인벤터 화면 설계, FastAPI 서버 1·2차 구현, 주문 색상·수량 송수신 및 START / E-STOP 검증

### 5월 - 실기 실험 및 서버 연동
- **권택주:** 실험 환경과 동일한 시뮬레이션에서 20회 반복 파지 실험, 실제 로봇 Hybrid Depth 실험, ROS 2 토픽 기반 로봇 상태 확인 서버 구축, YOLO 학습 모델 탑재, 조인트 각도 문제 해결 및 트레젝토리 최적화 함수 개발
- **김사림:** 스텝모터·모터드라이버 컨베이어 구동 회로 구성(발열 문제 해결), Raspberry Pi Ubuntu·ROS 2 환경 및 Arduino Serial 통신 계층 구성, 서버 토픽·시퀀스 설계, 전체 제어 서버와 MiRobot 통합 착수
- **신하나:** 마커 오차 기반 `/cmd_vel` 선속도·각속도 제어, ArUco·Astra 실행 명령 병합, 실주행 속도 튜닝, 목표 도달 시 정지 조건 보완 및 실험 절차 정리
- **김정윤:** 서버 오류 분석, 고정형 매니퓰레이터·컨베이어 배치 및 간섭 점검, 공정 시나리오 기반 로봇 구동 테스트, Docker 서버 실행, 모니터링 홈페이지 제작

### 6월 - 시스템 통합 및 최종 시연
- **권택주:** Depth·YOLO·트레젝토리 패키지 기반 이동형 매니퓰레이터 통합, 서버 명령 기반 인식 → 접근 → 파지 전체 공정 확인
- **김사림:** 서버 상태 머신과 컨베이어·MiRobot 통합, 모방학습 OpenManipulator 및 주문 GUI 서버 연결로 최종 주문 시스템 통합
- **신하나:** 자동화 공장 기능별 역할 정리 및 통합 구조 설계, 시나리오 기반 통합 테스트 및 통신·배치 문제 확인
- **김정윤:** 서버 기반 컨베이어·로봇팔 제어 연동 및 ROS 2 통신 문제 수정, 앱·서버·이동형/고정형 매니퓰레이터·컨베이어 전체 통합 및 최종 시연

## 5. Source Code

- [`3D_pereception_Based_Mobile_Manipulator-Autonomous_Navigation_System/`](3D_pereception_Based_Mobile_Manipulator-Autonomous_Navigation_System/): 이동형 매니퓰레이터 3D 인식(Hybrid Depth), TF, 매니퓰레이터 제어 및 자율 이동 ROS 2 패키지
- [`ros2-ArUco-detector/`](ros2-ArUco-detector/): Astra 카메라 기반 ArUco 마커 검출 및 TurtleBot 주행 제어 ROS 2 패키지
- [`mirobot_order_server/`](mirobot_order_server/): FastAPI·WebSocket 기반 주문 서버 및 공정 모니터링 대시보드
- [`Smart_Factory-Frontier-project-/`](Smart_Factory-Frontier-project-/): Raspberry Pi ROS 2 Serial Bridge, Arduino 컨베이어 제어, LeRobot 로봇팔 연동

## 6. Development Notes

- Ubuntu 22.04, ROS 2 Humble 환경 기준으로 개발
- TurtleBot3·OpenManipulator, MiRobot, Astra 카메라, Arduino 컨베이어 등 실제 하드웨어 필요
- 각 폴더는 팀원 개인 저장소를 커밋 기록과 함께 통합한 것으로, 세부 실행 방법은 폴더별 README 참고
- 개발 당시의 소스코드로, 최신 라이브러리 환경에서는 일부 코드 수정이 필요할 수 있음
