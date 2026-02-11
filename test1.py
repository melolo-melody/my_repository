from pybaseball import schedule_and_record
import pandas as pd

df = schedule_and_record(season=2024, team="BOS")
print(df)