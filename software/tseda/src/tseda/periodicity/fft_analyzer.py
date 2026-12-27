"""Frequency-domain analysis helpers based on Lomb-Scargle periodograms."""

import numpy as np
from scipy.signal import lombscargle
import matplotlib.pyplot as plt
from pandas import DataFrame, Series
from scipy.signal import find_peaks


class FFT_Analyzer:
    """Analyze periodic structure in a series using Lomb-Scargle power spectra."""

    def __init__(self, series: Series, fmin: float = 0.1, fmax: float = 2.0, num_freqs: int = 1000) -> None:
        """Initialize analyzer state and centered signal representation.

        Args:
            series: Input numeric signal.
            fmin: Minimum search frequency (cycles per sample).
            fmax: Maximum search frequency (cycles per sample).
            num_freqs: Number of discrete frequencies in the scan.
        """
        self._df: DataFrame = series.to_frame().reset_index()
        self._df.columns = ["date", "signal"]
        self._df["t"] = range(1, len(self._df) + 1)
        self.fmin: float = fmin
        self.fmax: float = fmax
        self.num_freqs: int = num_freqs
        self._df["signal_centered"] = self._df["signal"] - np.mean(self._df["signal"])
        self.freqs: np.ndarray | None = None
        self.power: np.ndarray | None = None
        self.periods: np.ndarray | None = None
        self.best_period: float | None = None
    
    def periodogram(self) -> tuple[np.ndarray, np.ndarray, float]:
        """Compute Lomb-Scargle periodogram and best period estimate.

        Returns:
            Tuple of (period grid, power spectrum, best period).
        """
        # Lomb-Scargle angular frequencies are cycles per sample; do not add
        # an extra 2*pi factor when constructing the search grid.
        self.freqs = np.linspace(self.fmin, self.fmax, self.num_freqs)
        self.power = lombscargle(self._df["t"], self._df["signal_centered"], 2*np.pi*self.freqs, normalize=True)
        self.periods = 1.0 / self.freqs
        
        best_idx = np.argmax(self.power)
        self.best_period = self.periods[best_idx]
        return self.periods, self.power, self.best_period

    def find_periods(self, max_periods: int = 8, min_separation: float = 0.10) -> list[tuple[float, float]]:
        """Return ranked local period peaks while preserving periodogram behavior."""
        if self.periods is None or self.power is None:
            self.periodogram()

        peak_indices, _ = find_peaks(np.asarray(self.power))
        ranked_indices = sorted(peak_indices, key=lambda index: (-float(self.power[index]), index))
        ranked: list[tuple[float, float]] = []
        for index in ranked_indices:
            period = float(self.periods[index])
            if any(abs(period - existing) / max(period, existing) <= min_separation for existing, _ in ranked):
                continue
            ranked.append((period, float(self.power[index])))
            if len(ranked) >= max(1, int(max_periods)):
                break
        return ranked
    
    def plot(self) -> None:
        """Render the periodogram plot using matplotlib.

        Returns:
            ``None``. Displays the active matplotlib figure.
        """
        if self.periods is None or self.power is None:
            self.periodogram()
        
        plt.figure(figsize=(8, 4))
        plt.plot(self.periods, self.power)
        plt.xlabel('Period')
        plt.ylabel('Normalized Power')
        plt.title('Lomb-Scargle Periodogram (SciPy)')
        plt.grid(True)
        plt.show()

 