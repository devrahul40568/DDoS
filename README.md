
---

# DDoS Simulator and Detection Tool

This project is a Python-based graphical application that simulates a Distributed Denial-of-Service (DDoS) attack and demonstrates a basic traffic detection mechanism. It is designed for educational purposes to help understand how high traffic loads affect a server and how such behavior can be monitored.

---

## Overview

The application provides a simple HTTP server and allows users to generate simulated traffic using multiple threads. It also includes a basic detection system that monitors incoming requests and raises an alert when traffic exceeds a defined threshold within a specific time window.

---

## Features

* Start and stop a local HTTP server
* Simulate traffic using configurable multi-threaded attacks
* Real-time logging of incoming requests
* Detection of high traffic activity
* User-friendly graphical interface built with Tkinter

---

## Technologies Used

* Python 3
* Tkinter for GUI
* http.server for server implementation
* socket for network communication
* threading for concurrent execution
* collections for efficient data handling

---

## Project Structure

```
main.py        # Main application file
README.md      # Documentation
```

---

## Working Principle

### Server

The application starts a basic HTTP server on port 8080. It handles incoming GET requests and logs the client's IP address along with the request timestamp.

### Attack Simulation

The tool simulates traffic by creating multiple threads. Each thread sends a defined number of HTTP requests to the server, imitating a DDoS-like scenario.

### Detection Mechanism

The system monitors incoming requests over a 10-second window. If the number of requests exceeds a predefined threshold, an alert is generated and displayed in the log.

---

## How to Run

1. Ensure Python 3 is installed on your system
2. Run the application using the following command:

```bash
python main.py
```

---

## Usage Instructions

1. Click on "Start Server" to initiate the server
2. Enter the number of attack threads
3. Enter the number of requests per thread
4. Click on "Start Attack" to begin simulation
5. Observe logs for traffic and alerts
6. Use "Stop Attack" or "Stop Server" as required

---

## Detection Logic

The detection is based on a simple threshold:

```
DETECTION_THRESHOLD = 100  # requests within 10 seconds
```

If the number of requests exceeds this limit, the system logs a high traffic alert.

---

## Sample Output

```
12:01:10 - Server started
12:01:15 - Attack started with 5 threads, 50 requests each
12:01:18 - ALERT: High traffic detected (120 requests in last 10 seconds)
```

---

## Disclaimer

This project is intended strictly for educational and demonstration purposes. It should not be used to perform attacks on real systems or networks.

---

## Future Enhancements

* Implementation of IP-based rate limiting
* Visualization of traffic data using graphs
* Automatic blocking of suspicious IP addresses
* Integration of advanced anomaly detection techniques
* Development of API-based monitoring

---

## Author

Rahul Dev Sahu
MCA Student and aspiring software developer

---