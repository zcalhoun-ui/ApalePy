import pandas as pd
from pandas.api.types import is_bool_dtype, is_numeric_dtype

class BaseStats():
     def __init__(self, dataframe: pd.DataFrame, dropNA: bool = False):
             self.dataframe = dataframe
             self.n_obs = self.dataframe.count(axis=0)
             self.dropNA = dropNA
     
     def validate_columns_num(self, columns):
              "checks provided colums to see if they are all in data frame, all numeric types, and no nan values"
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
                  "checks provided colums to see if they are all in data frame, no nan values"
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


class DescriptiveStats(BaseStats):
    def validate_columns_cat(self, columns):
             "checks provided colums to see if they are all in data frame, no nan values"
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
    def minmax(self, *columns: str, dropNA)-> dict[str, tuple]:
            '''Takes existing dataframe and given columns, checks that they are all numeric and in data set, and calculates min and max values as a tuple. returns as dictionary with column names and stat definitions'''
            df_sub = self.validate_columns(columns)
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
                '''Takes existing dataframe and given columns, checks that they are all numeric and in data set, and calculates the variance from the mean. returns as dictionary with column keys and stat values'''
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

class InferentialStats(BaseStats):
      
    
                

donner = pd.read_csv("donner.csv")
sim = Stats(donner)
print(sim.cat_prorp("sex", "status"))




