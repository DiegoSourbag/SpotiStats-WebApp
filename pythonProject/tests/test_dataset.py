import unittest
from unittest.mock import patch, MagicMock
from dataset import DataSheet


class TestDataSheet(unittest.TestCase):

    @patch('dataset.pd.read_csv')
    def test_extract_data(self, mock_read_csv):
        mock_data = MagicMock()
        mock_read_csv.return_value = mock_data
        datasheet = DataSheet('file.csv')
        result = datasheet.extract_data()
        mock_read_csv.assert_called_with('file.csv')
        self.assertEqual(result, mock_data)

    @patch('dataset.pd.read_csv')
    def test_get_columns(self, mock_read_csv):
        mock_data = MagicMock()
        mock_data.columns = ['col1', 'col2', 'col3']
        mock_read_csv.return_value = mock_data
        datasheet = DataSheet('file.csv')
        columns = datasheet.get_columns()
        self.assertEqual(list(columns), ['col1', 'col2', 'col3'])

    @patch('dataset.pd.read_csv')
    def test_get_top_list(self, mock_read_csv):
        mock_data = MagicMock()
        mock_data.__getitem__.return_value = [1, 2, 3, 4, 5]
        mock_read_csv.return_value = mock_data
        datasheet = DataSheet('file.csv')
        top_list = datasheet.get_top_list(['col1'], 3)
        expected_list = [['1'], ['2'], ['3']]
        self.assertEqual(top_list, expected_list)

    @patch('dataset.pd.read_csv')
    def test_add_column(self, mock_read_csv):
        mock_data = MagicMock()
        mock_read_csv.return_value = mock_data
        datasheet = DataSheet('file.csv')
        datasheet.add_column('new_col', [1, 2, 3])
        mock_data.__setitem__.assert_called_with('new_col', [1, 2, 3])

    @patch('dataset.pd.read_csv')
    def test_update(self, mock_read_csv):
        mock_data = MagicMock()
        mock_read_csv.return_value = mock_data
        datasheet = DataSheet('file.csv')
        datasheet.update(mock_data)
        mock_data.to_csv.assert_called_with('file.csv', encoding='UTF-8', index=False)

    @patch('dataset.pd.read_csv')
    def test_sort(self, mock_read_csv):
        mock_data = MagicMock()
        mock_data.sort_values.return_value = mock_data
        mock_read_csv.return_value = mock_data
        datasheet = DataSheet('file.csv')
        sorted_df = datasheet.sort('col1', True)
        mock_data.sort_values.assert_called_with(by='col1', ascending=True)
        self.assertEqual(sorted_df, mock_data)


if __name__ == '__main__':
    unittest.main()
