# stl_wrapper.py
import stl_list  # импортируем собранный pybind11 модуль

class STLCycledList:
    """Python обёртка для STL списка (pybind11)"""
    
    def __init__(self):
        self.list = stl_list.STLCycledList()
    
    def insert(self, data, pos):
        result = self.list.insert(data, pos)
        return (result, "Вставлено" if result else "Ошибка: неверная позиция")
    
    def get(self, pos):
        value = self.list.get(pos)
        if value is None:
            return (False, f"Ошибка: позиция {pos} не существует")
        return (True, value)
    
    def delete(self, pos):
        result = self.list.remove(pos)
        return (result, "Удалено" if result else "Ошибка: неверная позиция")
    
    def clear(self):
        self.list.clear()
    
    def get_all(self):
        return self.list.get_all()
    
    def size(self):
        return self.list.size()
    
    def reverse(self):
        self.list.reverse()
    
    def sort(self):
        self.list.sort()
    
    def sum(self):
        return self.list.sum()
    
    def product(self):
        return self.list.product()