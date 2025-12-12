# -------------------------------------------------------------
# 1. READ CSV FILE
# -------------------------------------------------------------
def read_csv(filepath):
    """
    Returns a 2D array (list of lists), skipping the header.
    """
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


# -----------------------------------------------------------------
# 4. SORT JANUARY 2009 BY RAINFALL (DESCENDING) USING PYTHON SORT
# -----------------------------------------------------------------
def sort_january_2009_by_rainfall(data, date_col_index, rainfall_col_index):
    """
    Extract all rows where month is January 2009,
    then sort them by rainfall descending.
    Returns a sorted 1D list of rows.
    """
    january_2009 = []
    for row in data:
        date = row[date_col_index]
        if date.startswith("2009-01"):
            january_2009.append([row[0], row[2]])

    # Helper function to convert rainfall to float for sorting
    def get_rainfall_value(row):
        rainfall = row[1]
        if rainfall == "na" or rainfall == "":
            return -1
        return float(rainfall)

    # Sort by rainfall (descending) using Python's sort function
    january_2009.sort(key=get_rainfall_value, reverse=True)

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
# MAIN FUNCTION (CALLS ALL METHODS)
# -------------------------------------------------------------
def main():
    filepath = "HistoricalDailyWeatherRecords.csv"
    data = read_csv(filepath)

    # TEST YOUR FUNCTIONS HERE
    rainy_days = count_rainy_days(data, rainfall_col_index=2)
    print(f"Number of rainy days: {rainy_days}\n")

    yearly_avg = average_mean_temp_by_year(data, date_col_index=0, mean_temp_col_index=6)
    print(f"Yearly average is: {yearly_avg}\n")

    january_sorted = sort_january_2009_by_rainfall(data, date_col_index=0, rainfall_col_index=2)
    print(f"Sorted rainfall for January 2009: {january_sorted}\n")

    selected, total, max_val, avg = random_stats_from_january(data, date_col_index=0, mean_temp_col_index=6)
    print(f"Selected rows: {selected}")
    print(f"Total mean temp: {total}")
    print(f"Max mean temp: {max_val}")
    print(f"Average mean temp: {avg}")

    pass


# -------------------------------------------------------------
# RUN PROGRAM
# -------------------------------------------------------------
if __name__ == "__main__":
    main()

