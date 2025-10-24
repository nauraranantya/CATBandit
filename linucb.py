from __future__ import annotations
import json, math, time, pathlib
from dataclasses import dataclass, field
from typing import Dict, List, Tuple
import numpy as np

@dataclass
class LinUCBConfig:
    alpha: float = 0.7            # exploration weight
    d: int = None                 # feature dimension (set at init)
    arms: List[str] = field(default_factory=list)  # item IDs as arms
    checkpoint_path: str = "checkpoints/linucb_state.json"

class LinUCB:
    """
    Disjoint LinUCB:
      For each arm a: A_a = I_d, b_a = 0_d
      theta_a = A_a^{-1} b_a
      p_a(x) = theta_a^T x + alpha * sqrt( x^T A_a^{-1} x )
    """
    def __init__(self, config: LinUCBConfig):
        self.cfg = config
        assert self.cfg.d is not None, "Feature dimension (d) must be set"
        I = np.eye(self.cfg.d)
        self.A: Dict[str, np.ndarray] = {arm: I.copy() for arm in self.cfg.arms}
        self.b: Dict[str, np.ndarray] = {arm: np.zeros((self.cfg.d,)) for arm in self.cfg.arms}

    # ---------- selection ----------
    def score_arm(self, arm: str, x: np.ndarray) -> float:
        x = x.reshape(-1)  # ensure (d,)
        A_inv = np.linalg.inv(self.A[arm])
        theta = A_inv @ self.b[arm]
        mean = float(theta @ x)
        bonus = self.cfg.alpha * math.sqrt(float(x.T @ A_inv @ x))
        return mean + bonus

    def select(self, contexts: Dict[str, np.ndarray], candidate_arms: List[str] = None) -> Tuple[str, Dict[str, float]]:
        arms = candidate_arms if candidate_arms is not None else self.cfg.arms
        scores = {arm: self.score_arm(arm, contexts[arm]) for arm in arms}
        chosen = max(scores, key=scores.get)
        return chosen, scores

    # ---------- update ----------
    def update(self, arm: str, x: np.ndarray, reward: float):
        x = x.reshape(-1)  # ensure (d,)
        self.A[arm] += np.outer(x, x)
        self.b[arm] += reward * x

    # ---------- persistence ----------
    def save(self, path: str = None):
        p = pathlib.Path(path or self.cfg.checkpoint_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        state = {
            "alpha": self.cfg.alpha,
            "d": self.cfg.d,
            "arms": self.cfg.arms,
            "A": {k: v.tolist() for k, v in self.A.items()},
            "b": {k: v.tolist() for k, v in self.b.items()},
            "ts": time.time(),
        }
        p.write_text(json.dumps(state))

    @classmethod
    def load(cls, path: str) -> "LinUCB":
        p = pathlib.Path(path)
        data = json.loads(p.read_text())
        cfg = LinUCBConfig(alpha=data["alpha"], d=data["d"], arms=data["arms"], checkpoint_path=str(p))
        obj = cls(cfg)
        obj.A = {k: np.array(v, dtype=float) for k, v in data["A"].items()}
        obj.b = {k: np.array(v, dtype=float) for k, v in data["b"].items()}
        return obj