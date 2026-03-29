
import pandas as pd

df = pd.read_csv('silver_nyc_taxi.csv')

def test_no_negative_fare():
    assert (df['fare_amount'] > 0).all(), "Negative fares found!"

def test_no_negative_distance():
    assert (df['trip_distance'] > 0).all(), "Negative distances found!"

def test_row_count():
    assert len(df) > 1000000, "Too few rows!"
