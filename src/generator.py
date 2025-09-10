import argparse, os, random, time
from datetime import datetime, timedelta
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(__file__))            
DATA_DIR = os.path.join(ROOT, "data")
DATA_PATH = os.path.join(DATA_DIR, "sample_stream.csv")

def generate(seconds=300, live=False):
    os.makedirs(DATA_DIR, exist_ok=True)  
    cols = ["timestamp","line_speed","temp","vibration","parts_in","parts_out","scrap_flag"]
    if not os.path.exists(DATA_PATH):
        pd.DataFrame(columns=cols).to_csv(DATA_PATH, index=False)

    t0 = datetime.utcnow()
    parts_in = parts_out = 0
    rows = []
    for i in range(seconds):
        ts = t0 + timedelta(seconds=i)
        line_speed = max(0.0, random.gauss(30,2))
        temp = random.gauss(55,3)
        vibration = max(0.1, random.gauss(3,0.5))

        # occasional pause
        if random.random() < 0.02:
            line_speed = 0.0

        # part flow
        parts_in += 1 if random.random() < 0.7 else 0
        scrap = 0
        if random.random() < 0.65 and line_speed > 0:
            if random.random() < 0.05:
                scrap = 1
            else:
                parts_out += 1

        row = [ts.isoformat(), line_speed, temp, vibration, parts_in, parts_out, scrap]
        if live:
            pd.DataFrame([row], columns=cols).to_csv(DATA_PATH, mode="a", header=False, index=False)
            time.sleep(1)
        else:
            rows.append(row)

    if not live and rows:
        pd.DataFrame(rows, columns=cols).to_csv(DATA_PATH, index=False)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=int, default=300)
    ap.add_argument("--live", action="store_true")
    args = ap.parse_args()
    generate(args.seconds, args.live)



