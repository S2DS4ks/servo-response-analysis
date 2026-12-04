# Servo Time and Frequency Response

[简体中文](README_CN.md)

**Technical stack** · MATLAB, spreadsheet ingestion, FFT

## Project Overview

Bench response analysis using recorded input and output channels.

## System Architecture

```mermaid
flowchart LR
    A["Input and encoder captures"]
    B["Steady-state window"]
    C["Amplitude and phase estimators"]
    D["Response plots"]
    A --> B --> C --> D
```


## Mathematical Modeling

$$
A_{dB}=20\log_{10}(A_y/A_u),\qquad \Delta\phi=-2\pi f\Delta t
$$

The expression shows output-relative phase for a lag. `main.m` reports signed time delay as `360 f Δt` in degrees.

## Algorithms and Implementation

Steady-state windows feed peak-to-peak ratios and zero-crossing phase estimates. A second script estimates amplitude from RMS and phase from a Hann-windowed FFT.

## Experimental or Simulation Results

Historical DAT captures, spreadsheets and plots are bench records. Sampling settings, zero-frequency handling and column conversion limit the interpretation of bandwidth.

Both estimators processed the 4.0 and 4.5 Hz channels. The zero-frequency channels yielded Inf/NaN. The scripts use different sheets and phase conventions.

## Repository Structure

This public edition includes bilingual technical notes and a system diagram. The setup section describes the historical engineering environment and entry points.

## Installation and Usage

MATLAB with spreadsheet reading and signal-processing functions. Place the matching frequency sheets beside main.m/main2.m for a local replay.

## References and Attribution

main.m and the 4–4.5 Hz workbook, main2.m and its FFT workbook, bench capture files.

Course collection, recorded data, figures and team attribution require clearance.

Redistribution of source artifacts is subject to their respective owners' permission.
