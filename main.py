from etl.extract import extract
from etl.transform import transform
from etl.visualize import plot_all_graphs

df = extract("data/fertilizer_etl_data_1000.csv")
df = transform(df)
plot_all_graphs(df)
