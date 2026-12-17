#include <iostream>
#include <vector>
#include <chrono>
#include <algorithm>
#include <string>
using namespace std;

void printArray(const vector<int>& a) {
    for (int x : a) cout << x << ' ';
    cout << '\n';
}
void bubbleSort(vector<int>& a, bool show) {
    for (int i = 0; i < (int)a.size()-1; i++) {
        bool swapped = false;
        for (int j = 0; j < (int)a.size()-i-1; j++) {
            if (a[j] > a[j+1]) {
                swap(a[j], a[j+1]);
                swapped = true;
                if (show) printArray(a);
            }
        }
        if (!swapped) break;
    }
}
void selectionSort(vector<int>& a, bool show) {
    for (int i = 0; i < (int)a.size()-1; i++) {
        int minIndex = i;
        for (int j = i+1; j < (int)a.size(); j++)
            if (a[j] < a[minIndex]) minIndex = j;
        if (minIndex != i) {
            swap(a[i], a[minIndex]);
            if (show) printArray(a);
        }
    }
}
int main() {
    string algorithm;
    int n;
    if (!(cin >> algorithm >> n) || n <= 0 || n > 1000 ||
        (algorithm != "bubble" && algorithm != "selection")) return 1;
    vector<int> a(n);
    for (int& x : a) if (!(cin >> x)) return 1;
    vector<int> copy = a;
    auto sort = algorithm == "bubble" ? bubbleSort : selectionSort;
    auto start = chrono::steady_clock::now();
    sort(copy, false);
    auto end = chrono::steady_clock::now();
    printArray(a);
    sort(a, true);
    cout << "TIME " << chrono::duration<double, micro>(end-start).count() << '\n';
}
