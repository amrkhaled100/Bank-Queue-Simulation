
import matplotlib.pyplot as plt
import pandas as pd
import os



def display_comparison(metrics_list):
    """
    Display performance comparison between scenarios.
    """

    comparison_df = pd.DataFrame(metrics_list)

    comparison_df = comparison_df.set_index(
        "num_servers"
    )

    comparison_df.index.name = "Number of Servers"

    print("\n========== PERFORMANCE COMPARISON ==========")
    print(comparison_df.round(2).to_string())



def plot_average_waiting_time(metrics_list):
    """
    Plot average waiting time for each scenario.
    """

    servers = [
        item["num_servers"] for item in metrics_list
    ]

    waiting_times = [
        item["average_waiting_time"] for item in metrics_list
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(servers, waiting_times)

    plt.title("Average Waiting Time Comparison")
    plt.xlabel("Number of Servers")
    plt.ylabel("Average Waiting Time (Minutes)")

    plt.xticks(servers)
    plt.grid(axis="y", alpha=0.3)

    plt.savefig("charts/average_waiting_time.png")
    plt.show()


def plot_server_utilization(metrics_list):
    """
    Plot server utilization for each scenario.
    """

    servers = [
        item["num_servers"] for item in metrics_list
    ]

    utilization = [
        item["server_utilization"] * 100
        for item in metrics_list
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(servers, utilization)

    plt.title("Server Utilization Comparison")
    plt.xlabel("Number of Servers")
    plt.ylabel("Server Utilization (%)")

    plt.xticks(servers)
    plt.grid(axis="y", alpha=0.3)

    plt.savefig("charts/server_utilization.png")
    plt.show()

def plot_probability_of_waiting(metrics_list):
    """
    Plot the probability of customers waiting
    for each server scenario.
    """

    servers = [
        item["num_servers"] for item in metrics_list
    ]

    probabilities = [
        item["probability_of_waiting"] * 100
        for item in metrics_list
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(servers, probabilities)

    plt.title("Probability of Waiting Comparison")
    plt.xlabel("Number of Servers")
    plt.ylabel("Customers Who Waited (%)")

    plt.xticks(servers)
    plt.ylim(0, 100)
    plt.grid(axis="y", alpha=0.3)

    plt.savefig(
        "charts/probability_of_waiting.png",
        bbox_inches="tight"
    )

    plt.show()
