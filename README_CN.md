# 舵机时域与频率响应

[English](README.md)

基于台架输入、输出记录分析舵机响应。

**技术栈** · MATLAB, spreadsheet ingestion, FFT

## 系统架构

```mermaid
flowchart LR
    A["Input and encoder captures"]
    B["Steady-state window"]
    C["Amplitude and phase estimators"]
    D["Response plots"]
    A --> B --> C --> D
```

## 频响估计量

时域方法在舍弃瞬态后匹配正向过零点。频域方法使用 Hann 窗，并按输入信号选取频点。相位可用输出相对输入的有符号相位或正向延迟表示，引用时须注明约定。

$$
\widehat A=\frac{\operatorname{RMS}(y)}{\operatorname{RMS}(u)},\quad \widehat\phi=\arg(Y_k U_k^*)
$$

## 历史结果与验证边界

两套历史脚本均在 MATLAB R2024a 处理了 4.0 和 4.5 Hz 通道。直流通道产生 Inf/NaN。两套输入来自不同工作表，结果无法直接配对或推断宽频带截止点。

## 运行方式

**公开参考实现（本轮整理）**

Python 3.8+ 标准库。运行 `python examples/harmonic_response.py`。合成 4 Hz 输入的恢复幅值比为 0.800000、相位为 −30.0004°。入口显式拒绝直流激励。

公开参考使用通用参数或合成输入，历史结果来自各自原工程。

![本轮合成示例](figures/synthetic-harmonic-response.png)

## 证据与来源

来源：输入输出采集通道及两套频响分析脚本。
