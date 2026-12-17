import ee
import geemap

import rasterio
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from warnings import catch_warnings, simplefilter

from datetime import datetime
import os
from collections import defaultdict

from config import values, BBOX, VISUALIZATION

ee.Authenticate()
ee.Initialize(project=values["PROJECT"])