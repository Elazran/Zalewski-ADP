from src.data_service import get_v_layer, get_r_layer
from src.menu_operations.simple_operations import simple_operations, simple_r_operations
from src.menu_operations.save_data import save_data, save_r_data
from src.menu_operations.change_crs import change_crs, change_r_crs
from src.menu_operations.show_layer import show_layer, show_raster
from src.menu_operations.show_layer_info import show_layer_info, show_raster_info
from src.create_menu_option import create_menu_option, delete_menu_option


def update_menu(canvas):
    canvas.delete("layer_status")
    
    if get_v_layer() is not None:

        for text in (
            "Wyświetl warstwę",
            "Wyświetl informacje o rastrze",
            "Wykonaj proste operacje",
            "Zmień układ współrzędnych",
            "Zapisz warstwę"
        ):
            delete_menu_option(canvas, text)
        
        canvas.create_text(
            180,
            350,
            text="Plik wektorowy załadowany poprawnie",
            fill="#76A2D7",
            tags="layer_status"
        )
        create_menu_option(canvas, 400, "Wyświetl warstwę", lambda: show_layer())
        create_menu_option(canvas, 420, "Wyświetl informacje o warstwie", lambda: show_layer_info())
        create_menu_option(canvas, 440, "Wykonaj proste operacje", lambda: simple_operations())
        create_menu_option(canvas, 460, "Zmień układ współrzędnych", lambda: change_crs())
        create_menu_option(canvas, 480, "Zapisz warstwę", lambda: save_data())


    elif get_r_layer()[0] is not None:

        for text in (
            "Wyświetl warstwę",
            "Wyświetl informacje o warstwie",
            "Wykonaj proste operacje",
            "Zmień układ współrzędnych",
            "Zapisz warstwę",
        ):
            delete_menu_option(canvas, text)
        
        canvas.create_text(
            180,
            350,
            text="Plik rastrowy załadowany poprawnie",
            fill="#76A2D7",
            tags="layer_status"
        )
        create_menu_option(canvas, 400, "Wyświetl warstwę", lambda: show_raster())
        create_menu_option(canvas, 420, "Wyświetl informacje o rastrze", lambda: show_raster_info())
        create_menu_option(canvas, 440, "Wykonaj proste operacje", lambda: simple_r_operations())
        create_menu_option(canvas, 460, "Zmień układ współrzędnych", lambda: change_r_crs())
        create_menu_option(canvas, 480, "Zapisz warstwę", lambda: save_r_data())
    else:
        canvas.create_text(
            180,
            350,
            text="Nie załadowano pliku",
            fill="#D77676",
            tags="layer_status"
            )