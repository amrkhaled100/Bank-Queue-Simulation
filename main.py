
import os

from arrival import generate_customers
from queue_system import run_queue_simulation
from performance import calculate_performance


from visualization import (
    display_comparison,
    plot_average_waiting_time,
    plot_server_utilization,
    plot_probability_of_waiting
)


# Project settings
CUSTOMER_COUNT = 100
ARRIVAL_RATE = 0.2
SERVICE_RATE = 0.25
RANDOM_SEED = 42

os.makedirs("results", exist_ok=True)
os.makedirs("charts", exist_ok=True)


def generate_data():
    """
    Generate customer data once.
    The same data will be used in all scenarios.
    """
    return generate_customers(
        customer_count=CUSTOMER_COUNT,
        arrival_rate=ARRIVAL_RATE,
        service_rate=SERVICE_RATE,
        seed=RANDOM_SEED
    )


def run_single_scenario(customers, num_servers):
    """
    Run simulation for a selected number of servers.
    """

    results = run_queue_simulation(
        customers,
        num_servers
    )

    metrics = calculate_performance(
        results,
        num_servers
    )

    print(f"\n===== Simulation: {num_servers} Server(s) =====")

    print(results.head(10).round(2).to_string(index=False))

    print("\n===== Performance Metrics =====")

    for metric, value in metrics.items():
        if isinstance(value, float):
            print(f"{metric}: {value:.2f}")
        else:
            print(f"{metric}: {value}")

    results.to_csv(
        f"results/results_{num_servers}_servers.csv",
        index=False
    )

    print("\nResults saved successfully.")

    return results, metrics


def compare_all_scenarios(customers):
    """
    Compare simulations using 1, 2, and 3 servers.
    """

    metrics_list = []

    for num_servers in [1, 2, 3]:

        _, metrics = run_single_scenario(
            customers,
            num_servers
        )

        metrics["num_servers"] = num_servers

        metrics_list.append(metrics)


    display_comparison(metrics_list)


    plot_average_waiting_time(metrics_list)

    plot_server_utilization(metrics_list)

    plot_probability_of_waiting(metrics_list)

    import pandas as pd

    comparison_df = pd.DataFrame(metrics_list)

    comparison_df.to_csv(
        "results/performance_comparison.csv",
        index=False
    )

    print("\nComparison saved successfully.")


def main():
    """
    Main CLI menu.
    """

    customers = generate_data()

    while True:

        print("\n" + "=" * 45)
        print("       BANK QUEUE MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Run simulation with 1 server")
        print("2. Run simulation with 2 servers")
        print("3. Run simulation with 3 servers")
        print("4. Compare all scenarios")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            run_single_scenario(customers, 1)

        elif choice == "2":
            run_single_scenario(customers, 2)

        elif choice == "3":
            run_single_scenario(customers, 3)

        elif choice == "4":
            compare_all_scenarios(customers)

        elif choice == "5":
            print("\nThank you for using Bank Queue Management System!")
            break

        else:
            print("\nInvalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
