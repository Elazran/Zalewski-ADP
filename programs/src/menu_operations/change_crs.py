from tkinter import messagebox, simpledialog
from pyproj import CRS
from pyproj.exceptions import CRSError, ProjError
import numpy as np
import rasterio
from rasterio.enums import Resampling
from rasterio.transform import array_bounds
from rasterio.warp import calculate_default_transform, reproject

from src.data_service import get_v_layer, get_r_layer, set_layer


def change_crs():
    layer = get_v_layer()

    if layer is None:
        return

    crs_input = simpledialog.askstring(
        "Zmiana układu współrzędnych",
        "Podaj docelowy układ współrzędnych (np. EPSG:2180):"
    )

    if crs_input is None:
        return

    try:
        target_crs = CRS.from_user_input(crs_input.strip())
    except CRSError:
        messagebox.showwarning(
            "Nieprawidłowy układ współrzędnych",
            "Nie rozpoznano podanego układu. Podaj poprawny kod lub opis CRS, "
            "np. EPSG:2180."
        )
        return

    try:
        transformed_layer = layer.to_crs(target_crs)
    except (ValueError, ProjError) as error:
        messagebox.showwarning(
            "Błąd zmiany układu współrzędnych",
            f"Nie udało się zmienić układu współrzędnych: {error}"
        )
        return

    set_layer(transformed_layer)
    messagebox.showinfo(
        "Zmieniono układ współrzędnych",
        f"Warstwa została przeliczona do układu {target_crs.to_string()}."
    )


def change_r_crs():
    layer, metadata = get_r_layer()

    if layer is None:
        return

    crs_input = simpledialog.askstring(
        "Zmiana układu współrzędnych",
        "Podaj docelowy układ współrzędnych (np. EPSG:2180):"
    )

    if crs_input is None:
        return

    try:
        target_crs = CRS.from_user_input(crs_input.strip())
    except CRSError:
        messagebox.showwarning(
            "Nieprawidłowy układ współrzędnych",
            "Nie rozpoznano podanego układu. Podaj poprawny kod lub opis CRS, "
            "np. EPSG:2180."
        )
        return

    if metadata is None or metadata.get("crs") is None:
        messagebox.showwarning(
            "Błąd zmiany układu współrzędnych",
            "Warstwa rastrowa nie zawiera źródłowego układu współrzędnych."
        )
        return

    try:
        src_crs = rasterio.crs.CRS.from_user_input(metadata["crs"])
        target_rasterio_crs = rasterio.crs.CRS.from_wkt(target_crs.to_wkt())
        height, width = layer.shape
        bounds = array_bounds(height, width, metadata["transform"])
        target_transform, target_width, target_height = calculate_default_transform(
            src_crs,
            target_rasterio_crs,
            width,
            height,
            *bounds
        )

        nodata = metadata.get("nodata")
        transformed_layer = np.full(
            (target_height, target_width),
            nodata if nodata is not None else 0,
            dtype=layer.dtype
        )
        reproject(
            source=layer,
            destination=transformed_layer,
            src_transform=metadata["transform"],
            src_crs=src_crs,
            src_nodata=nodata,
            dst_transform=target_transform,
            dst_crs=target_rasterio_crs,
            dst_nodata=nodata,
            resampling=Resampling.nearest
        )

        transformed_metadata = metadata.copy()
        transformed_metadata.update({
            "crs": target_rasterio_crs,
            "transform": target_transform,
            "width": target_width,
            "height": target_height,
            "count": 1
        })
    except (TypeError, ValueError, ProjError, rasterio.errors.RasterioError) as error:
        messagebox.showwarning(
            "Błąd zmiany układu współrzędnych",
            f"Nie udało się zmienić układu współrzędnych: {error}"
        )
        return

    set_layer(transformed_layer, "raster", transformed_metadata)
    messagebox.showinfo(
        "Zmieniono układ współrzędnych",
        f"Warstwa została przeliczona do układu {target_crs.to_string()}."
    )
