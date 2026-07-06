#!/usr/bin/env python3
"""
route_with_osrm.py

Usage:
  python route_with_osrm.py <start_lat> <start_lon> <end_lat> <end_lon> [--open]
"""

import sys
import requests
import folium
import webbrowser
import os

OSRM_URL = "http://router.project-osrm.org/route/v1/driving"

def get_route(start_lat, start_lon, end_lat, end_lon):
    url = f"{OSRM_URL}/{start_lon},{start_lat};{end_lon},{end_lat}?overview=full&geometries=geojson"
    resp = requests.get(url, timeout=30)
    if resp.status_code != 200:
        raise RuntimeError(f"OSRM request failed {resp.status_code}: {resp.text}")
    return resp.json()

def extract_coords(route_json):
    return [(lat, lon) for lon, lat in route_json["routes"][0]["geometry"]["coordinates"]]

def main():
    if len(sys.argv) < 5:
        print("Usage: python route_with_osrm.py start_lat start_lon end_lat end_lon [--open]")
        sys.exit(1)

    start_lat = float(sys.argv[1])
    start_lon = float(sys.argv[2])
    end_lat = float(sys.argv[3])
    end_lon = float(sys.argv[4])
    do_open = "--open" in sys.argv

    print("Requesting route from OSRM...")
    route_json = get_route(start_lat, start_lon, end_lat, end_lon)
    coords = extract_coords(route_json)
    print(f"Received route with {len(coords)} points.")

    # Create map
    mid_lat = (start_lat + end_lat) / 2
    mid_lon = (start_lon + end_lon) / 2
    m = folium.Map(location=[mid_lat, mid_lon], zoom_start=14)
    folium.Marker([start_lat, start_lon], tooltip="Start").add_to(m)
    folium.Marker([end_lat, end_lon], tooltip="End").add_to(m)
    folium.PolyLine(coords, weight=6, opacity=0.8, color="blue").add_to(m)

    out_html = "osrm_route_map.html"
    m.save(out_html)
    print("Map saved to", out_html)

    if do_open:
        webbrowser.open("file://" + os.path.abspath(out_html))

if __name__ == "__main__":
    main()
