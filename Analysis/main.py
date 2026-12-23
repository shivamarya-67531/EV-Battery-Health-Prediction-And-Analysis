import pandas as pd

df = pd.read_csv("hf://datasets/SohamThakkar-07/india-ev-range-dataset/india_ev_range_dataset.csv")

df.to_csv("data.csv")