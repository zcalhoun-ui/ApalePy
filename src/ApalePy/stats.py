# Licensed under the MIT license
import pandas as pd
from pandas.api.types import is_bool_dtype, is_numeric_dtype

class Stats():
     """Validate DataFrame columns and compute descriptive statistics
         
   Takes DataFrame, asserts that columns are all interger or float types for numerical calculations,
   or converts all data types into Pandas categorical types for categorical summary analysis. 
   Produces a wide variety of numeric and categorical summary statistics.

     Parameters
     ----------
      dataframe: pd.DataFrame
            Input dataset used to compute statistical summaries 
      dropNA : bool, optional
            If True, drops rows containing NaN values during column validation.
            If False, raises a ValueError when NaNs are present. Default: False. 
      Attributes
      --------
      dataframe: pd.DataFrame
         Input datset passed at initialization
      dropNA:  bool
         Missing-value handle
      Examples
      --------
      Calculate the median of the columns age and age2
      >>> donner = pd.read_csv("donner.csv")
      >>> donner["age2"] = donner["age"] * 2
      >>> sim = Stats(donner, dropNA= True)
      >>> summary = sim3.median("age", "age2")
      >>> print(summary)     
      
     """
     def __init__(self, dataframe: pd.DataFrame, dropNA: bool = False):
         self.dataframe = dataframe
         self.dropNA = dropNA
     
     def validate_columns_num(self, columns):
         """Validates provided colums to see if they are all in data frame, all numeric types, and no nan values
         Parameters: columns (str, provided by user, names of dataframe columns),
               Returns: df_sub: pd.DataFrame subset with selected columns
               Raises: ValueError if no columns are provided, or if NAN values are present while `dropNA=False`
               KeyError if one or more column names are not found in self.dataframe
               TypeError if any selected column is non-numeric"""
         
         col_list = list(columns)
         if not columns:
            raise ValueError("Provide at least one column name from the df")
         missing = [col for col in columns if col not in self.dataframe.columns]
         if missing:
            raise KeyError(f"Columns not found in DataFrame: {missing}")
         non_numeric = [
            col for col in columns
            if not is_numeric_dtype(self.dataframe[col]) or is_bool_dtype(self.dataframe[col])
         ]
         if non_numeric:
            raise TypeError(f"Columns must contain numeric data: {non_numeric}")
         df_sub = self.dataframe[col_list]
         has_nan = [col for col in col_list if df_sub[col].isna().any()]
         if self.dropNA == True:
               df_sub = df_sub.dropna()
         elif self.dropNA == False:
            if has_nan:
               raise ValueError(f"You chose not to drop NaN values, but columns contain NaN values: {has_nan}. Set dropNA = True to run this function.")
         return df_sub
             
     
     def validate_columns_cat(self, columns):
         """checks provided colums to see if they are all in data frame, no nan values
      Numeric columns are intentionally permitted because numerical codes
      are frequently used for categorical or factorial variables in
      psychology research. Instead, all columns are converted to the pandas "category types."
      Parameters: columns (str, provided by user, names of dataframe columns),
      Returns: df_sub: pd.DataFrame subset with selected columns cast to category dtype with NaN
      rows dropped if dropNA = True
      Raises: ValueError if no columns are provided, or if NAN values are present while `dropNA=False`
      KeyError if one or more column names are not found in self.dataframe
      """
         col_list = list(columns)
         if not columns:
            raise ValueError("Provide at least one column name from the df")
         missing = [col for col in columns if col not in self.dataframe.columns]
         if missing:
            raise KeyError(f"Columns not found in DataFrame: {missing}")
         # this function doesn't exclude numeric types because numbers are often used in a factorial or categorical way in Psychology research, 
         # and still need to be treated as categories. Up to user's common sense.
         df_sub = self.dataframe[col_list]
         has_nan = [col for col in col_list if df_sub[col].isna().any()]
         if self.dropNA == True:
               df_sub = df_sub.dropna()
         elif self.dropNA == False:
            if has_nan:
                  raise ValueError(f"You chose not to drop NaN values, but columns contain NaN values: {has_nan}. Set dropNA = True to run this function.")
         df_sub = self.dataframe[col_list].astype("category")
         return df_sub
     
     def mean(self, *columns: str) -> dict[str, float]:
        '''Takes existing dataframe and given columns, checks that they are all numeric and in data set, and calculates the average. returns as dictionary with column keys and stat values'''
        df_sub = self.validate_columns_num(columns)
        mean = df_sub.mean()
        return mean.to_dict()

     def stdev(self, *columns: str) -> dict[str, float]:
            '''Takes existing dataframe and given columns, checks that they are all numeric and in data set, and calculates the standard deviation from the mean. returns as dictionary with column keys and stat values'''
            df_sub = self.validate_columns_num(columns)
            stdev = df_sub.std()
            return stdev.to_dict()

     def median(self, *columns: str) -> dict[str, float]:
            '''Takes existing dataframe and given columns, checks that they are all numeric and in data set, and calculates the median. returns as dictionary with column names and stat definitions'''
            df_sub = self.validate_columns_num(columns)
            median = df_sub.median()
            return median.to_dict()
     def minmax(self, *columns: str)-> dict[str, tuple]:
            '''Takes existing dataframe and given columns, checks that they are all numeric and in data set, and calculates min and max values as a tuple. returns as dictionary with column names and stat definitions'''
            df_sub = self.validate_columns_num(columns)
            minmax = pd.Series(list(zip(df_sub.min().tolist(), df_sub.max().tolist())), index=df_sub.columns).to_dict()
            return minmax
     def data_range(self, *columns: str):
         '''Takes existing dataframe and given columns, checks that they are all numeric and in data set, and calculates the range. returns as dictionary with column names and stat definitions'''
         df_sub = self.validate_columns_num(columns)
         return (df_sub.max() - df_sub.min()).to_dict()

     def vars(self, *columns: str) -> dict[str, float]:
                '''Takes existing dataframe and given columns, checks that they are all numeric and in data set, and calculates the variance from the mean. returns as dictionary with column keys and stat values'''
                df_sub = self.validate_columns_num(columns)
                variance = df_sub.var()
                return variance.to_dict()
     def cat_prorp(self, *columns: str): 
                '''Takes existing dataframe and given columns, checks that they are all in data set, and calculates the frequency and percent of the total for each option of each categorical variable. returns as dictionary with column keys and stat values'''
                df_sub = self.validate_columns_cat(columns)
                result = {}
                for col in df_sub.columns:
                    counts = df_sub[col].value_counts()
                    pcts = (df_sub[col].value_counts(normalize=True) * 100).round(1)
                    
                    result[col] = pd.DataFrame({
                        "Count": counts,
                        "Percentage": pcts
                    }).to_dict()

                return result
        