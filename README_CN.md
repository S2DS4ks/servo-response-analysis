# 舵机时域与频率响应

[English](README.md)

**技术栈** · MATLAB, spreadsheet ingestion, FFT

## 项目简介

基于台架输入、输出记录分析舵机响应。

## 系统架构

```mermaid
flowchart LR
    A["Input and encoder captures"]
    B["Steady-state window"]
    C["Amplitude and phase estimators"]
    D["Response plots"]
    A --> B --> C --> D
```


## 数学模型

$$
A_{dB}=20\log_{10}(A_y/A_u),\qquad \Delta\phi=-2\pi f\Delta t
$$

公式给出输出相对输入的滞后相位。`main.m` 直接输出 `360 f Δt`，单位为度。

## 算法与实现

稳态片段用于峰峰值比和过零相位估计。另一脚本使用 RMS 幅值比与 Hann 窗 FFT 相位。

## 实验或仿真结果

DAT、表格和历史图来自台架记录。采样设置、零频通道和字段转换会影响带宽判读。

两种脚本均处理了 4.0 和 4.5 Hz 通道。零频通道返回 Inf/NaN。两脚本使用不同表格与相位约定。

## 仓库结构

公开版本提供双语技术说明和架构图。下方运行说明对应历史工程环境与入口。

## 环境与用法

需要 MATLAB 表格读取与信号处理函数。将对应频域表格与 main.m、main2.m 放在同一工作目录。

## 证据来源与署名

main.m 与对应工作簿、main2.m 与 FFT 工作簿、台架采集文件。

课程资料、采集数据、曲线与团队署名需确认。

原始资产的再分发须获得相应权利人的许可。
