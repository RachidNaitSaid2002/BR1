import pytest
import pandas as pd
from pipeline import (
    Load_Mydata,
    Numerical_Column_TotalChargers,
    Fix_Missing_Values,
    Split_Target,
    Drop_non_important_Columns,
    Normalized_Columns,
    Encode_Categorical_Columns,
    Split_Data,
    Train_Model
)

@pytest.fixture

def sample_data():
