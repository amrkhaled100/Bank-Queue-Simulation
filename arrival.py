
import numpy as np
import pandas as pd


def generate_interarrival_time(arrival_rate, rng=None):
    if arrival_rate <= 0:
        raise ValueError("Arrival rate must be greater than zero.")

    if rng is None:
        rng = np.random.default_rng()

    return rng.exponential(scale=1 / arrival_rate)


def generate_service_time(service_rate, rng=None):
    if service_rate <= 0:
        raise ValueError("Service rate must be greater than zero.")

    if rng is None:
        rng = np.random.default_rng()

    return rng.exponential(scale=1 / service_rate)


def generate_customers(
    customer_count,
    arrival_rate,
    service_rate,
    seed=42
):
    if customer_count <= 0:
        raise ValueError("Customer count must be greater than zero.")

    rng = np.random.default_rng(seed)

    interarrival_times = [0.0]
    arrival_times = [0.0]
    service_times = []

    for i in range(1, customer_count):
        interarrival = generate_interarrival_time(
            arrival_rate, rng
        )

        interarrival_times.append(interarrival)

        arrival_times.append(
            arrival_times[-1] + interarrival
        )


    for i in range(customer_count):
        service = generate_service_time(
            service_rate, rng
        )

        service_times.append(service)

    customers_df = pd.DataFrame({
        "customer_id": range(1, customer_count + 1),
        "interarrival_time": interarrival_times,
        "arrival_time": arrival_times,
        "service_time": service_times
    })

    return customers_df
