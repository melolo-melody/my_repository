import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from pybaseball import cache,statcast


if __name__ == '__main__':

    # 1. 日付範囲を指定（2025年4月）
    start_dt = '2025-04-01'
    end_dt   = '2025-10-01'

    # 2. 全データ取得（この間の全ピッチ／打席データ）
    cache.enable()
    data = statcast(start_dt=start_dt, end_dt=end_dt)

    # 3. フィルタリング：打者が鈴木誠也
    data_batter = data[data['batter'] == 608070]

    # 4. フィルタリング：投手が Paul Skenes
    data_pitcher = data[data['pitcher'] == 669373]

    # 5. “両方”を満たす＝「鈴木が打席に入って、投手が Skenes」のデータ
    data_both = data[(data['pitch_name'] == 'Slider')]
    data_g = (data_both.groupby(['player_name','pitch_name']).agg(IP = ('game_date','size'),avg_speed = ('release_speed','mean')).reset_index()).sort_values(by = ['avg_speed'],ascending = [False]).head(20)

    fig, ax = plt.subplots()

    ax.axis('off')
    ax.axis('tight')

    ax.table(cellText=data_g.values,
             colLabels=data_g.columns,
             bbox=[0, 0, 1, 1],
             )

    plt.show()
