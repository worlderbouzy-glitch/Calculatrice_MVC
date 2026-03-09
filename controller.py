
    
class CalculatorController:
    def __init__(self, model, view ):
        self.model = model
        self.view = view

      
    def calculate(self, operation, a, b):
        try:
            if operation == "add":
                result = self.model.add(a, b)
            elif operation == "sub":
                result = self.model.subtract(a, b)
            elif operation == "mul":
                result = self.model.multiply(a, b)
            elif operation == "div":
                result = self.model.divide(a, b)
            elif operation == "sqrt":
                result = self.model.square_root(a)
            elif operation == "pow":  
                result = self.model.power(a, b)
            elif operation == "del":
                result = self.model.delete(a)
            elif operation == "clear":
                result = self.model.clear()
            elif operation == "eval":     
                result = self.model.evaluate(a)
            elif operation == "modulo":
                result = self.model.modulo(a, b)
            else:
                raise ValueError("Unknown operation")

            self.view.show_result(result)

        except Exception as err:
            self.view.show_error(str(err))