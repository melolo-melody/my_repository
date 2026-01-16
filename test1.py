from pybaseball import playerid_lookup
import pandas as pd
import matplotlib.pyplot as plt
from pybaseball import schedule_and_record

df = schedule_and_record(season=2024, team="NYY")
df.head()