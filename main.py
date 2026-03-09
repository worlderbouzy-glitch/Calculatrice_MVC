from model import CalculatorModel
from controller import CalculatorController
from view import CalculatorView
import customtkinter as ctk


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

if __name__ == "__main__":
    model = CalculatorModel()
    controller = CalculatorController(view=None, model=model)
    view = CalculatorView(controller)
    controller.view = view
    view.mainloop()


    #BOUZY Worlder
    #Blan Dukens
    #CELICUS Stravensky
    #George Juvens
    #Amazan Dave 
