# Smart Factory Frontier Project

개신프론티어 스마트 팩토리 프로젝트입니다.

이 프로젝트는 ROS 2, Raspberry Pi, Arduino, 컨베이어 시스템, LeRobot 기반 로봇팔 제어를 통합하여 스마트 팩토리 형태의 자동화 공정을 구현하는 것을 목표로 합니다.

## 1. Project Overview

본 프로젝트의 전체 구조는 다음과 같습니다.

```text
[Tablet / Web UI]
        ↕ Web/API
[Server / Factory Orchestrator]
        ↕ ROS 2
[Laptop - LeRobot Inference]
        ↕ ROS 2
[Raspberry Pi - ROS2 Serial Bridge]
        ↕ USB Serial
[Arduino - Conveyor Controller]
        ↕
[Conveyor Motor / IR Sensors]
