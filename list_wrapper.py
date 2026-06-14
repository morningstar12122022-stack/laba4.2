import ctypes
import os

class CycledList:
    def __init__(self):
        lib_path = os.path.join(os.path.dirname(__file__), "libcycledlist.so")
        self.lib = ctypes.CDLL(lib_path)
        
        self.lib.list_create.argtypes = []
        self.lib.list_create.restype = ctypes.c_void_p
        
        self.lib.list_destroy.argtypes = [ctypes.c_void_p]
        self.lib.list_destroy.restype = None
        
        self.lib.list_clear.argtypes = [ctypes.c_void_p]
        self.lib.list_clear.restype = None
        
        self.lib.list_insert.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]
        self.lib.list_insert.restype = ctypes.c_int
        
        self.lib.list_get.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.POINTER(ctypes.c_int)]
        self.lib.list_get.restype = ctypes.c_int
        
        self.lib.list_remove.argtypes = [ctypes.c_void_p, ctypes.c_int]
        self.lib.list_remove.restype = ctypes.c_int
        
        self.lib.list_size.argtypes = [ctypes.c_void_p]
        self.lib.list_size.restype = ctypes.c_int
        
        self.lib.list_get_all.argtypes = [ctypes.c_void_p]
        self.lib.list_get_all.restype = ctypes.POINTER(ctypes.c_int)
        
        self.lib.list_free_array.argtypes = [ctypes.POINTER(ctypes.c_int)]
        self.lib.list_free_array.restype = None
        
        self.handle = self.lib.list_create()
    
    def insert(self, data, pos):
        result = self.lib.list_insert(self.handle, data, pos)
        return (result == 1, "Вставлено" if result else "Ошибка: неверная позиция")
    
    def get(self, pos):
        value = ctypes.c_int()
        result = self.lib.list_get(self.handle, pos, ctypes.byref(value))
        if result:
            return (True, value.value)
        return (False, f"Ошибка: позиция {pos} не существует")
    
    def delete(self, pos):
        result = self.lib.list_remove(self.handle, pos)
        return (result == 1, "Удалено" if result else "Ошибка: неверная позиция")
    
    def clear(self):
        self.lib.list_clear(self.handle)
    
    def get_all(self):
        size = self.lib.list_size(self.handle)
        if size == 0:
            return []
        
        arr_ptr = self.lib.list_get_all(self.handle)
        if not arr_ptr:
            return []
        
        result = [arr_ptr[i] for i in range(size)]
        self.lib.list_free_array(arr_ptr)
        return result
    
    def size(self):
        return self.lib.list_size(self.handle)
    
    def __del__(self):
        if hasattr(self, 'handle') and self.handle:
            self.lib.list_destroy(self.handle)