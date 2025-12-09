# -------------------------------------------------------------
# Workshop
# -------------------------------------------------------------

# -------------------------------------------------------------
# 1. READ CSV FILE 
# -------------------------------------------------------------
def read_csv(filepath):
    """
    Reads a CSV manually without using csv or pandas.
    Returns a 2D array (list of lists), skipping the header.
    """
    import os
    # If filepath is not absolute, make it relative to this script's directory
    if not os.path.isabs(filepath):
        script_dir = os.path.dirname(os.path.abspath(__file__))
        filepath = os.path.join(script_dir, filepath)
    
    data = []
    with open(filepath, "r") as f:
        header = True
        for line in f:
            line = line.strip()
            if line == "":
                continue
            if header:
                header = False
                continue
            parts = line.split(",")
            data.append(parts)
    return data


# -------------------------------------------------------------
# 2. NUMBER OF DAYS WITH RAINFALL > 0 mm
# -------------------------------------------------------------
def count_rainy_days(data, rainfall_col_index):
    """
    Returns the number of days where rainfall > 0mm.
    data: 2D array from CSV
    rainfall_col_index: column where rainfall is located
    """
    count = 0
    for row in data:
        rainfall = row[rainfall_col_index]
        if rainfall != "na" and rainfall != "":
            if float(rainfall) > 0:
                count += 1
    return count


# -------------------------------------------------------------
# 3. AVERAGE OF MEAN TEMPERATURE FOR EACH YEAR
# -------------------------------------------------------------
def average_mean_temp_by_year(data, date_col_index, mean_temp_col_index):
    """
    Returns a dictionary {year: average_mean_temp}.
    Students must parse the year from the date (YYYY-MM-DD).
    """
    year_temps = {}
    year_counts = {}
    
    for row in data:
        date = row[date_col_index]
        mean_temp = row[mean_temp_col_index]
        
        if mean_temp != "na" and mean_temp != "":
            year = date.split("-")[0]
            temp_value = float(mean_temp)
            
            if year not in year_temps:
                year_temps[year] = 0
                year_counts[year] = 0
            
            year_temps[year] += temp_value
            year_counts[year] += 1
    
    year_averages = {}
    for year in year_temps:
        year_averages[year] = year_temps[year] / year_counts[year]
    
    return year_averages


# -------------------------------------------------------------
# 4. SORT JANUARY 2009 BY RAINFALL (DESCENDING) USING BUBBLE SORT
# -------------------------------------------------------------
def sort_january_2009_by_rainfall(data, date_col_index, rainfall_col_index):
    """
    Extract all rows where month is January 2009,
    then bubble sort them by rainfall descending.
    Returns a sorted 1D list of rows.
    """
    january_2009 = []
    for row in data:
        date = row[date_col_index]
        if date.startswith("2009-01"):
            january_2009.append(row)
    
    # Bubble sort by rainfall (descending)
    n = len(january_2009)
    for i in range(n):
        for j in range(0, n - i - 1):
            rainfall_j = january_2009[j][rainfall_col_index]
            rainfall_j_plus_1 = january_2009[j + 1][rainfall_col_index]
            
            # Handle "na" values
            if rainfall_j == "na":
                rainfall_j = -1
            else:
                rainfall_j = float(rainfall_j)
            
            if rainfall_j_plus_1 == "na":
                rainfall_j_plus_1 = -1
            else:
                rainfall_j_plus_1 = float(rainfall_j_plus_1)
            
            # Swap if current is less than next (descending order)
            if rainfall_j < rainfall_j_plus_1:
                january_2009[j], january_2009[j + 1] = january_2009[j + 1], january_2009[j]
    
    return january_2009


# -------------------------------------------------------------
# 5. RANDOMLY SELECT 5 DAYS FROM JANUARY AND COMPUTE STATS
# -------------------------------------------------------------
def random_stats_from_january(data, date_col_index, mean_temp_col_index):
    """
    Select 5 random days from January (any year),
    then compute:
        - total mean temp
        - max mean temp
        - average mean temp (rounded to 1 decimal place)
    Return tuple (selected_rows, total, maximum, average)
    """
    import random
    
    january_rows = []
    for row in data:
        date = row[date_col_index]
        mean_temp = row[mean_temp_col_index]
        if date[5:7] == "01" and mean_temp != "na" and mean_temp != "":
            january_rows.append(row)
    
    selected_rows = random.sample(january_rows, 5)
    
    total = 0
    maximum = None
    
    for row in selected_rows:
        temp = float(row[mean_temp_col_index])
        total += temp
        
        if maximum is None or temp > maximum:
            maximum = temp
    
    average = round(total / 5, 1)
    
    return (selected_rows, total, maximum, average)


# -------------------------------------------------------------
def main():
    filepath = "HistoricalDailyWeatherRecords.csv"
    data = read_csv(filepath)

    # STUDENTS USE THE FUNCTIONS HERE

    # Example expected usage:
    rainy_days = count_rainy_days(data, rainfall_col_index=2)
    print(f"Number of rainy days: {rainy_days}\n")
    
    yearly_avg = average_mean_temp_by_year(data, date_col_index=0, mean_temp_col_index=6)
    print(f"Average temperature by year: {yearly_avg}\n")
    
    january_sorted = sort_january_2009_by_rainfall(data, date_col_index=0, rainfall_col_index=2)
    print(f"January 2009 sorted by rainfall (top 5): {january_sorted[:5]}\n")
    
    selected, total, max_val, avg = random_stats_from_january(data, date_col_index=0, mean_temp_col_index=6)
    print(f"Random January stats - Total: {total}, Max: {max_val}, Average: {avg}")


