# SPDX-License-Identifier: MIT
# Copyright (c) 2025 Ansun Sujoe

"""Stock trading environment."""

import gymnasium as gym
from typing import Any, TypedDict
from enum import Enum
import numpy as np
from ray.rllib.env import EnvContext
from deep_trader.gbm import GBM
import math

INITIAL_STOCK_PRICE = 10


class StockActions(Enum):
    """Enumeration for the different actions the RL model can take."""

    BUY = 0
    HOLD = 1
    SELL = 2
    SELL_ALL = 3


class StockEnvironmentConfig(TypedDict, total=False):
    """Environment configuration."""

    days: int
    window_size: int
    random_seed: int | None


class StockEnvironment(gym.Env):
    def __init__(self, config: EnvContext[StockEnvironmentConfig]) -> None:
        """Initializes a stock trading environment for RL.

        Args:
            config: Parameters for the environment.
        """
        # Read environment configuration.
        cfg: StockEnvironmentConfig = config
        self._days = int(cfg.get("days"))
        self._window_size = int(cfg.get("window_size"))
        self.rng = np.random.default_rng(cfg.get("random_seed", None))

        # Set up observation and action spaces.
        self.observation_space = gym.spaces.Box(
            low=0.0,
            high=INITIAL_STOCK_PRICE * 20.0,
            shape=(self._window_size + 2,),
            dtype=np.float32,
        )
        self.action_space = gym.spaces.Dict(
            {
                "action": gym.spaces.Discrete(len(StockActions)),
                "fraction": gym.spaces.Box(
                    low=0.0, high=1.0, shape=(1,), dtype=float
                ),
            }
        )

        # Other variables to manage the environment.
        self._initialize_variables()

    def reset(
        self, seed: int | None = None, options: dict[str, Any] | None = None
    ) -> tuple[np.ndarray, dict[str, Any]]:
        """Resets the environment.

        Args:
            seed: Allows for replication of experiments if used.
            options: Other configurations for the reset.

        Returns:
            Observations and infos.
        """
        # Return (reset) observation and info dict.
        stock_simulator = GBM(
            initial_value=INITIAL_STOCK_PRICE,
            final_value=INITIAL_STOCK_PRICE * (1 + self.rng.random() - 0.2),
        )
        self._prices = stock_simulator.simulate(n_samples=self._days)
        self._initialize_variables()
        return self._get_observations(), {}

    def step(
        self, action: dict[str, Any]
    ) -> tuple[np.ndarray, float, bool, bool, dict[str, Any]]:
        """Executes one timestep within the environment.

        Args:
            action: The action dict provided by the agent for this time-step.

        Returns:
            - observations: A dictionary observation representing the agent's
            new state after the action is applied.
            - reward: Profits generated in the portfolio after a sell.
            - done: Whether the episode has terminated. This is true when the
            simulation reaches the end of available data (number of days).
            - info: Extra diagnostic information useful for analysis/metrics.
        """
        # Get actions.
        stock_action = StockActions(action["action"])
        fraction = float(action["fraction"][0])

        # Execute actions.
        total_reward = 0.0
        if stock_action == StockActions.BUY:
            self.buy(fraction=fraction)
        elif stock_action == StockActions.SELL:
            total_reward += self.sell(fraction=fraction)
        elif stock_action == StockActions.SELL_ALL:
            total_reward += self.sell(fraction=1.0)

        # Termination condition - sell everything you have.
        done = self._price_idx == self._days - 1
        if done:
            total_reward += self.sell(fraction=1.0)

        self._price_idx += 1
        return self._get_observations(), total_reward, done, False, {}

    def buy(self, fraction: float) -> None:
        """Buys stocks with a fraction of the buying power.

        Args:
            fraction: The section of the buying power to use.
        """
        cash_to_use = self._cash * fraction
        cur_price = self._prices[self._price_idx]
        n_shares = int(cash_to_use / cur_price)
        self._n_shares += n_shares
        self._cash -= self._n_shares * cur_price
        for _ in range(n_shares):
            self._buys.append(cur_price)


    def sell(self, fraction: float) -> float:
        """Sells a fraction of shares in the portfolio.

        Args:
            fraction: A fraction of the current shares to sell.
                Only whole shares will be sold.

        Returns:
            The profit generated for selling shares.
        """
        n_shares_to_sell = math.ceil(self._n_shares * fraction)
        self._n_shares -= n_shares_to_sell
        proceeds = n_shares_to_sell * self._prices[self._price_idx]
        cost_basis = sum(self._buys[-n_shares_to_sell:])
        self._cash += proceeds
        self._buys = self._buys[:-n_shares_to_sell]
        return proceeds - cost_basis

    def _initialize_variables(self) -> None:
        """Resets variables that facilitate the stock trading process."""
        self._price_idx = 0
        self._n_shares = 0
        self._cash = INITIAL_STOCK_PRICE * 10.0
        self._buys = []

    def _get_price_time_window(self) -> np.ndarray:
        """Gets the current time window of stock prices.

        Returns:
            The price history.
        """
        n_valid_entries = min(self._price_idx, self._window_size)
        window = np.zeros(self._window_size, dtype=np.float32)
        window[:n_valid_entries] = self._prices[
            self._price_idx - n_valid_entries : self._price_idx
        ]
        return window[::-1]

    def _get_observations(self) -> dict[str, np.ndarray]:
        """Gets the current observations for RL.

        Returns:
            A dictionary of observation values.
        """
        observations_array = np.zeros(
            shape=(self._window_size + 2,), dtype=np.float32
        )
        observations_array[:-2] = self._get_price_time_window()
        observations_array[-2] = int(self._n_shares)
        observations_array[-1] = self._cash
        return observations_array
