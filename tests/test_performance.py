
from arrival import generate_customers
from queue_system import run_queue_simulation
from performance import calculate_performance

customers = generate_customers(
    customer_count=100,
    arrival_rate=0.2,
    service_rate=0.25,
    seed=42
)

for servers in [1, 2, 3]:

    results = run_queue_simulation(customers, servers)

    metrics = calculate_performance(results, servers)

    print(f"\n{'=' * 40}")
    print(f"Performance with {servers} Server(s)")
    print("=" * 40)

    for metric, value in metrics.items():
        print(f"{metric}: {value:.2f}" if isinstance(value, float)
              else f"{metric}: {value}")
