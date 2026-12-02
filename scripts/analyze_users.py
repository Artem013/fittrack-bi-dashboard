import pandas as pd

df = pd.read_csv('users_fittrack.csv')

print("Общая статистика по платформам:")
summary = df.groupby('platform').agg(
    users=('user_id', 'nunique'),
    avg_session_sec=('session_time_sec', 'mean'),
    total_actions=('actions_count', 'sum')
)
print(summary)
