#ifndef CYCLED_LIST_H
#define CYCLED_LIST_H

class CycledList {
private:
    struct Node {
        int data;
        Node* next;
        Node* prev;
        Node(int value = 0) : data(value), next(nullptr), prev(nullptr) {}
    };
    
    Node* head;
    int size;
    
public:
    CycledList();
    ~CycledList();
    
    void clear();
    bool insert(int data, int pos);
    bool get(int pos, int& data) const;
    bool remove(int pos);
    void show() const;  
    int getSize() const { return size; }
    
    // Для визуализации - получить все элементы
    int* getAll() const;
    int getAllCount() const { return size; }
    
private:
    Node* getNode(int pos) const;
};

#endif