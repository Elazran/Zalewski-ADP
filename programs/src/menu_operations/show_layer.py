import matplotlib.pyplot as plt

from src.data_service import get_v_layer, get_r_layer


def show_layer():
    layer = get_v_layer()

    if layer is None:
        return

    layer.plot()
    plt.show()

def show_raster():
    layer = get_r_layer()
    layer = layer[0]

    if layer is None:
        return

    plt.imshow(layer)
    plt.axis("off")
    plt.show()