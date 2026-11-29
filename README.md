# Real-Time Server CPU & API Latency Spike Tracker

A multi-language implementation and performance benchmark of the **Sliding-Window Maximum** algorithm using a **Monotonic Decreasing Deque**, built in **C**, **Java**, and **Python**.

## Overview

Modern cloud services and API gateways generate continuous streams of telemetry readings (such as request latency in milliseconds or CPU utilization percentages). Tracking the maximum reading over the most recent $k$ observations allows monitoring systems to detect spikes and trigger alerts or auto-scaling in real time.

Instead of scanning all $k$ elements for every window in $\Theta(n \cdot k)$ time, this project maintains candidate array indices in a **monotonic decreasing deque**, reducing the total time complexity to **$\Theta(n)$** (amortized $O(1)$ per reading) and auxiliary deque space to **$\Theta(k)$**.

## Repository Structure

```text
daa_latency_deque/
├── src/
│   ├── latency_deque.c      # C implementation using a flat index buffer
│   ├── LatencyDeque.java    # Java implementation using ArrayDeque<Integer>
│   └── latency_deque.py     # Python implementation using collections.deque
├── data/                    # Input datasets (n, k, and n telemetry readings)
├── run_all.py               # Automated runner to compile and benchmark all 3 languages
└── README.md
