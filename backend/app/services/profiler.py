import warnings
from pathlib import Path

import pandas as pd 
from pandas.api.types import is_bool_dtype, is_datetime64_any_dtype, is_float_dtype, is_integer_dtype

SAMPLE_VALUE_COUNT = 5
DATE_PARSE_MIN_SUCCESS_RATIO = 0.9
PERCENT =100

def read_sheets(file_path: Path)->dict[str,pd.DataFrame]:
    if file_path.suffix.lower() == ".csv":
        sheets = {file_path.stem: pd.read_csv(file_path)}
    else:
        sheets = pd.read_excel(file_path, sheet_name= None)
    for sheet in sheets.values():
        sheet.columns = [str(name).strip() for name in sheet.columns]
    return sheets

def guess_data_type(series: pd.Series):
    if is_bool_dtype(series):
        return "boolean"
    if is_datetime64_any_dtype(series):
        return "datetime"
    if is_float_dtype(series):
        return "float"
    if is_integer_dtype(series):
        return "integer"
    no_null = series.dropna()
    if no_null.empty:
        return "text"
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        parsed = pd.to_datetime(no_null, errors="coerce")
    return "date" if parsed.notna().mean() >= DATE_PARSE_MIN_SUCCESS_RATIO else "text"

def profile_column(series:pd.Series):
    return{
        "name":str(series.name),
        "data_type": guess_data_type(series),
        "null_percentage": round(series.isnull().mean()*PERCENT, 2),
        "distinct_count": int(series.nunique()),
        "sample_values":[str(value) for value in series.dropna()[:SAMPLE_VALUE_COUNT]]

    }