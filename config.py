import ee

values = {
    "PROJECT" : "qflfw-511214",
    "LON_MIN" : -1.23,
    "LON_MAX" : -0.89,
    "LAT_MIN" : 44.72,
    "LAT_MAX" : 44.96,
    "COLLECTION" : "COPERNICUS/S2_SR_HARMONIZED",
    "COLLECTION_PROB" : "COPERNICUS/S2_CLOUD_PROBABILITY",
    "BANDS_3":["B4", "B3", "B2"],
    "BANDS_6" : ["B4", "B3", "B2", "B8", "B11", "B12"],
    "START_DATE" : ee.Date("2022-07-01"),
    "END_DATE" : ee.Date("2022-07-31"),
    "CLOUDY_PIXEL_PERCENT" : 60,
    "CRS" : "EPSG:32630",
    "CLOUD_FILTER" : 60,
    "CLD_PRB_THRESH" : 50,
    "NIR_DRK_THRESH" : 0.15,
    "CLD_PRJ_DIST" : 1,
    "BUFFER" : 50,
    "OUT_PATH" : "images/july-2022",
    "SAVE_PATH" : "Report/images/visualizing",
    "YEARS" : [2020, 2021, 2022, 2023, 2024],

}


BBOX = ee.Geometry.BBox(values["LON_MIN"], values["LAT_MIN"], values["LON_MAX"], values["LAT_MAX"]),
VISUALIZATION = {
    'min': 0.0,
    'max': 2000,
    'gamma': 1,
    'bands': values["BANDS_3"],
}