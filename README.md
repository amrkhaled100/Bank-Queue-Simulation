# 🏦 Bank Queue Management System

A Python-based **Bank Queue Simulation System** that models customer arrivals and service processes in a bank. The project simulates different queue scenarios using 1, 2, and 3 service servers to analyze system performance and identify how the number of servers affects customer waiting time and resource utilization.

## 📌 Project Overview

The system uses probability distributions to simulate customer arrivals and service times. It then assigns customers to available servers and calculates important performance metrics.

The project compares three scenarios using the **same customer dataset** to ensure a fair comparison.

## 🎯 Project Objectives

- Simulate customer arrivals and service processes in a bank.
- Apply exponential probability distributions to model interarrival and service times.
- Implement a multi-server queue management system.
- Calculate and analyze queue performance metrics.
- Compare the performance of systems with 1, 2, and 3 servers.
- Visualize simulation results using charts.

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **NumPy** – Random number generation and exponential distributions.
- **Pandas** – Data management and analysis.
- **Matplotlib** – Data visualization.

## ⚙️ Simulation Parameters

| Parameter | Value |
|---|---:|
| Number of Customers | 100 |
| Arrival Rate (λ) | 0.2 customers/minute |
| Service Rate (μ) | 0.25 customers/minute |
| Average Interarrival Time | 5 minutes |
| Average Service Time | 4 minutes |
| Random Seed | 42 |
| Time Unit | Minutes |

### Probability Distributions

The simulation uses exponential distributions:

- **Interarrival Time:** Exponential distribution with an arrival rate of 0.2.
- **Service Time:** Exponential distribution with a service rate of 0.25.

The first customer arrives at time zero.

## 🧩 Project Structure

```text
Bank_Queue_Simulation/
│
├── main.py
├── arrival.py
├── queue_system.py
├── performance.py
├── visualization.py
├── README.md
│
├── tests/
│   ├── test_queue.py
│   ├── test_performance.py
│   └── test_visualization.py
│
├── results/
│   ├── results_1_servers.csv
│   ├── results_2_servers.csv
│   ├── results_3_servers.csv
│   └── performance_comparison.csv
│
└── charts/
    ├── average_waiting_time.png
    ├── server_utilization.png
    └── probability_of_waiting.png
```

## 📊 Performance Metrics

The system calculates the following metrics:

| Metric | Description |
|---|---|
| Total Customers | Total number of simulated customers. |
| Average Waiting Time | Average time customers spend waiting before service. |
| Probability of Waiting | Percentage of customers who experience waiting. |
| Average Waiting Time for Waiters | Average waiting time among customers who actually waited. |
| Average Time in System | Average time from customer arrival until service completion. |
| Total Simulation Time | Time at which the last customer finishes service. |
| Server Utilization | Percentage of total available server time spent serving customers. |

## 📈 Simulation Results

The system was tested with three different server configurations using the same customer data.

| Performance Metric | 1 Server | 2 Servers | 3 Servers |
|---|---:|---:|---:|
| Total Customers | 100 | 100 | 100 |
| Average Waiting Time (min) | 14.88 | 0.74 | 0.09 |
| Probability of Waiting | 82% | 30% | 5% |
| Average Waiting Time for Waiters (min) | 18.15 | 2.47 | 1.75 |
| Average Time in System (min) | 19.01 | 4.86 | 4.21 |
| Total Simulation Time (min) | 472.07 | 447.75 | 447.75 |
| Server Utilization | 87% | 46% | 31% |

*Note: Results are based on the simulation dataset generated with random seed 42.*

## 📉 Data Visualization

The project generates three charts to compare the different scenarios:

### 1. Average Waiting Time

Compares the average customer waiting time across the three server configurations.

![Average Waiting Time](charts/average_waiting_time.png)

### 2. Server Utilization

Shows the overall utilization of the available servers in each scenario.

![Server Utilization](charts/server_utilization.png)

### 3. Probability of Waiting

Compares the percentage of customers who need to wait before receiving service.

![Probability of Waiting](charts/probability_of_waiting.png)

## 🚀 Installation and Usage

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Bank_Queue_Simulation
```

### 2. Install Required Libraries

```bash
pip install numpy pandas matplotlib
```

### 3. Run the Project

```bash
python main.py
```

### 4. Select a Simulation Option

After running the program, the following menu appears:

```text
=============================================
       BANK QUEUE MANAGEMENT SYSTEM
=============================================
1. Run simulation with 1 server
2. Run simulation with 2 servers
3. Run simulation with 3 servers
4. Compare all scenarios
5. Exit
```

Choose an option to run an individual simulation or compare all three scenarios.

## 🧪 Testing

The project includes separate test files to verify the main components:

- `test_queue.py` – Tests customer assignment and queue simulation.
- `test_performance.py` – Tests the performance metric calculations.
- `test_visualization.py` – Tests comparison tables and chart generation.

Run the tests from the project root directory:

```bash
python -m tests.test_queue
python -m tests.test_performance
python -m tests.test_visualization
```

**Note:** Make sure `tests/` contains an empty `__init__.py` file to run the test scripts using these commands.

## 📝 Conclusion

The simulation results demonstrate that increasing the number of service servers significantly reduces customer waiting time and the probability of waiting.

- **1 Server:** High server utilization, but customers experience longer waiting times.
- **2 Servers:** A significant improvement in waiting time while maintaining moderate server utilization.
- **3 Servers:** The lowest waiting time and probability of waiting, but with lower overall server utilization.

Based on these results, the two-server configuration provides a possible balance between customer service quality and resource utilization, depending on the bank's operational requirements.

👥 Team Members

This project was developed collaboratively by:

عبدالرحمن أسامه محمد على مخيمر

عبدالرحمن أحمد عبده فتوح الهبيان

عمرو خالد أحمد نصير

عمر هاشم رزق شعبان الديرى

University Project – Problem Solving and Decision Making