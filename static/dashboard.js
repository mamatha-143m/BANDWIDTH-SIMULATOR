let chart;
let rrData = [];
let prData = [];

function fetchData() {
    fetch("/simulate")
    .then(res => res.json())
    .then(data => {
        document.getElementById("users").innerText = data.users;
        document.getElementById("traffic").innerText = data.traffic;
        document.getElementById("status").innerText = data.status;

        document.getElementById("rr").innerText = data.round_robin;
        document.getElementById("pr").innerText = data.priority_bw;

        document.getElementById("latency").innerText = data.latency;
        document.getElementById("loss").innerText = data.packet_loss;

        rrData.push(data.round_robin);
        prData.push(data.priority_bw);

        updateChart();
    });
}

function updateChart() {
    const ctx = document.getElementById("chart");

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels: rrData.map((_, i) => i),
            datasets: [
                {
                    label: "Round Robin",
                    data: rrData
                },
                {
                    label: "Priority",
                    data: prData
                }
            ]
        }
    });
}

setInterval(fetchData, 2000);