from src.create_window import create_window
from src.create_menu_option import create_menu_option
from src.menu_operations.close_program import close_program
from src.menu_operations.load_data import load_data_and_remember_outcome
from src.update_menu import update_menu

window, canvas = create_window()

create_menu_option(canvas, 380, "Wczytaj warstwę", lambda: load_data_and_remember_outcome(), lambda: update_menu(canvas))
create_menu_option(canvas, 500, "Zamknij program", lambda: close_program(window))

window.mainloop()