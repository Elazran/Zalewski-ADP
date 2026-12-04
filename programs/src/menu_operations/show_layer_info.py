from tkinter import messagebox

from src.menu_operations.load_data import load_data
from src.data_service import get_v_layer, get_r_layer

def show_layer_info():
    layer = get_v_layer()

    if layer is None:
        return

    info = (
        f"Liczba obiektów: {len(layer)}\n"
        f"Liczba kolumn: {len(layer.columns)}\n"
        f"Typ geometrii: {', '.join(layer.geom_type.unique())}\n"
        f"Układ współrzędnych: {layer.crs}"
    )

    messagebox.showinfo(
        "Informacje o warstwie",
        info
    )

def show_raster_info():
    layer = get_r_layer()

    if layer is None:
        return

    meta = get_r_layer()
    meta = meta[1]
    info = (
        f"Rozmiar: {layer[0].shape}\n"
        f"Typ danych: {layer[0].dtype}\n"
        f"Układ współrzędnych: {meta['crs']}\n"
    )
    
    messagebox.showinfo(
        "Informacje o warstwie",
        info
    )