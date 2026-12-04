DATA_PATH = "data/kpi_data.csv"
CLUSTER_PATH = "data/cluster.txt"

TIME_COLUMN = "COLLECTTIME"
NODE_COLUMN = "NODE_ID"
CELL_COLUMN = "CELL_NAME"

COUNTERS = ["call_attempts", "call_success", "call_drops", "traffic_erl"]

METRICS = {
    "Call_Success_Rate": "call_success / call_attempts * 100",
    "Call_Drop_Rate": "call_drops / call_success * 100",
    "Traffic": "traffic_erl",
}

METRICS_NAMES = list(METRICS.keys())

BOLLINGER_WINDOW = 7
BOLLINGER_STD = 2