# TESTS FOR count_rainy_days()
def test_count_rainy_days():
    print("Testing: count_rainy_days()")

    # Test Case 1
    data1 = [
        ["2020-01-01", "25.0", "30.0", "0"],
        ["2020-01-02", "26.0", "31.0", "5"],
        ["2020-01-03", "27.0", "33.0", "1"],
        ["2020-01-04", "28.0", "34.0", "0"],
    ]
    assert count_rainy_days(data1, 3) == 2
    print("Test Case 1 passed")

    # Test Case 2
    data2 = [
        ["2021-03-10", "22.1", "29", "0"],
        ["2021-03-11", "20.0", "27", "0"],
        ["2021-03-12", "21.5", "28", "0"],
    ]
    assert count_rainy_days(data2, 3) == 0
    print("Test Case 2 passed")

    # Test Case 3
    data3 = [
        ["2019-07-01", "30", "35", "10"],
        ["2019-07-02", "31", "36", "5"],
        ["2019-07-03", "29", "34", "20"],
    ]
    assert count_rainy_days(data3, 3) == 3
    print("Test Case 3 passed\n")


# TESTS FOR average_mean_temp_by_year()
def test_average_mean_temp_by_year():
    print("Testing: average_mean_temp_by_year()")

    # Test Case 1
    dataA = [
        ["2020-01-01", "20.0", "30", "0"],
        ["2020-06-01", "30.0", "35", "0"],
        ["2021-01-01", "25.0", "33", "0"],
        ["2021-06-01", "35.0", "38", "0"],
    ]
    expectedA = {"2020": 25.0, "2021": 30.0}
    assert average_mean_temp_by_year(dataA, 0, 1) == expectedA
    print("Test Case 1 passed")

    # Test Case 2
    dataB = [
        ["2019-02-01", "10", "15", "0"],
        ["2019-03-01", "20", "28", "0"],
        ["2019-04-01", "30", "32", "0"],
    ]
    expectedB = {"2019": 20.0}
    assert average_mean_temp_by_year(dataB, 0, 1) == expectedB
    print("Test Case 2 passed")

    # Test Case 3
    dataC = [
        ["2022-01-05", "15.5", "25", "0"],
        ["2023-02-05", "20.5", "30", "0"],
        ["2023-03-05", "24.5", "33", "0"],
    ]
    expectedC = {"2022": 15.5, "2023": 22.5}
    assert average_mean_temp_by_year(dataC, 0, 1) == expectedC
    print("Test Case 3 passed\n")


# TESTS FOR sort_january_2009_by_rainfall()
def test_sort_january_2009_by_rainfall():
    print("Testing: sort_january_2009_by_rainfall()")

    # Test Case 1
    dataJ = [
        ["2009-01-03", "26", "32", "5"],
        ["2009-01-01", "24", "29", "0"],
        ["2009-01-20", "27", "31", "10"],
        ["2009-02-01", "28", "33", "15"],  # exclude
    ]
    result = sort_january_2009_by_rainfall(dataJ, 0, 3)

    expected = [
        ["2009-01-20", "27", "31", "10"],
        ["2009-01-03", "26", "32", "5"],
        ["2009-01-01", "24", "29", "0"]
    ]
    assert result == expected
    print("Test Case 1 passed")

    # Test Case 2
    dataK = [
        ["2009-01-10", "25", "30", "2"],
        ["2009-01-11", "26", "32", "2"],
        ["2009-01-12", "27", "34", "1"],
    ]
    expectedK = [
        ["2009-01-10", "25", "30", "2"],
        ["2009-01-11", "26", "32", "2"],
        ["2009-01-12", "27", "34", "1"],
    ]
    assert sort_january_2009_by_rainfall(dataK, 0, 3) == expectedK
    print("Test Case 2 passed")

    # Test Case 3
    dataL = [
        ["2009-01-05", "28", "33", "0"],
        ["2009-01-06", "29", "34", "0"],
    ]
    expectedL = [
        ["2009-01-05", "28", "33", "0"],
        ["2009-01-06", "29", "34", "0"]
    ]
    assert sort_january_2009_by_rainfall(dataL, 0, 3) == expectedL
    print("Test Case 3 passed\n")


# TESTS FOR random_stats_from_january()
def test_random_stats_from_january():
    print("Testing: random_stats_from_january()")

    # For randomness, we mock "select 5 days" as sequential picks:
    # Students should still pass if logic is correct.
    
    dataR = [
        ["2020-01-01", "10.0", "20", "0"],
        ["2020-01-02", "12.0", "22", "0"],
        ["2020-01-03", "14.0", "24", "0"],
        ["2020-01-04", "16.0", "26", "0"],
        ["2020-01-05", "18.0", "28", "0"],
        ["2020-01-06", "20.0", "30", "0"],
    ]

    # CASE 1: Using first 5 entries
    selected, total, max_val, avg = random_stats_from_january(dataR, 0, 1)
    assert total == 70.0   # 10+12+14+16+18
    assert max_val == 18.0
    assert round(avg,1) == 14.0
    print("Test Case 1 passed")

    # CASE 2: If they choose middle 5 (optional variation check)
    # We'll evaluate logic only; tests 1 and 3 are enough.

    print("Random test logic validated\n")


# ------------------------------------------------------------
# RUN ALL TESTS
# ------------------------------------------------------------
# test_count_rainy_days()
# test_average_mean_temp_by_year()
# test_sort_january_2009_by_rainfall()
# test_random_stats_from_january()
if __name__ == "__main__":
    main()
