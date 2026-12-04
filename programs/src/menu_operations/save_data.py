from tkinter import filedialog, messagebox
import rasterio

from src.data_service import get_v_layer, get_r_layer


def save_data():
    layer = get_v_layer()

    if layer is None:
        return

    path = filedialog.asksaveasfilename(
        title="Zapisz warstwę",
        defaultextension=".geojson",
        filetypes=[
            ("GeoJSON", "*.geojson"),
            ("GeoPackage", "*.gpkg"),
            ("Shapefile", "*.shp"),
            ("CSV", "*.csv")
        ]
    )

    if not path:
        return

    try:
        if path.endswith(".csv"):
            layer.to_csv(path, index=False, sep=",", encoding="utf-8")
        else:
            layer.to_file(path)

        messagebox.showinfo(
            "Zapisano plik",
            "Warstwa została zapisana poprawnie."
        )

    except Exception:
        messagebox.showwarning(
            "Błąd zapisu",
            "Nie udało się zapisać warstwy."
        )

def save_r_data():
    layer, metadata = get_r_layer()

    if layer is None:
        return

    path = filedialog.asksaveasfilename(
        title="Zapisz warstwę",
        defaultextension=".tif",
        filetypes=[
            ("GeoTiff", "*.tif")
        ]
    )

    if not path:
        return

    try:
        with rasterio.open(
            path,
            "w", **metadata
        ) as dst:
            dst.write(layer, 1)

        messagebox.showinfo(
            "Zapisano plik",
            "Warstwa została zapisana poprawnie."
        )

    except Exception:
        messagebox.showwarning(
            "Błąd zapisu",
            "Nie udało się zapisać warstwy."
        )