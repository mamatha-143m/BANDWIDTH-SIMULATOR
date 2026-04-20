from flask import Flask, render_template, jsonify
from model import train_model, predict_bandwidth
from simulator import generate_users, generate_priority, generate_traffic_type

app = Flask(__name__)

model = train_model()

def apply_traffic_weight(bw, traffic):
    if traffic == "video":
        return bw * 1.5
    elif traffic == "gaming":
        return bw * 1.2
    return bw

def round_robin(total_bw, users):
    return total_bw / users

def priority_allocation(base_bw, priority):
    if priority == 3:
        return base_bw * 1.5
    elif priority == 1:
        return base_bw * 0.7
    return base_bw

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/simulate")
def simulate():
    users = generate_users()
    priority = generate_priority()
    traffic = generate_traffic_type()

    predicted_bw = predict_bandwidth(model, users, priority)
    weighted_bw = apply_traffic_weight(predicted_bw, traffic)

    rr_bw = round_robin(weighted_bw, users)
    pr_bw = priority_allocation(weighted_bw, priority)

    latency = round(100 / users, 2)
    packet_loss = round(users * 0.2, 2)

    if users < 15:
        status = "Normal"
    elif users < 30:
        status = "Congested"
    else:
        status = "Critical"

    return jsonify({
        "users": users,
        "priority": priority,
        "traffic": traffic,
        "round_robin": round(rr_bw, 2),
        "priority_bw": round(pr_bw, 2),
        "latency": latency,
        "packet_loss": packet_loss,
        "status": status
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=10000)