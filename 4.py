import unittest #Импорт для тестов
from calculator_with_history import CalculatorWithHistory #импорт файлов

#Тест
class TestCalculator(unittest.TestCase):
                        #Проверка
    def setUp(self):
                        #Новый объект
        self.calc = CalculatorWithHistory()
                        #Проверка 
def test_addition_saves_to_history(self):
       
        result = self.calc.perform_addition(5, 3)

                                        #результат
        self.assertEqual(result, 8)

       
        history = self.calc.get_operation_history()
                                    #Проверка
        self.assertEqual(len(history), 1)
                                        #Проверка
        self.assertEqual(history[0], "5 + 3 -> 8")

                                                #Проверка
    def test_subtraction_saves_to_history(self):
        result = self.calc.perform_subtraction(10, 4)
                                    #результат
        self.assertEqual(result, 6)
        history = self.calc.get_operation_history()
                                        #Проверка
        self.assertEqual(len(history), 1)
                                            #Проверка
        self.assertEqual(history[0], "10 - 4 -> 6")

                                                    #Проверка
    def test_multiple_operations_history_order(self):
     
        self.calc.perform_addition(1, 1)
        self.calc.perform_subtraction(5, 2)
        history = self.calc.get_operation_history()
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0], "1 + 1 -> 2")
        self.assertEqual(history[1], "5 - 2 -> 3")
if __name__ == '__main__':
    unittest.main()
