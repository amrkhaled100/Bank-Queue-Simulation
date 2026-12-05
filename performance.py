
def calculate_performance(results_df, num_servers):
    """
    Calculate performance metrics for the bank queue.
    """

    total_customers = len(results_df)

    if total_customers == 0:
        raise ValueError("Results DataFrame cannot be empty.")


    average_waiting_time = results_df["waiting_time"].mean()


    waiting_customers = results_df[
        results_df["waiting_time"] > 0
    ]

    number_of_waiting_customers = len(waiting_customers)


    probability_of_waiting = (
        number_of_waiting_customers / total_customers
    )

    if number_of_waiting_customers > 0:
        average_waiting_time_for_waiters = (
            waiting_customers["waiting_time"].mean()
        )
    else:
        average_waiting_time_for_waiters = 0


    average_time_in_system = (
        results_df["time_in_system"].mean()
    )


    total_simulation_time = (
        results_df["service_end_time"].max()
    )


    total_service_time = results_df["service_time"].sum()

    server_utilization = (
        total_service_time /
        (num_servers * total_simulation_time)
    )

    return {
        "total_customers": total_customers,
        "average_waiting_time": average_waiting_time,
        "probability_of_waiting": probability_of_waiting,
        "average_waiting_time_for_waiters": average_waiting_time_for_waiters,
        "average_time_in_system": average_time_in_system,
        "total_simulation_time": total_simulation_time,
        "server_utilization": server_utilization
    }
