import numpy as np

temp = [
    [25.5, 27.1, 29.0, 31.2, 30.8, 29.5, 27.0, 26.0, 25.5, 24.9, 24.8, 24.6],
    [25.9, 26.1, 25.4, 29.9, 30.1, 28.8, 27.4, 26.2, 26.1, 25.6, 25.0, 24.7],
    [27.0, 28.1, 30.2, 31.8, 31.0, 30.2, 28.8, 27.3, 26.8, 26.0, 25.2, 24.9]
]
stations = ["Main Gate", "Library", "Hostel"]

newtemp = np.reshape(temp, (3, 12))
print(newtemp)

temp_np = np.array(temp)
station_stats = []

for row in temp_np:
    mean = np.mean(row)
    min_temp = np.min(row)
    max_temp = np.max(row)
    peak_hour = np.argmax(row)
    
    station_stats.append({
        "Mean": round(mean, 4),
        "Min": round(min_temp, 4),
        "Max": round(max_temp, 4),
        "PeakHour": peak_hour
    })

print("Sample Output (Console):")
header = f"{'Station':<10} {'Mean(°C)':>8} {'Min':>8} {'Max':>8} {'PeakHour':>8}"
print(header)
print("-" * len(header))

with open("daily_summary.txt", 'w', newline='') as file:
    file.write(header + "\n")
    file.write("-" * len(header) + "\n")
    
    for i, stat in enumerate(station_stats):
        station_name = stations[i]
        line = f"{station_name:<10} {stat['Mean']:>8.4f} {stat['Min']:>8.4f} {stat['Max']:>8.4f} {stat['PeakHour']:>8}"
        print(line)
        file.write(line + "\n")

# print("\nSummary successfully written to daily_summary.txt")
