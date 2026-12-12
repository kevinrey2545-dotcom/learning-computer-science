// add script to calculate hypotenuse from user-provided legs
#include <iostream>
#include <cmath>
int main() {
    int a;
    int b;
    std::cout << "ingrese el cateto a: ";
    std::cin >> a;
    std::cout << " ingrese el cateto b: ";
    std::cin >> b;
    double c = sqrt((a * a + b * b));
    std::cout << "la hipotenusa es: " << c << std::endl;
    return 0;
}
