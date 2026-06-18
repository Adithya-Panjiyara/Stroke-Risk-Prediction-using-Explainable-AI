# %% Imports
import matplotlib.pyplot as plt
from utils.helper_functions import Loader

# %% Load data
data_loader = Loader()
data_loader.load_data()
data = data_loader.data

# %% Show head
print(data.shape)
data.head()

# %% Show general statistics
data.info()

# %% Show histogram for all columns
columns = data.columns
for col in columns:
    print("col: ", col)
    data[col].hist()
    plt.show()

# %% Show preprocessed dataframe
data_loader.preprocess()
data_loader.data.head()

