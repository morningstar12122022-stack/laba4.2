"""
stl_wrapper.py
===============
Python обёртка для STL-модуля, собранного через pybind11.

Этот файл предоставляет класс STLCycledList, который имеет ТАКОЙ ЖЕ ИНТЕРФЕЙС,
как и другие реализации (C++ ручная и Python чистая).

Единый интерфейс позволяет легко переключать реализации в GUI без изменения остального кода.
"""

# Импортируем скомпилированный pybind11 модуль.
# stl_list - это не .py файл, а скомпилированная библиотека (.so на Linux/Mac, .pyd на Windows)
# Она создаётся из stl_list_pybind.cpp при сборке.
import stl_list


class STLCycledList:
    """
    Python обёртка для STL списка (pybind11).
    
    Зачем нужна обёртка, если уже есть модуль stl_list?
    
    1. Единый интерфейс с другими реализациями.
       - C++ ручная (list_wrapper.py) возвращает кортеж (success, message)
       - Python реализация (python_list.py) возвращает кортеж (success, message)
       - Эта обёртка делает ТО ЖЕ САМОЕ
    
    2. Обработка ошибок.
       - stl_list.get() возвращает None при ошибке
       - Обёртка превращает это в (False, "сообщение об ошибке")
    
    3. Унификация возвращаемых значений.
       - stl_list.insert() возвращает True/False
       - Обёртка возвращает (True/False, "сообщение")
    """
    
    def __init__(self):
        """
        Конструктор.
        Создаёт C++ объект STLCycledList через pybind11.
        """
        # stl_list.STLCycledList() - это C++ объект, который pybind11 "показал" Python
        self._list = stl_list.STLCycledList()
    
    def insert(self, data, pos):
        """
        Вставка элемента на позицию.
        
        Args:
            data: целое число для вставки
            pos: позиция (0 - начало, size() - конец)
        
        Returns:
            tuple: (успех_операции, сообщение)
        """
        # Вызываем C++ метод insert через pybind11
        result = self._list.insert(data, pos)
        
        # Приводим к единому формату: (успех, сообщение)
        if result:
            return (True, "Вставлено")
        else:
            return (False, "Ошибка: неверная позиция")
    
    def get(self, pos):
        """
        Получение элемента по позиции.
        
        Args:
            pos: позиция элемента
        
        Returns:
            tuple: (успех_операции, значение_или_сообщение)
        """
        # Вызываем C++ метод get.
        # Если позиция неверна, C++ вернёт None (py::none)
        value = self._list.get(pos)
        
        if value is None:
            return (False, f"Ошибка: позиция {pos} не существует")
        return (True, value)
    
    def delete(self, pos):
        """
        Удаление элемента по позиции.
        
        Args:
            pos: позиция элемента для удаления
        
        Returns:
            tuple: (успех_операции, сообщение)
        """
        result = self._list.remove(pos)
        
        if result:
            return (True, "Удалено")
        else:
            return (False, "Ошибка: неверная позиция")
    
    def clear(self):
        """Очистка списка (удаление всех элементов)."""
        self._list.clear()
    
    def get_all(self):
        """
        Получение всех элементов в виде Python списка.
        
        Returns:
            list[int]: список всех элементов в порядке от 0 до size-1
        
        Примечание: 
            C++ метод возвращает std::vector<int>.
            pybind11 автоматически конвертирует его в Python list.
        """
        return self._list.get_all()
    
    def size(self):
        """
        Получение размера списка.
        
        Returns:
            int: количество элементов в списке
        """
        return self._list.size()
    
    def reverse(self):
        """
        Разворот списка (STL-алгоритм reverse).
        Доступен только для STL-реализации.
        """
        self._list.reverse()
    
    def sort(self):
        """
        Сортировка списка (метод std::list::sort).
        Доступен только для STL-реализации.
        """
        self._list.sort()
    
    def sum(self):
        """
        Сумма всех элементов (STL-алгоритм accumulate).
        Доступен только для STL-реализации.
        
        Returns:
            int: сумма элементов
        """
        return self._list.sum()
    
    def product(self):
        """
        Произведение всех элементов (STL-алгоритм accumulate с функцией умножения).
        Доступен только для STL-реализации.
        
        Returns:
            int: произведение элементов
        """
        return self._list.product()
    
    def empty(self):
        """
        Проверка, пуст ли список.
        
        Returns:
            bool: True если список пуст, False иначе
        """
        return self._list.empty()


# ============================================================================
# ПОЧЕМУ ТАКАЯ СТРУКТУРА?
# ============================================================================
# 1. Слой C++ (stl_list_pybind.cpp) - делает реальную работу (хранение данных)
# 2. Слой pybind11 - автоматически создаёт мост C++ -> Python
# 3. Слой обёртки (stl_wrapper.py) - унифицирует интерфейс с другими реализациями
#
# GUI (gui.py) работает с любым классом, у которого есть методы:
#   - insert(data, pos) -> (bool, str)
#   - delete(pos) -> (bool, str)
#   - get(pos) -> (bool, int/str)
#   - get_all() -> list
#   - size() -> int
#   - clear()
#
# Благодаря этой обёртке, GUI не знает, что внутри используется C++ и pybind11.
# Он просто вызывает методы, и они работают.
# ============================================================================