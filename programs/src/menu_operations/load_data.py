import geopandas as gpd
import rasterio
from tkinter import filedialog, messagebox

from src.data_service import set_layer

#meta = {}

def load_data_and_remember_outcome():
    layer = load_data()
    set_layer(layer[0], layer[1], layer[2])


def load_data():
    path = filedialog.askopenfilename(
        title="Wybierz warstwę"
    )

    if not path:
        return None

    try:
        layer = gpd.read_file(path)
        typ = "vector"
        meta = None
    except:
        try:
            with rasterio.open(path) as src:
                layer = src.read(1)
                typ = "raster"
                #global meta
                meta = src.meta.copy()

        except Exception:
            messagebox.showwarning(
                "Błąd wczytywania",
                "Nie udało się wczytać wybranego pliku.\n"
                "Upewnij się, że jest to prawidłowy plik GIS."
            )
            return None
    return layer, typ, meta