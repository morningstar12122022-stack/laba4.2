#!/bin/bash

echo "=========================================="
echo "=== 1. Сборка ручной C++ реализации (ctypes) ==="
echo "=========================================="

g++ -c -fPIC cycled_list.cpp -o cycled_list.o
g++ -c -fPIC c_api.cpp -o c_api.o
g++ -shared -o libcycledlist.so cycled_list.o c_api.o
rm cycled_list.o c_api.o

echo "✅ libcycledlist.so готов"

echo ""
echo "=========================================="
echo "=== 2. Сборка STL реализации (pybind11) ==="
echo "=========================================="

python3 setup.py build_ext --inplace

echo "✅ stl_list.so готов"

echo ""
echo "=========================================="
echo "=== Готово! Запустите: python3 gui.py ==="
echo "=========================================="