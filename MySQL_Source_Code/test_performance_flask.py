
import urllib.request
import json
import statistics

url = "http://127.0.0.1:5001/login"

for mode in ["vulnerable", "protected"]:
    payload = json.dumps({
        "mode": mode,
        "username": "user1",
        "password": "TestLogin2026!"
    }).encode()

    def run_request():
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json"}
        )

        with urllib.request.urlopen(req) as res:
            return json.loads(res.read())["response_time_ms"]

    # 3 warm-up runs (discarded)
    for _ in range(3):
        run_request()

    # 20 recorded benchmark runs
    times = [run_request() for _ in range(20)]

    print(f"=== {mode.upper()} MODE ===")
    print("Runs (ms):", times)
    print(
        f"Average: {statistics.mean(times):.2f} ms | "
        f"Minimum: {min(times):.2f} ms | "
        f"Maximum: {max(times):.2f} ms | "
        f"Std Dev: {statistics.stdev(times):.2f} ms\n"
    )
