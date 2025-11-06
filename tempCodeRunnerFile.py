from flask import Flask, render_template, request, redirect, url_for, session
import pandas as pd
import os, datetime
from linucb import LinUCB, LinUCBConfig
from scripts.run_linucb_demo import Student, compute_reward, logistic

# Flask setup
app = Flask(__name__)
app.secret_key = "supersecret"  # replace with env var in real deployment

# Load items (for now, only Math)
ITEMS_PATH = "data/items_math.csv"
items = pd.read_csv(ITEMS_PATH)
ID_COL = "No_Butir_Soal"
FEATURE_COLS = ["difficulty", "discrimination"]

ALPHA = 0.7
MAX_ITEMS = 20
SEM_THRESHOLD = 0.30
LOG_DIR = "logs"

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/start")
def start():
    # Reset session
    session.clear()
    arms = items[ID_COL].tolist()
    cfg = LinUCBConfig(alpha=ALPHA, d=len(FEATURE_COLS), arms=arms)
    bandit = LinUCB(cfg)

    # Store bandit + student in session
    session["arms"] = arms
    session["bandit_state"] = {"A": {k: v.tolist() for k, v in bandit.A.items()},
                               "b": {k: v.tolist() for k, v in bandit.b.items()}}
    session["student"] = {"ability": 0.0, "sem": 1.0}
    session["log"] = []
    session["step"] = 0
    return redirect(url_for("next_question"))

@app.route("/question", methods=["GET", "POST"])
def next_question():
    if request.method == "POST":
        # Handle student response
        chosen_arm = request.form["item_id"]
        choice = request.form["choice"]

        # Reconstruct student
        ability = session["student"]["ability"]
        sem = session["student"]["sem"]
        student = Student(ability_est=ability, sem=sem)

        # Rebuild bandit
        cfg = LinUCBConfig(alpha=ALPHA, d=len(FEATURE_COLS), arms=session["arms"])
        bandit = LinUCB(cfg)
        for arm in bandit.A:
            bandit.A[arm] = pd.DataFrame(session["bandit_state"]["A"][arm]).values
            bandit.b[arm] = pd.Series(session["bandit_state"]["b"][arm]).values

        # Find chosen item
        chosen_item = items[items[ID_COL] == chosen_arm].iloc[0]
        x_t = chosen_item[FEATURE_COLS].values.astype(float)

        # Simulate correctness (TODO: replace with real checking)
        a = float(chosen_item["discrimination"])
        b = float(chosen_item["difficulty"])
        p_correct = logistic(a * (student.ability_est - b))
        correct = (choice == "correct")  # placeholder, replace with real logic

        # Reward & update
        reward, posterior = compute_reward(student, chosen_item, correct)
        bandit.update(chosen_arm, x_t, reward)
        student.bayes_update(chosen_item, correct, posterior)

        # Log step
        log_entry = {
            "step": session["step"] + 1,
            "item_id": chosen_arm,
            "correct": int(correct),
            "reward": reward,
            "ability": student.ability_est,
            "sem": student.sem,
            "p_correct": p_correct
        }
        session["log"].append(log_entry)

        # Update session state
        session["student"] = {"ability": student.ability_est, "sem": student.sem}
        session["bandit_state"] = {"A": {k: v.tolist() for k, v in bandit.A.items()},
                                   "b": {k: v.tolist() for k, v in bandit.b.items()}}
        session["step"] += 1

        # Stop criteria
        if student.sem < SEM_THRESHOLD or session["step"] >= MAX_ITEMS:
            return redirect(url_for("finish"))

    # Pick next item
    step = session["step"]
    arms = session["arms"]
    cfg = LinUCBConfig(alpha=ALPHA, d=len(FEATURE_COLS), arms=arms)
    bandit = LinUCB(cfg)
    for arm in bandit.A:
        bandit.A[arm] = pd.DataFrame(session["bandit_state"]["A"][arm]).values
        bandit.b[arm] = pd.Series(session["bandit_state"]["b"][arm]).values

    contexts = {arm: items[FEATURE_COLS].iloc[i].values.astype(float)
                for i, arm in enumerate(arms)}
    chosen_arm, _ = bandit.select(contexts)
    chosen_item = items[items[ID_COL] == chosen_arm].iloc[0]

    return render_template("question.html",
                           step=step + 1,
                           item_id=chosen_arm,
                           question=f"Dummy text for {chosen_arm}",  # TODO: real text col
                           choices=["A", "B", "C", "D"])

@app.route("/finish")
def finish():
    os.makedirs(LOG_DIR, exist_ok=True)
    date_str = datetime.date.today().strftime("%Y-%m-%d")
    log_file = os.path.join(LOG_DIR, f"session_{date_str}.csv")
    pd.DataFrame(session["log"]).to_csv(log_file, index=False)
    return render_template("finish.html", n_items=len(session["log"]),
                           ability=session["student"]["ability"],
                           sem=session["student"]["sem"])