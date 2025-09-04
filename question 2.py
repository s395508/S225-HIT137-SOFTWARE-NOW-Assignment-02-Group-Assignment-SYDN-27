import pandas as pd
import numpy as np
import os
import glob

def load_all_temperature_data(folder_path):
    """Load all CSV files from the temperatures folder and combine them."""
    # Get all CSV files in the folder
    csv_files = glob.glob(os.path.join(folder_path, "stations_group_*.csv"))
    
    all_data = []
    
    for file in csv_files:
        # Extract year from filename
        year = int(file.split('_')[-1].replace('.csv', ''))
        
        # Load the CSV
        df = pd.read_csv(file)
        df['YEAR'] = year
        
        all_data.append(df)
    
    # Combine all dataframes
    combined_df = pd.concat(all_data, ignore_index=True)
    return combined_df

def reshape_temperature_data(df):
    """Convert from wide format (months as columns) to long format."""
    # Month columns
    month_cols = ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December']
    
    # Keep station info columns
    id_cols = ['STATION_NAME', 'STN_ID', 'LAT', 'LON', 'YEAR']
    
    # Melt the dataframe
    long_df = pd.melt(df, 
                      id_vars=id_cols,
                      value_vars=month_cols,
                      var_name='MONTH',
                      value_name='TEMPERATURE')
    
    # Convert month names to numbers
    month_mapping = {
        'January': 1, 'February': 2, 'March': 3, 'April': 4,
        'May': 5, 'June': 6, 'July': 7, 'August': 8,
        'September': 9, 'October': 10, 'November': 11, 'December': 12
    }
    
    long_df['MONTH_NUM'] = long_df['MONTH'].map(month_mapping)
    
    # Add season classification (Australian seasons)
    def get_season(month_num):
        if month_num in [12, 1, 2]:
            return 'Summer'
        elif month_num in [3, 4, 5]:
            return 'Autumn'
        elif month_num in [6, 7, 8]:
            return 'Winter'
        else:  # [9, 10, 11]
            return 'Spring'
    
    long_df['SEASON'] = long_df['MONTH_NUM'].apply(get_season)
    
    # Remove NaN temperature values
    long_df = long_df.dropna(subset=['TEMPERATURE'])
    
    return long_df

def calculate_seasonal_averages(df):
    """Calculate average temperature for each season across all stations and years."""
    seasonal_avg = df.groupby('SEASON')['TEMPERATURE'].mean()
    
    # Write to file
    with open('average_temp.txt', 'w') as f:
        for season in ['Summer', 'Autumn', 'Winter', 'Spring']:
            f.write(f"{season}: {seasonal_avg[season]:.1f}°C\n")
    
    print("Seasonal averages saved to 'average_temp.txt'")
    return seasonal_avg

def find_largest_temperature_range(df):
    """Find station(s) with the largest temperature range."""
    # Calculate min and max temperature for each station
    station_stats = df.groupby('STATION_NAME')['TEMPERATURE'].agg(['min', 'max']).reset_index()
    station_stats['RANGE'] = station_stats['max'] - station_stats['min']
    
    # Find the maximum range
    max_range = station_stats['RANGE'].max()
    
    # Find all stations with the maximum range
    max_range_stations = station_stats[station_stats['RANGE'] == max_range]
    
    # Write to file
    with open('largest_temp_range_station.txt', 'w') as f:
        for _, row in max_range_stations.iterrows():
            f.write(f"Station {row['STATION_NAME']}: Range {row['RANGE']:.1f}°C "
                   f"(Max: {row['max']:.1f}°C, Min: {row['min']:.1f}°C)\n")
    
    print("Largest temperature range stations saved to 'largest_temp_range_station.txt'")
    return max_range_stations

def find_temperature_stability(df):
    """Find stations with most stable and most variable temperatures."""
    # Calculate standard deviation for each station
    station_std = df.groupby('STATION_NAME')['TEMPERATURE'].std().reset_index()
    station_std.columns = ['STATION_NAME', 'STD_DEV']
    
    # Find most stable (minimum std dev)
    min_std = station_std['STD_DEV'].min()
    most_stable = station_std[station_std['STD_DEV'] == min_std]
    
    # Find most variable (maximum std dev)
    max_std = station_std['STD_DEV'].max()
    most_variable = station_std[station_std['STD_DEV'] == max_std]
    
    # Write to file
    with open('temperature_stability_stations.txt', 'w') as f:
        # Most stable stations
        for _, row in most_stable.iterrows():
            f.write(f"Most Stable: Station {row['STATION_NAME']}: StdDev {row['STD_DEV']:.1f}°C\n")
        
        # Most variable stations
        for _, row in most_variable.iterrows():
            f.write(f"Most Variable: Station {row['STATION_NAME']}: StdDev {row['STD_DEV']:.1f}°C\n")
    
    print("Temperature stability analysis saved to 'temperature_stability_stations.txt'")
    return most_stable, most_variable

def main():
    """Main function to run all analyses."""
    # Set the path to your temperatures folder
    folder_path = r"C:\Users\Shivansh\Downloads\Assignment 2 (1)\temperatures"
    
    print("Loading temperature data from all CSV files...")
    # Load all temperature data
    raw_data = load_all_temperature_data(folder_path)
    print(f"Loaded data from {raw_data['YEAR'].nunique()} years")
    print(f"Total stations: {raw_data['STATION_NAME'].nunique()}")
    
    print("\nReshaping data...")
    # Reshape data to long format
    temp_data = reshape_temperature_data(raw_data)
    print(f"Total temperature readings: {len(temp_data)}")
    
    print("\nCalculating seasonal averages...")
    # Task 1: Seasonal averages
    seasonal_avg = calculate_seasonal_averages(temp_data)
    
    print("\nFinding largest temperature ranges...")
    # Task 2: Temperature range
    max_range_stations = find_largest_temperature_range(temp_data)
    
    print("\nAnalyzing temperature stability...")
    # Task 3: Temperature stability
    stable, variable = find_temperature_stability(temp_data)
    
    print("\nAnalysis complete! Check the generated text files for results.")
    
    # Display summary
    print("\n=== SUMMARY ===")
    print("Seasonal Averages:")
    for season, avg in seasonal_avg.items():
        print(f"  {season}: {avg:.1f}°C")
    
    print(f"\nLargest Temperature Range: {max_range_stations.iloc[0]['RANGE']:.1f}°C")
    print(f"Station(s): {', '.join(max_range_stations['STATION_NAME'].tolist())}")
    
    print(f"\nMost Stable Station(s): {', '.join(stable['STATION_NAME'].tolist())} (StdDev: {stable.iloc[0]['STD_DEV']:.1f}°C)")
    print(f"Most Variable Station(s): {', '.join(variable['STATION_NAME'].tolist())} (StdDev: {variable.iloc[0]['STD_DEV']:.1f}°C)")

if __name__ == "__main__":
    main()