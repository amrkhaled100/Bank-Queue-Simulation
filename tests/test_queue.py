
from arrival import generate_customers
from queue_system import run_queue_simulation


customers = generate_customers(
    customer_count=100,
    arrival_rate=0.2,
    service_rate=0.25,
    seed=42
)


for servers in [1, 2, 3]:

    results = run_queue_simulation(
        customers,
        servers
    )

    print(f"\n{'=' * 40}")
    print(f"Simulation with {servers} Server(s)")
    print("=" * 40)

    print(results.head(5).round(2))

    print(
        "\nTotal Customers:",
        len(results)
    )

    print(
        "Average Waiting Time:",
        round(results["waiting_time"].mean(), 2)
    )
