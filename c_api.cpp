#include "cycled_list.h"
#include <cstdlib>

// Внешние функции, доступные из Python
extern "C" {

// Создание списка (возвращаем указатель как void*)
void* list_create() {
    return new CycledList();
}

// Удаление списка
void list_destroy(void* handle) {
    if (handle) {
        delete static_cast<CycledList*>(handle);
    }
}

// Очистка списка
void list_clear(void* handle) {
    if (handle) {
        static_cast<CycledList*>(handle)->clear();
    }
}

// Вставка элемента
int list_insert(void* handle, int data, int pos) {
    if (!handle) return 0;
    return static_cast<CycledList*>(handle)->insert(data, pos) ? 1 : 0;
}

// Получение элемента
int list_get(void* handle, int pos, int* out_data) {
    if (!handle || !out_data) return 0;
    return static_cast<CycledList*>(handle)->get(pos, *out_data) ? 1 : 0;
}

// Удаление элемента
int list_remove(void* handle, int pos) {
    if (!handle) return 0;
    return static_cast<CycledList*>(handle)->remove(pos) ? 1 : 0;
}

// Размер списка
int list_size(void* handle) {
    if (!handle) return 0;
    return static_cast<CycledList*>(handle)->getSize();
}

// Получить все элементы (возвращает указатель на массив)
int* list_get_all(void* handle) {
    if (!handle) return nullptr;
    return static_cast<CycledList*>(handle)->getAll();
}

// Функция для освобождения массива
void list_free_array(int* arr) {
    delete[] arr;
}

}