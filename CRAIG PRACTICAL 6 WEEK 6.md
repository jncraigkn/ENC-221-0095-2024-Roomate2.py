#include <iostream>
#include <cstdlib>
#include <ctime>
using namespace std;

int main() {
    int numbers[20], even[20], odd[20];
    int e = 0, o = 0;

    srand(time(0));

    for (int i = 0; i < 20; i++) {
        numbers[i] = rand() % 100 + 1;

        if (numbers[i] % 2 == 0)
            even[e++] = numbers[i];
        else
            odd[o++] = numbers[i];
    }

    cout << "Numbers:\n";
    for (int i = 0; i < 20; i++)
        cout << numbers[i] << " ";

    cout << "\n\nEven numbers:\n";
    for (int i = 0; i < e; i++)
        cout << even[i] << " ";

    cout << "\n\nOdd numbers:\n";
    for (int i = 0; i < o; i++)
        cout << odd[i] << " ";

    return 0;
}
