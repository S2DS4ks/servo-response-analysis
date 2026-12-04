# Servo Time and Frequency Response

[简体中文](README_CN.md)

Bench response analysis using recorded input and output channels.

**Technical stack** · MATLAB, spreadsheet ingestion, FFT

## System architecture

```mermaid
flowchart LR
    A["Input and encoder captures"]
    B["Steady-state window"]
    C["Amplitude and phase estimators"]
    D["Response plots"]
    A --> B --> C --> D
```

## Frequency-response estimators

The time-domain estimator matches positive-going zero crossings after the transient. The frequency-domain path applies a Hann window and uses the input-selected bin. A phase lag can be expressed as signed output-relative phase or a positive delay, so values require an explicit convention.

$$
\widehat A=\frac{\operatorname{RMS}(y)}{\operatorname{RMS}(u)},\quad \widehat\phi=\arg(Y_k U_k^*)
$$

## Existing results and validation boundary

Both historical scripts produced results for 4.0 and 4.5 Hz in MATLAB R2024a. The DC channels yielded Inf/NaN. The measurements came from different run sheets, so the two estimates are not paired comparisons and cannot identify a broadband cutoff.

## How to run

**Public reference implementation (this release)**

Python 3.8+ standard library. Run `python examples/harmonic_response.py`. The generated 4 Hz reference returns gain 0.800000 and phase −30.0004°. The example rejects DC excitation explicitly.

The reference uses generic parameters or synthetic inputs. The archived results were generated from their respective historical projects.

![Synthetic reference example](figures/synthetic-harmonic-response.png)

## Evidence and provenance

Sources: recorded input/output channels and the paired frequency-analysis scripts.
