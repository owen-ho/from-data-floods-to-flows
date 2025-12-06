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
    pass  


# -------------------------------------------------------------
# 3. AVERAGE OF MEAN TEMPERATURE FOR EACH YEAR
# -------------------------------------------------------------
def average_mean_temp_by_year(data, date_col_index, mean_temp_col_index):
    """
    Returns a dictionary {year: average_mean_temp}.
    Students must parse the year from the date (YYYY-MM-DD).
    """
    pass  


# -------------------------------------------------------------
# 4. SORT JANUARY 2009 BY RAINFALL (DESCENDING) USING BUBBLE SORT
# -------------------------------------------------------------
def sort_january_2009_by_rainfall(data, date_col_index, rainfall_col_index):
    """
    Extract all rows where month is January 2009,
    then bubble sort them by rainfall descending.
    Returns a sorted 1D list of rows.
    """
    pass  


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
    pass  


# -------------------------------------------------------------
# MAIN FUNCTION (CALLS ALL METHODS)
# -------------------------------------------------------------
def main():
    filepath = "HistoricalDailyWeatherRecords.csv"
    data = read_csv(filepath)

    # STUDENTS USE THE FUNCTIONS HERE

    # Example expected usage:
    # rainy_days = count_rainy_days(data, rainfall_col_index=3)
    # yearly_avg = average_mean_temp_by_year(data, date_col_index=0, mean_temp_col_index=1)
    # january_sorted = sort_january_2009_by_rainfall(data, date_col_index=0, rainfall_col_index=3)
    # selected, total, max_val, avg = random_stats_from_january(data, date_col_index=0, mean_temp_col_index=1)

    pass  


# -------------------------------------------------------------
# RUN PROGRAM
# -------------------------------------------------------------
if __name__ == "__main__":
    main()
