# linucb.py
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
    Disjoint LinUCB with some bookkeeping for response times and entropy values.
    """
    def __init__(self, config: LinUCBConfig):
        self.cfg = config
        assert self.cfg.d is not None, "Feature dimension (d) must be set"
        I = np.eye(self.cfg.d)
        self.A: Dict[str, np.ndarray] = {arm: I.copy() for arm in self.cfg.arms}
        self.b: Dict[str, np.ndarray] = {arm: np.zeros((self.cfg.d,)) for arm in self.cfg.arms}
        self.response_times: List[float] = []
        self.recent_performance: List[float] = []
        self.streak: int = 0
        self.entropy_values: List[float] = []

    # ---------- selection ----------
    def score_arm(self, arm: str, x: np.ndarray) -> float:
        x = x.reshape(-1)
        if arm not in self.A:
            # initialize arm with identity/b vector if missing
            self.A[arm] = np.eye(self.cfg.d)
            self.b[arm] = np.zeros((self.cfg.d,))
        A_inv = np.linalg.inv(self.A[arm])
        theta = A_inv @ self.b[arm]
        mean = float(theta @ x)
        bonus = self.cfg.alpha * math.sqrt(float(x.T @ A_inv @ x))
        return mean + bonus

    def select(self, contexts: Dict[str, np.ndarray], candidate_arms: List[str] = None) -> Tuple[str, Dict[str, float]]:
        arms = candidate_arms if candidate_arms is not None else list(contexts.keys())
        # ensure all arms are present in A/b with correct dim
        for arm in arms:
            if arm not in self.A:
                self.A[arm] = np.eye(self.cfg.d)
                self.b[arm] = np.zeros((self.cfg.d,))
        scores = {}
        for arm in arms:
            try:
                scores[arm] = self.score_arm(arm, contexts[arm])
            except Exception as e:
                # if context vector has different size, adjust/truncate/pad
                x = contexts[arm]
                if x.shape[0] != self.cfg.d:
                    new_x = np.zeros((self.cfg.d,))
                    new_x[:min(len(x), self.cfg.d)] = x[:min(len(x), self.cfg.d)]
                    contexts[arm] = new_x
                scores[arm] = self.score_arm(arm, contexts[arm])

        # softmax over scores to compute entropy
        score_vals = np.array(list(scores.values()), dtype=float)
        max_score = np.max(score_vals)
        exp_scores = np.exp(score_vals - max_score)
        probs = exp_scores / (np.sum(exp_scores) + 1e-12)
        entropy = float(-np.sum(probs * np.log(probs + 1e-12)))
        entropy_weight = 0.1
        adjusted_scores = {arm: score + entropy_weight * entropy for arm, score in scores.items()}
        chosen = max(adjusted_scores, key=adjusted_scores.get)

        # store entropy history
        self.entropy_values.append(entropy)
        return chosen, {"scores": scores, "entropy": entropy, "probs": probs.tolist()}

    # ---------- update ----------
    def update(self, arm: str, x: np.ndarray, reward: float,
                response_time: float = None, entropy_reduction: float = None):
        """
        Update LinUCB parameters after receiving feedback.
        Automatically corrects dimension mismatches between x and A[arm].
        """
        x = x.reshape(-1)
        effective_reward = reward

        # integrate entropy reward
        if entropy_reduction is not None:
            alpha_entropy = 0.5
            effective_reward = (1 - alpha_entropy) * reward + alpha_entropy * entropy_reduction

        # adjust for response speed
        if response_time is not None and response_time > 0:
            speed_factor = max(0.5, min(1.5, 1.2 - 0.05 * np.log1p(response_time)))
            effective_reward *= speed_factor
            self.response_times.append(response_time)

        # ensure arm exists
        if arm not in self.A:
            self.A[arm] = np.eye(self.cfg.d)
            self.b[arm] = np.zeros((self.cfg.d,))
            print(f"[LinUCB] New arm registered: {arm}")

        # if dimension mismatch, reinitialize arm to correct dimension
        if self.A[arm].shape[0] != len(x):
            print(f"[LinUCB] Arm {arm} dimension mismatch: A={self.A[arm].shape[0]}, x={len(x)} → reinitializing")
            self.A[arm] = np.eye(len(x))
            self.b[arm] = np.zeros((len(x),))
            self.cfg.d = len(x)

        # now safe to update
        self.A[arm] += np.outer(x, x)
        self.b[arm] += effective_reward * x

        # keep short performance memory
        self.recent_performance.append(effective_reward)
        if len(self.recent_performance) > 5:
            self.recent_performance = self.recent_performance[-5:]

        # track streaks
        if reward >= 0.9:
            self.streak += 1
        else:
            self.streak = 0

    # ---------- helpers ----------
    def get_avg_response_time(self):
        if not self.response_times:
            return None
        return float(np.mean(self.response_times))

    def get_performance_trend(self):
        if len(self.recent_performance) < 2:
            return 0.0
        return float(self.recent_performance[-1] - self.recent_performance[0])

    def get_entropy_trend(self):
        if len(self.entropy_values) < 2:
            return 0.0
        return float(self.entropy_values[-1] - self.entropy_values[0])

    # ---------- persistence ----------
    def save(self, path: str = None):
        p = pathlib.Path(path or self.cfg.checkpoint_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        state = {
            "alpha": self.cfg.alpha,
            "d": self.cfg.d,
            "arms": list(self.A.keys()),
            "A": {k: v.tolist() for k, v in self.A.items()},
            "b": {k: v.tolist() for k, v in self.b.items()},
            "ts": time.time(),
        }
        p.write_text(json.dumps(state))

    @classmethod
    def load(cls, path: str) -> "LinUCB":
        p = pathlib.Path(path)
        data = json.loads(p.read_text())
        cfg = LinUCBConfig(alpha=data.get("alpha", 0.7), d=data["d"], arms=data.get("arms", []), checkpoint_path=str(p))
        obj = cls(cfg)
        obj.A = {k: np.array(v, dtype=float) for k, v in data.get("A", {}).items()}
        obj.b = {k: np.array(v, dtype=float) for k, v in data.get("b", {}).items()}
        return obj

    # small ability/sem helpers used by evaluator
    def estimate_mean(self, mu_current: float, reward: float):
        # Learning rate scales with difficulty — harder questions give stronger updates.
        # This models IRT-like adaptive learning: correct answers on harder items (reward < 0.5)
        # produce more significant ability gains than easy items.
        learning_rate = 0.15 if reward < 0.5 else 0.25
        adjustment = (reward - mu_current) * learning_rate
        new_mu = mu_current + adjustment
        return float(new_mu)

    def estimate_sem(self, var_current: float, n_answers: int = 0):
        """
        Adaptive SEM estimation:
        Starts high (~sqrt(var)) and decays gradually with more responses.
        Slower decay to ensure tests reach more questions before threshold.
        """
        base_sem = float(np.sqrt(max(var_current, 1e-6)))  # initial SEM (≈0.45 if var=0.2)
        if n_answers <= 0:
            return base_sem

        # variance in recent performance as additional uncertainty
        perf_var = float(np.var(self.recent_performance)) if len(self.recent_performance) > 1 else 0.25
        effective_var = max(var_current, 1e-6) * (1.0 + 0.5 * perf_var)

        # gradual confidence gain with slower decay
        decay_factor = math.sqrt(n_answers * 0.5 + 1.0)
        sem = np.sqrt(effective_var) / decay_factor

        # enforce realistic bounds (0.10 ≤ SEM ≤ base_sem)
        return float(min(base_sem, max(sem, 0.10)))