#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <list>
#include <vector>
#include <algorithm>
#include <numeric>

namespace py = pybind11;

class STLCycledList {
private:
    std::list<int> data;
    
public:
    STLCycledList() = default;
    
    void clear() {
        data.clear();
    }
    
    bool insert(int value, int pos) {
        if (pos < 0 || pos > static_cast<int>(data.size())) {
            return false;
        }
        auto it = data.begin();
        std::advance(it, pos);
        data.insert(it, value);
        return true;
    }
    
    bool remove(int pos) {
        if (pos < 0 || pos >= static_cast<int>(data.size())) {
            return false;
        }
        auto it = data.begin();
        std::advance(it, pos);
        data.erase(it);
        return true;
    }
    
    py::object get(int pos) {
        if (pos < 0 || pos >= static_cast<int>(data.size())) {
            return py::none();  // возвращаем None при ошибке
        }
        auto it = data.begin();
        std::advance(it, pos);
        return py::cast(*it);
    }
    
    std::vector<int> get_all() const {
        return std::vector<int>(data.begin(), data.end());
    }
    
    int size() const {
        return data.size();
    }
    
    void reverse() {
        std::reverse(data.begin(), data.end());
    }
    
    void sort() {
        data.sort();
    }
    
    int sum() const {
        return std::accumulate(data.begin(), data.end(), 0);
    }
    
    int product() const {
        return std::accumulate(data.begin(), data.end(), 1, std::multiplies<int>());
    }
    
    bool empty() const {
        return data.empty();
    }
};

// Регистрация модуля в Python
PYBIND11_MODULE(stl_list, m) {
    m.doc() = "Циклический двусвязный список на C++ с использованием STL";
    
    py::class_<STLCycledList>(m, "STLCycledList")
        .def(py::init<>())
        .def("clear", &STLCycledList::clear)
        .def("insert", &STLCycledList::insert)
        .def("remove", &STLCycledList::remove)
        .def("get", &STLCycledList::get)
        .def("get_all", &STLCycledList::get_all)
        .def("size", &STLCycledList::size)
        .def("reverse", &STLCycledList::reverse)
        .def("sort", &STLCycledList::sort)
        .def("sum", &STLCycledList::sum)
        .def("product", &STLCycledList::product)
        .def("empty", &STLCycledList::empty);
}