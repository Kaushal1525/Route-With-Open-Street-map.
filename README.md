# OSRM Route Navigation System

## Overview

This project implements a route planning and visualization system using the Open Source Routing Machine (OSRM), Python, and Folium. The application computes the shortest driving route between two geographic locations by sending requests to the public OSRM routing service and visualizes the resulting path on an interactive map.

Users provide the latitude and longitude of the start and destination locations as command-line arguments. The application retrieves the optimized driving route, generates an interactive HTML map with route visualization, and optionally opens the map in a web browser.

The project demonstrates the use of open-source routing technologies for GPS navigation, route planning, and geographic visualization without requiring commercial mapping APIs.

---

# Features

* Driving route planning using OSRM
* Interactive Folium map generation
* Geographic route visualization
* Start and destination markers
* Automatic shortest path retrieval
* HTML map export
* Command-line interface
* Optional browser launch
* OpenStreetMap routing backend
* Lightweight and easy to extend

---

# Technologies Used

* Python 3
* Requests
* Folium
* Open Source Routing Machine (OSRM)

---

# Project Structure

```text
OSRM-Route-Navigation/
│
├── route_with_osrm.py
├── osrm_route_map.html
├── README.md
└── requirements.txt
```

---

# Installation

## Clone the repository

```bash
git clone https://github.com/Kaushal1525/OSRM-Route-Navigation.git
```

## Navigate to the project directory

```bash
cd OSRM-Route-Navigation
```

## Install the required dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install requests folium
```

---

# Running the Project

Execute the application using the following command:

```bash
python route_with_osrm.py <start_lat> <start_lon> <end_lat> <end_lon>
```

Example:

```bash
python route_with_osrm.py 16.44224 80.62061 16.44219 80.62212
```

To automatically open the generated map in your default web browser:

```bash
python route_with_osrm.py 16.44224 80.62061 16.44219 80.62212 --open
```

---

# Working Principle

The navigation system performs the following operations:

1. Accept start and destination GPS coordinates.
2. Send a routing request to the OSRM server.
3. Retrieve the optimized driving route.
4. Extract route coordinates from the GeoJSON response.
5. Create an interactive Folium map.
6. Place start and destination markers.
7. Draw the navigation route.
8. Export the map as an HTML file.
9. Optionally open the generated map in a web browser.

---

# System Architecture

```text
User Input
(Start & Destination Coordinates)
                │
                ▼
Command-Line Interface
                │
                ▼
OSRM Routing Request
                │
                ▼
Shortest Route Calculation
                │
                ▼
GeoJSON Route Response
                │
                ▼
Coordinate Extraction
                │
                ▼
Folium Map Generation
                │
                ▼
Interactive HTML Navigation Map
```

---

# Navigation Workflow

The application follows this sequence:

* Receive GPS coordinates.
* Request the shortest driving route.
* Parse the OSRM response.
* Generate route geometry.
* Create an interactive navigation map.
* Display start and destination locations.
* Save the map as an HTML file.

---

# Output

After successful execution, the project generates:

```text
osrm_route_map.html
```

The HTML map includes:

* Start location marker
* Destination marker
* Driving route
* Interactive zoom controls
* Pan and navigation controls

---

# Applications

* GPS Navigation
* Route Planning
* Autonomous Vehicle Research
* Smart Mobility
* Geographic Information Systems (GIS)
* Logistics Route Optimization
* Fleet Management
* Delivery Routing
* Robotics Navigation
* Intelligent Transportation Systems

---

# Future Enhancements

* Walking and cycling route support
* Real-time traffic integration
* Alternative route generation
* Turn-by-turn navigation
* Live GPS tracking
* ETA estimation
* Route distance and travel time display
* Multi-stop route optimization
* Offline routing support
* Mobile application integration
* Autonomous vehicle path planning
* ROS 2 integration

---

# Requirements

* Python 3.8 or later

---

# Dependencies

* requests
* folium

---

# Author

Kaushal Jammula

Graduate | Former Vice President @Aprameya | Entrepreneur | Focused - Automotive Systems Specialist | Space Tech Enthusiast | Researcher | Emerging Tech Innovator| Engineering Beyond Limits

GitHub: https://github.com/Kaushal1525
