# SPDX-License-Identifier: MIT
# Copyright (c) 2025 Ansun Sujoe

"""Stock trader using RL."""

from ray.rllib.env.env_context import EnvContext
from deep_trader.stock_environment import StockEnvironment
from ray.tune.registry import register_env
from ray.rllib.algorithms.ppo import PPOConfig

def env_creator(env_config: EnvContext):
    return StockEnvironment(env_config)

register_env("stock-v0", env_creator)


algorithm = (
    PPOConfig()
    .environment(env="stock-v0", env_config={
        "days": 20,
        "window_size": 10,
        "random_seed": None,
    })
    .framework("torch")
    .resources(num_gpus=0)
    .build()
)

num_iterations = 100
for i in range(num_iterations):
    result = algorithm.train()
    episode_reward_mean = result["env_runners"]["episode_return_mean"]
    print(f"Iteration {i}: Mean Reward: {episode_reward_mean}")