import unittest
from unittest.mock import patch, MagicMock
from dataset import DataSheet


class TestDataSheet(unittest.TestCase):

    @patch('dataset.pd.read_csv')
    def test_extract_data(self, mock_read_csv):
        mock_df = MagicMock()
        mock_read_csv.return_value = mock_df
        datasheet = DataSheet('dummy_filepath.csv')
        result = datasheet.extract_data()
        mock_read_csv.assert_called_with('dummy_filepath.csv')
        self.assertEqual(result, mock_df)

    @patch('dataset.pd.read_csv')
    def test_get_columns(self, mock_read_csv):
        mock_df = MagicMock()
        mock_df.columns = ['col1', 'col2', 'col3']
        mock_read_csv.return_value = mock_df
        datasheet = DataSheet('dummy_filepath.csv')
        columns = datasheet.get_columns()
        self.assertEqual(list(columns), ['col1', 'col2', 'col3'])


if __name__ == '__main__':
    unittest.main()
