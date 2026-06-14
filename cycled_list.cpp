#include "cycled_list.h"
#include <iostream>
#include <cstdlib>

CycledList::CycledList() : head(nullptr), size(0) {}

CycledList::~CycledList() {
    clear();
}

void CycledList::clear() {
    if (!head) return;
    
    Node* cur = head->next;
    while (cur != head) {
        Node* tmp = cur;
        cur = cur->next;
        delete tmp;
    }
    delete head;
    head = nullptr;
    size = 0;
}

bool CycledList::insert(int data, int pos) {
    // Проверка позиции
    if (pos < 0 || pos > size) {
        return false;
    }
    
    Node* n = new Node(data);
    
    if (!head) {
        // Первый элемент
        n->next = n->prev = n;
        head = n;
    }
    else if (pos == 0) {
        // В начало
        n->next = head;
        n->prev = head->prev;
        head->prev->next = n;
        head->prev = n;
        head = n;
    }
    else {
        // В середину или конец
        Node* cur = head;
        for (int i = 0; i < pos - 1; i++) {
            cur = cur->next;
        }
        n->next = cur->next;
        n->prev = cur;
        cur->next->prev = n;
        cur->next = n;
    }
    
    size++;
    return true;
}

bool CycledList::get(int pos, int& data) const {
    if (!head || pos < 0 || pos >= size) {
        return false;
    }
    
    Node* cur = head;
    for (int i = 0; i < pos; i++) {
        cur = cur->next;
    }
    data = cur->data;
    return true;
}

bool CycledList::remove(int pos) {
    if (!head || pos < 0 || pos >= size) {
        return false;
    }
    
    Node* toDel;
    if (size == 1) {
        toDel = head;
        head = nullptr;
    }
    else {
        Node* cur = head;
        for (int i = 0; i < pos; i++) {
            cur = cur->next;
        }
        toDel = cur;
        cur->prev->next = cur->next;
        cur->next->prev = cur->prev;
        if (pos == 0) {
            head = cur->next;
        }
    }
    
    delete toDel;
    size--;
    return true;
}

void CycledList::show() const {
    if (!head) {
        std::cout << "Список пуст" << std::endl;
        return;
    }
    
    Node* cur = head;
    std::cout << "Элементы (" << size << "): ";
    for (int i = 0; i < size; i++) {
        std::cout << cur->data;
        if (i < size - 1) std::cout << " <-> ";
        cur = cur->next;
    }
    std::cout << std::endl;
}

CycledList::Node* CycledList::getNode(int pos) const {
    if (!head || pos < 0 || pos >= size) return nullptr;
    Node* cur = head;
    for (int i = 0; i < pos; i++) cur = cur->next;
    return cur;
}

int* CycledList::getAll() const {
    if (size == 0) return nullptr;
    
    int* arr = new int[size];
    Node* cur = head;
    for (int i = 0; i < size; i++) {
        arr[i] = cur->data;
        cur = cur->next;
    }
    return arr;
}