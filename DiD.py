import numpy as np
import pandas as pd
import statsmodels.api as sm

def difference_in_differences(data, outcome_var, time_var, group_var, treatment_var):