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


    def get_top_list(self, column_list, top_num=5):
        sheet = self.extract_data()
        list = []
        for item in range(min(len(sheet[column_list[0]]), top_num)):
            list.append([])
            for num_idx in range(len(column_list)):
                list[item].append(str(sheet[column_list[num_idx]][item]))
        return list

    def add_column(self, column_name, value_list):
        dataframe = self.extract_data()
        dataframe[column_name] = value_list

    def update(self, dataframe):
        dataframe.to_csv(self.filepath, encoding='UTF-8', index=False)

    def sort(self, column):
        data = self.extract_data()
        data.sort_values(column, ascending=True)

    def get_array(self):
        data = self.extract_data()
        return data.DataFrame().to_numpy()



