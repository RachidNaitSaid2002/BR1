import pytest
import pandas as pd
from pipeline import (
    Load_Mydata,
    Encode_Categorical_Columns,
)

def test_load_data():
    csv_path = 'Data_For_Test.csv' 
    loaded = Load_Mydata(csv_path)
    assert isinstance(loaded, pd.DataFrame)


def test_encode_categorical_columns():
    cvs_path = 'Data_For_Test.csv'
    data = Load_Mydata(cvs_path)
    X, y = Encode_Categorical_Columns(data)
    assert X.shape[0] == y.shape[0]


