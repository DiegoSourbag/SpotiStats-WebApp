import pandas as pd

class DataSheet:

    def __init__(self, filepath):
        self.filepath = filepath

    def extract_data(self):
        sheet = pd.read_csv(self.filepath)
        return sheet

    def get_columns(self):
        columns = self.extract_data().columns
        return columns

    def get_top_list(self, catagory_idx, stats_idx):
        sheet = self.extract_data()
        list = []
        for catagory in range(len(sheet[catagory_idx])):
            list.append((sheet[catagory_idx][catagory],
                        sheet[stats_idx][catagory]))
        return list
            




