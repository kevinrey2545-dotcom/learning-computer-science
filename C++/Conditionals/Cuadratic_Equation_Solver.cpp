//A lightweight command-line tool written in C++ that computes the real roots of a quadratic equation
#include <bits/stdc++.h>
using namespace std;
int main() {
    int a; 
    cout << "ingrese el coeficiente a: \n";
    cin >> a;
    cout << "ingrese el coeficiente b: \n";
    int b;
    cin >> b;
    cout << "ingrese el coeficiente c: \n";
    int c;
    cin >> c;
    if (a == 0) {
        cout << "El coeficiente a no puede ser cero, es una ecuacion lineal." << endl;
        return 1;
    }
    else if ((b * b) - (4 * a * c) < 0) {
        cout << "La ecuacion no tiene raices reales." << endl;
        return 1;
    }
    else if ((b * b) - (4 * a * c) == 0) {
        double x = (-b + sqrt((b * b) - (4 * a * c))) / (2 * a);
        cout << "la raiz es: " << x << "\n";
    }
    else {
        double x1 = (-b + sqrt((b * b) - (4 * a * c))) / (2 * a);
        double x2 = (-b - sqrt((b * b) - (4 * a * c))) / (2 * a);
        cout << " las raices son: " << x1 << " y " << x2 << "\n";
    }
}
