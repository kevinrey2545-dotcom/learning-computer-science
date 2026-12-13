#include <iostream>
using namespace std;

int main() {
    double a, b;
    char op;
    cout << "Ingrese el primer número: ";
    cin >> a;
    cout << "Ingrese el operador (+, -, *, /): ";
    cin >> op;
    cout << "Ingrese el segundo número: ";
    cin >> b;
    cout << "--------------------------------" << endl;
    cout << "-          CALCULADORA         -" << endl;
    switch (op) {
        case '+':
            cout << "-Resultado: " << a + b <<"\n";
            break;
        case '-':
            cout << "-Resultado: " << a - b <<"\n";
            break;
        case '*':
            cout << "-Resultado: " << a * b <<"\n";
            break;
        case '/':
            if (b != 0) {
                cout << "-Resultado: " << a / b <<"\n";
            } else {
                cout << "-Error: División por cero no permitida." <<"\n";
            }
            break;
        default:
            cout << "-El operador ingresado no es válido." <<"\n";
    }
cout << "--------------------------------" << endl;
}
