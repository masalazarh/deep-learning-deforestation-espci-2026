# %%
import numpy as np 
import pandas as pd
import geopandas as gpd

import rasterio
from rasterio.plot import reshape_as_image
from rasterio.features import rasterize

from shapely.geometry import mapping, Point, Polygon
from shapely.ops import unary_union

import matplotlib.pyplot as plt
# %%
import kagglehub

# Download latest version
path = kagglehub.dataset_download("isaienkov/deforestation-in-ukraine")
print("Path to dataset files:", path)

# %%
df = gpd.read_file('/kaggle/input/deforestation-in-ukraine/deforestation_labels.geojson')
# %%
