
import pandas as pd


def assign_server(available_times):
    """
    Return the index of the server
    who becomes available first.
    """
    return available_times.index(min(available_times))


def calculate_customer_times(
    arrival_time,
    service_time,
    server_available_time
):
    """
    Calculate service start, service end,
    waiting time and time in system.
    """

    service_start_time = max(
        arrival_time,
        server_available_time
    )

    service_end_time = (
        service_start_time + service_time
    )

    waiting_time = (
        service_start_time - arrival_time
    )

    time_in_system = (
        waiting_time + service_time
    )

    return (
        service_start_time,
        service_end_time,
        waiting_time,
        time_in_system
    )


def run_queue_simulation(customers_df, num_servers):
    """
    Run the bank queue simulation
    using the selected number of servers.
    """

    if num_servers <= 0:
        raise ValueError("Number of servers must be positive.")

    if customers_df.empty:
        raise ValueError("Customers DataFrame cannot be empty.")

    available_times = [0.0] * num_servers

    results = []

    for _, customer in customers_df.iterrows():

        customer_id = int(customer["customer_id"])

        arrival_time = float(customer["arrival_time"])

        service_time = float(customer["service_time"])

        server_index = assign_server(available_times)


        (
            service_start_time,
            service_end_time,
            waiting_time,
            time_in_system
        ) = calculate_customer_times(
            arrival_time,
            service_time,
            available_times[server_index]
        )


        available_times[server_index] = service_end_time


        results.append({
            "customer_id": customer_id,
            "arrival_time": arrival_time,
            "service_time": service_time,
            "server_id": server_index + 1,
            "service_start_time": service_start_time,
            "service_end_time": service_end_time,
            "waiting_time": waiting_time,
            "time_in_system": time_in_system
        })

    results_df = pd.DataFrame(results)

    return results_df
