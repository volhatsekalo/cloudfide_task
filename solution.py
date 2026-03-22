import pandas as pd
import re
def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    role_clean = "".join(role.split()) # deleting spaces
    
    if not re.fullmatch(r'^[a-z_+*-]+$', role_clean):
        return pd.DataFrame([]) #column names and operators like *, +, -
        
    operands = re.findall(r'[a-z_]+', role_clean)

    if not all(s in df.columns for s in operands):
        return pd.DataFrame([]) # at least 1 column is not found in the provided df
        
    all_columns = operands + [new_column]
    if not all(re.fullmatch(r'[a-z]+_[a-z]+', s) for s in all_columns):
        return pd.DataFrame([]) # column names are not of the correct format
        
    try:
        df_new = df.eval(f"{new_column} = {role}")
        return df_new
    except Exception:
        return pd.DataFrame([])