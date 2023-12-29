import pandas as pd

class DataSheet:
    '''
    A class for handling and manipulating data in CSV files using pandas.

    :parameter:
        filepath (str): Path to the CSV file.
    '''

    def __init__(self, filepath):
        '''
        Initializes the DataSheet with the specified CSV file.

        :param str:
            filepath (str): Path to the CSV file.
        '''
        self.filepath = filepath

    def extract_data(self):
        '''
        Extracts data from the CSV file into a pandas DataFrame.

        :return:
            DataFrame: The extracted data as a pandas DataFrame.
        '''
        sheet = pd.read_csv(self.filepath)
        return sheet

    def get_columns(self):
        '''
        Retrieves column names from the DataFrame.

        :return:
            Index: An Index object containing the column names.
        '''
        columns = self.extract_data().columns
        return columns


    def get_top_list(self, column_list, top_num=25):
        '''
        Retrieves the top N rows from specified columns.

        :param list:
            column_list (list): List of column names to include.
        :param int:
            top_num (int, optional): Number of top rows to retrieve. Default is 25.

        :return:
            list: A list containing top N rows from specified columns.
        '''
        sheet = self.extract_data()
        list = []
        for item in range(min(len(sheet[column_list[0]]), top_num)):
            list.append([])
            for num_idx in range(len(column_list)):
                list[item].append(str(sheet[column_list[num_idx]][item]))
        return list

    def add_column(self, column_name, value_list):
        '''
        Adds a new column to the DataFrame.

        :param str:
            column_name (str): Name of the new column.
        :param list:
            value_list (list): List of values for the new column.

        :return:
            None
        '''
        dataframe = self.extract_data()
        dataframe[column_name] = value_list

    def update(self, dataframe):
        '''
        Updates the CSV file with the modified DataFrame.

        :param DataFrame:
            dataframe (DataFrame): The modified pandas DataFrame to be saved.

        :return:
            None
        '''
        dataframe.to_csv(self.filepath, encoding='UTF-8', index=False)

    def sort(self, column, ascending=False):
        '''
         Sorts the DataFrame based on a specified column.

         :param str:
             column (str): Column name to sort by.
         :param bool:
             ascending (bool, optional): Sort order. If False, sorts in descending order. Default is False.

         :return:
             DataFrame: Sorted pandas DataFrame.
         '''
        data = self.extract_data()
        return data.sort_values(by=column, ascending=ascending)




