import csv
import random

def read_temperature_data():
    """Function to read temperature data from CSV file"""
    temperatures = []
    years = []
    
    # File operations - reading CSV data
    try:
        with open('SurfaceAirTemperatureMonthlyMean.csv', 'r') as file:
            csv_reader = csv.reader(file)
            next(csv_reader)  # Skip header row
            
            for row in csv_reader:
                if len(row) >= 2:  # Conditional to check valid data
                    # Substring handling - extract year from date
                    date_str = row[0]
                    year = int(date_str[:4])  # Extract first 4 characters as year
                    temp = float(row[1])
                    
                    temperatures.append(temp)
                    years.append(year)
                    
    except FileNotFoundError:
        print("File not found.")

    return temperatures, years

def linear_search(arr, target):
    """Linear search function to find index of target value"""
    for i in range(len(arr)):  # Iteration
        if arr[i] == target:  # Conditional
            return i
    return -1

def bubble_sort_with_indices(temperatures, years):
    """Bubble sort function to sort temperatures and corresponding years"""
    n = len(temperatures)
    # Create 2D array with temperature and year pairs
    temp_year_pairs = []
    for i in range(n):  # Iteration
        temp_year_pairs.append([temperatures[i], years[i]])
    
    # Bubble sort implementation
    for i in range(n):
        for j in range(0, n - i - 1):  # Nested iteration
            if temp_year_pairs[j][0] > temp_year_pairs[j + 1][0]:  # Conditional
                # Swap elements
                temp_year_pairs[j], temp_year_pairs[j + 1] = temp_year_pairs[j + 1], temp_year_pairs[j]
    
    # Extract sorted temperatures and years
    sorted_temps = [pair[0] for pair in temp_year_pairs]
    sorted_years = [pair[1] for pair in temp_year_pairs]
    
    return sorted_temps, sorted_years

def calculate_statistics(temperatures):
    """Function to calculate max, min, and average temperatures"""
    if not temperatures:  # Conditional check
        return 0, 0, 0
    
    # Calculate max, min, and average
    max_temp = max(temperatures)
    min_temp = min(temperatures)
    avg_temp = sum(temperatures) / len(temperatures)
    
    return max_temp, min_temp, avg_temp

def analyze_temperature_trends(temperatures, years):
    """Function to analyze temperature trends over decades"""
    # Create 2D array to store decade data
    decade_data = {}
    
    # Group temperatures by decade
    for i in range(len(years)):  # Iteration
        decade = (years[i] // 10) * 10  # Calculate decade (1980s, 1990s, etc.)
        
        if decade not in decade_data:  # Conditional
            decade_data[decade] = []
        decade_data[decade].append(temperatures[i])
    
    # Calculate average temperature for each decade
    decade_averages = {}
    for decade, temps in decade_data.items():  # Iteration
        decade_averages[decade] = sum(temps) / len(temps)
    
    return decade_averages

def generate_random_sample(temperatures, sample_size=10):
    """Function using random to generate a sample of temperatures"""
    if len(temperatures) < sample_size:  # Conditional
        sample_size = len(temperatures)
    
    # Use random function to select sample
    random_indices = []
    for _ in range(sample_size):  # Iteration
        random_indices.append(random.randint(0, len(temperatures) - 1))
    
    sample_temps = [temperatures[i] for i in random_indices]
    return sample_temps

def round_temperatures(temperatures, decimal_places=1):
    """Function using round to format temperatures"""
    rounded_temps = []
    for temp in temperatures:  # Iteration
        rounded_temps.append(round(temp, decimal_places))  # Use of round function
    return rounded_temps

def main():
    """Main function to orchestrate the temperature analysis"""
    print("=== Singapore Temperature Analysis ===\n")
    
    # Read temperature data
    temperatures, years = read_temperature_data()
    
    if not temperatures:  # Conditional check
        print("No data available for analysis.")
        return
    
    print(f"Total data points: {len(temperatures)}")
    print(f"Data range: {min(years)} to {max(years)}\n")
    
    # Calculate basic statistics
    max_temp, min_temp, avg_temp = calculate_statistics(temperatures)
    print("=== Basic Temperature Statistics ===")
    print(f"Maximum temperature: {round(max_temp, 2)}°C")
    print(f"Minimum temperature: {round(min_temp, 2)}°C")
    print(f"Average temperature: {round(avg_temp, 2)}°C\n")
    
    # Find specific temperature using linear search
    target_temp = round(avg_temp, 1)
    search_index = linear_search(round_temperatures(temperatures), target_temp)
    if search_index != -1:  # Conditional
        print(f"Temperature {target_temp}°C found at index {search_index}\n")
    
    # Analyze trends by decade
    decade_averages = analyze_temperature_trends(temperatures, years)
    print("=== Temperature Trends by Decade ===")
    
    # Create 1D array of sorted decades
    sorted_decades = sorted(decade_averages.keys())
    
    for decade in sorted_decades:  # Iteration
        print(f"{decade}s: {round(decade_averages[decade], 2)}°C")
    
    # Calculate temperature increase
    if len(sorted_decades) >= 2:  # Conditional
        earliest_decade = sorted_decades[0]
        latest_decade = sorted_decades[-1]
        temp_increase = decade_averages[latest_decade] - decade_averages[earliest_decade]
        
        print(f"\nTemperature increase from {earliest_decade}s to {latest_decade}s: {round(temp_increase, 2)}°C")
    
    # Sort temperatures using bubble sort
    print("\n=== Sorting Analysis ===")
    sorted_temps, sorted_years = bubble_sort_with_indices(temperatures[:20], years[:20])  # Use subset for demonstration
    print("Top 5 highest temperatures (from first 20 data points):")
    for i in range(min(5, len(sorted_temps))):  # Iteration with conditional
        idx = len(sorted_temps) - 1 - i  # Get highest temperatures
        print(f"{sorted_temps[idx]}°C in {sorted_years[idx]}")
    
    # Generate random sample
    print("\n=== Random Sample Analysis ===")
    random_sample = generate_random_sample(temperatures, 5)
    sample_avg = sum(random_sample) / len(random_sample)
    print(f"Random sample of 5 temperatures: {round_temperatures(random_sample)}")
    print(f"Sample average: {round(sample_avg, 2)}°C")
    
    # Final analysis
    print("\n=== Conclusion ===")
    recent_years = [temp for i, temp in enumerate(temperatures) if years[i] >= 2015]  # Conditional filtering
    early_years = [temp for i, temp in enumerate(temperatures) if years[i] <= 1990]   # Conditional filtering
    
    if recent_years and early_years:  # Conditional check
        recent_avg = sum(recent_years) / len(recent_years)
        early_avg = sum(early_years) / len(early_years)
        difference = recent_avg - early_avg
        
        print(f"Early period (1982-1990) average: {round(early_avg, 2)}°C")
        print(f"Recent period (2015-2025) average: {round(recent_avg, 2)}°C")
        print(f"Temperature difference: {round(difference, 2)}°C")
        
        if difference > 0:  # Conditional
            print(f"\n🌡️ YES, Singapore is getting hotter! Average temperature has increased by {round(difference, 2)}°C")
        else:
            print(f"\n❄️ No significant warming detected. Temperature difference: {round(difference, 2)}°C")

if __name__ == "__main__":
    main()
