"""Estimate output-relative phase and RMS gain from generated steady-state signals."""
import cmath
import math


def rms(samples):
    return math.sqrt(sum(value * value for value in samples) / len(samples))


def frequency_component(samples, frequency, sample_rate):
    count = len(samples)
    return sum(
        sample * (0.5 - 0.5 * math.cos(2 * math.pi * index / (count - 1)))
        * cmath.exp(-2j * math.pi * frequency * index / sample_rate)
        for index, sample in enumerate(samples)
    )


def response(command, output, frequency, sample_rate):
    if len(command) != len(output) or len(command) < 4:
        raise ValueError("Expected equally sized input and output with at least four samples.")
    if not 0 < frequency < sample_rate / 2:
        raise ValueError("Phase estimation requires excitation between DC and Nyquist.")
    reference = frequency_component(command, frequency, sample_rate)
    observed = frequency_component(output, frequency, sample_rate)
    if min(abs(reference), abs(observed)) < 1e-12:
        raise ValueError("Excitation and response must have nonzero harmonic amplitudes.")
    return rms(output) / rms(command), math.degrees(cmath.phase(observed * reference.conjugate()))


def main():
    sample_rate = 200
    frequency = 4
    angles = [2 * math.pi * frequency * n / sample_rate for n in range(400)]
    command = [math.sin(angle) for angle in angles]
    output = [0.8 * math.sin(angle - math.pi / 6) for angle in angles]
    gain, phase = response(command, output, frequency, sample_rate)
    assert math.isclose(gain, 0.8, abs_tol=1e-10)
    assert math.isclose(phase, -30.0, abs_tol=0.02)
    print(f"simulated_gain={gain:.6f} output_relative_phase_deg={phase:.4f}")


if __name__ == "__main__":
    main()

