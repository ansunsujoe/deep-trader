# SPDX-License-Identifier: MIT
# Copyright (c) 2025 Ansun Sujoe

"""Geometric Brownian Motion (GBM) for simulating stock data."""

import random
from math import exp, sqrt
import numpy as np


def percent_change(
    initial: float, final: float, *, as_decimal: bool = False
) -> float:
    """Gets the percent change between two numbers.

    Args:
        initial: The starting number.
        final: The end number.
        as_decimal: Whether to express as a decimal or percentage.

    Returns:
        The percent change value.
    """
    decimal_change = (final - initial) / initial
    if as_decimal:
        return decimal_change
    return decimal_change * 100.0


class GBM:
    def __init__(
        self, initial_value: float, final_value: float | None = None
    ) -> None:
        """Geometric Brownian Motion model for simulating stock movement.

        Args:
            initial_value: The starting value.
            final_value: The value that the motion should approach at the end.
        """
        self.initial = initial_value
        self.current = initial_value
        if final_value is None:
            self.mu = random.random() * 0.1 - 0.05
        else:
            self.mu = percent_change(
                initial_value, final_value, as_decimal=True
            )
        self.sigma = 0.001

    def simulate(self, n_samples: int) -> np.ndarray:
        """Creates a sequence over a number of samples.

        Args:
            n_samples: The number of points in the motion.

        Returns:
            An array of points representing stock prices.
        """
        values = np.zeros(20)
        for i in range(n_samples):
            self.current *= exp(
                (self.mu - 0.5 * self.sigma**2) * (1.0 / n_samples)
                + self.sigma
                * sqrt(1.0 / n_samples)
                * random.gauss(mu=0, sigma=1)
            )
            values[i] = self.current
        return values
