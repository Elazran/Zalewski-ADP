_vlayer = None
_rlayer = None
_meta = None

def set_layer(layer_to_remember, layer_type, raster_metadata = None):
    global _vlayer
    global _rlayer
    global _meta
    if layer_type == "vector":
        _vlayer = layer_to_remember
        _rlayer = None
    elif layer_type == "raster":
        _vlayer = None
        _rlayer = layer_to_remember
        _meta = raster_metadata
    else:
        return

def get_v_layer():
    return _vlayer

def get_r_layer():
    return _rlayer, _meta

#Dodane w load data obsługę wyjątków dla warstw rastrowych i wektorowych, oraz przygotowanie pod rozróżnianie
#typu warstwy. W obecnym stadium warstwa rastrowa jest pobierana do data service, trzeba zrobić tak, żeby był
#też pobierany profil rastra, no i następny krok to update menu, które sprawdza, czy get layer zwrócił warstwę,
#po czym updateuje menu jeśli tak. W tym momencie można by zróżnicować wygląd programu w zależności od typu
#warstwy.