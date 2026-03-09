



import customtkinter as ctk


ctk.set_appearance_mode("dark") 
ctk.set_default_color_theme("blue")

class CalculatorView(ctk.CTk):

    def __init__(self,controller):
        super().__init__()
        
        self.controller=controller
        self.title("Calculatrice CustomTkinter")
        self.geometry("350x500")
        self.resizable(False, False)

        self.expression = ""

        
        self.display = ctk.CTkEntry(
            self,
            width=320,
            height=50,
            font=("Arial", 20),
            justify="right"
        )
        self.display.pack(pady=10)

        
        self.button_frame = ctk.CTkFrame(self,)
        self.button_frame.pack()

        self.create_buttons()

    def add_to_expression(self, value):
        self.expression += str(value)
        self.display.delete(0, "end")
        self.display.insert("end", self.expression)

    def clear(self):
        self.expression = ""
        self.display.delete(0, "end")

    def calculate(self):
        try:
            result = eval(self.expression)
            self.display.delete(0, "end")
            self.display.insert("end", str(result))
            self.expression = str(result)
        except:
            self.display.delete(0, "end")
            self.display.insert("end", "Error")
            self.expression = ""

    def create_buttons(self):

        buttons = [
            ["%", "(", ")", "C"],
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "+",],
            [ "√","**","="],
           
        ]

        for row_index, row in enumerate(buttons):
            for col_index, item in enumerate(row):
                if item =="C":
                  button = ctk.CTkButton(
                      self.button_frame,
                      text="C",
                      width=70,
                      height=60,
                      text_color="#061412",
                      command=lambda x=item: self.clear() if x == "C" else self.add_to_expression(x),
                      fg_color="#e69822",
                      hover_color="#fa0606",
                     
                    )
                elif item == "√":
                    button = ctk.CTkButton(
                        self.button_frame,
                        text="√",
                        width=70,
                        height=60,
                        text_color="#061412",
                        command= lambda x=item: self.add_to_expression(x),
                        fg_color="#d62693",
                        hover_color= "#1baa46"
 
                    )
                elif item == "%":
                    button = ctk.CTkButton(
                        self.button_frame,
                        text="%",
                        width=70,
                        height=60,
                        text_color="#061412",
                        command=lambda x=item: self.add_to_expression(x),
                        fg_color="#d62693",
                        hover_color="#e69822"
                    )
                elif item == "*":
                    button = ctk.CTkButton(
                        self.button_frame,
                        text="*",
                        width=70,
                        height=60,
                        text_color="#061412",
                        command=lambda x=item: self.add_to_expression(x),
                        fg_color="#d62693",
                        hover_color="#e69822"
                    )
                elif item == "**":
                    button = ctk.CTkButton(
                        self.button_frame,
                        text="**",
                        width=70,
                        height=60,
                        text_color="#061412",
                        command=lambda x=item: self.add_to_expression(x),
                        fg_color="#d62693",
                        hover_color="#e69822",
                    )
                elif item == "/":
                    button = ctk.CTkButton(
                        self.button_frame,
                        text="/",
                        width=70,
                        height=60,
                        text_color="#061412",
                        command=lambda x= item:  self.add_to_expression(x),
                        fg_color="#d62693",
                        hover_color="#e69822",
                    )

                elif item == "-":
                    button = ctk.CTkButton(
                        self.button_frame,
                        text="-",
                        width=70,
                        height=60,
                        text_color="#061412",
                        command=lambda x=item: self.add_to_expression(x),
                        fg_color="#d62693",
                        hover_color="#e69822",
                    )
                elif item == "+":
                    button = ctk.CTkButton(
                        self.button_frame,
                        text="+",
                        width=70,
                        height=60,
                        text_color="#061412",
                        command=lambda x=item: self.add_to_expression(x),
                        fg_color="#d62693",
                        hover_color="#e69822",
                    )

                elif item == "=":
                    button = ctk.CTkButton(
                        self.button_frame,
                        text="=",
                        width=70,
                        height=60,
                        text_color="#061412",
                        command= self.calculate,
                        fg_color="#d62693",
                        hover_color="#e69822",
                    )
                elif item=="(":
                    button = ctk.CTkButton(
                        self.button_frame,
                        text="(",
                        width=70,
                        height=60,
                        text_color="#061412",
                        command=lambda x=item: self.add_to_expression(x),
                        fg_color="#d62693",
                        hover_color="#e69822",
                   )

                elif item==")":
                    button = ctk.CTkButton(
                        self.button_frame,
                        text=")",
                        width=70,
                        height=60,
                        text_color="#061412",
                        command=lambda x=item: self.add_to_expression(x),
                        fg_color="#d62693",
                        hover_color="#e69822",
                   )

                else:
                    fg = "#1e98e9" 
                    hover = "#1baa46"
                    
                    button = ctk.CTkButton(
                        self.button_frame,
                        text=item,
                        width=70,
                        height=60,
                        fg_color=fg,
                        hover_color=hover,
                        text_color="#020706",
                        command=lambda x=item: self.add_to_expression(x)
                    )

                button.grid(row=row_index, column=col_index, padx=5, pady=3)

    
        ''' equal_button = ctk.CTkButton(
            self,
            text="=",
            fg_color="#d62693",
            text_color="#061412",
            hover_color="#d3a21c",
            width=320,
            height=60,
            command=self.calculate
        )
        equal_button.pack(pady=10)'''


    def update_display(self,value):
        self.display.delete(0, "end")
        self.display.insert("end", value)
     

if __name__ == "__main__":
    app = CalculatorView()
    app.mainloop()