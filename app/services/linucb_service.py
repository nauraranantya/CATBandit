# app/services/linucb_service.py
import pathlib
from linucb import LinUCB, LinUCBConfig
from app.core.config import ALPHA, D  # if available
from app.core.database import SessionLocal
from app.models.models import Item

CHECKPOINT_PATH = "checkpoints/linucb_state.json"

def get_linucb(db=None, alpha=None, d=None):
    """
    Return a LinUCB instance. If checkpoint exists, load it; otherwise initialize with current items.
    """
    db = db or SessionLocal()
    alpha = alpha if alpha is not None else (ALPHA if 'ALPHA' in globals() else 0.7)
    d = d if d is not None else (D if 'D' in globals() else 4)
    arms = [str(i.id) for i in db.query(Item).all()]
    cfg = LinUCBConfig(alpha=float(alpha), d=int(d), arms=arms, checkpoint_path=CHECKPOINT_PATH)
    if pathlib.Path(CHECKPOINT_PATH).exists():
        try:
            return LinUCB.load(CHECKPOINT_PATH)
        except Exception:
            pass
    return LinUCB(cfg)

def update_linucb(lin: LinUCB, arm: str, x, reward: float, response_time: float = None, entropy_reduction: float = None):
    """
    Thin wrapper to update a given LinUCB instance and persist it.
    """
    lin.update(arm, x, reward, response_time=response_time, entropy_reduction=entropy_reduction)
    try:
        lin.save(lin.cfg.checkpoint_path)
    except Exception as e:
        print("[linucb_service] Save failed:", e)
    return lin