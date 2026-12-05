
from arrival import generate_customers
from queue_system import run_queue_simulation
from performance import calculate_performance

from visualization import (
    display_comparison,
    plot_average_waiting_time,
    plot_server_utilization
)

import os

os.makedirs("charts", exist_ok=True)

customers = generate_customers(
    customer_count=100,
    arrival_rate=0.2,
    service_rate=0.25,
    seed=42
)

metrics_list = []

for servers in [1, 2, 3]:

    results = run_queue_simulation(customers, servers)

    metrics = calculate_performance(results, servers)

    metrics["num_servers"] = servers

    metrics_list.append(metrics)


display_comparison(metrics_list)

plot_average_waiting_time(metrics_list)

plot_server_utilization(metrics_list)
