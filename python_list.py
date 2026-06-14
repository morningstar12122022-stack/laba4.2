# python_list.py
# Чистая реализация циклического двусвязного списка на Python

class Node:
    """Узел списка"""
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class PyCycledList:
    """Циклический двусвязный список на Python (аналог C++ версии)"""
    
    def __init__(self):
        self.head = None
        self.size = 0
    
    def clear(self):
        """Очистка списка"""
        self.head = None
        self.size = 0
    
    def insert(self, data, pos):
        """Вставка элемента на позицию"""
        if pos < 0 or pos > self.size:
            return False
        
        n = Node(data)
        
        if self.size == 0:
            # Первый элемент
            n.next = n
            n.prev = n
            self.head = n
        elif pos == 0:
            # В начало
            n.next = self.head
            n.prev = self.head.prev
            self.head.prev.next = n
            self.head.prev = n
            self.head = n
        else:
            # В середину или конец
            cur = self.head
            for i in range(pos - 1):
                cur = cur.next
            n.next = cur.next
            n.prev = cur
            cur.next.prev = n
            cur.next = n
        
        self.size += 1
        return True
    
    def get(self, pos):
        """Получение элемента по позиции"""
        if not self.head or pos < 0 or pos >= self.size:
            return (False, None)
        
        cur = self.head
        for i in range(pos):
            cur = cur.next
        return (True, cur.data)
    
    def delete(self, pos):
        """Удаление элемента по позиции"""
        if not self.head or pos < 0 or pos >= self.size:
            return False
        
        if self.size == 1:
            self.head = None
        else:
            cur = self.head
            for i in range(pos):
                cur = cur.next
            cur.prev.next = cur.next
            cur.next.prev = cur.prev
            if pos == 0:
                self.head = cur.next
        
        self.size -= 1
        return True
    
    def get_all(self):
        """Получить все элементы в виде списка Python"""
        if self.size == 0:
            return []
        
        result = []
        cur = self.head
        for i in range(self.size):
            result.append(cur.data)
            cur = cur.next
        return result
    
    def get_size(self):
        return self.size