// add an script that checks if the user is an adult
#include <iostream>
#include <vector>
typedef std::string texto;
typedef int numero;
using vf = bool;
int main(){
    std::cout << "Hola, ingresa tu nombre: ";
    texto nombre;
    std::cin >> nombre;
    numero edad;
    std::cout << "Ingrese tu edad, " << nombre << ": ";
    std::cin >> edad;
    vf es_adulto = (edad >= 18);
    std::cout << nombre << " tiene " << edad << " años." << std::endl;
    if(es_adulto){
        std::cout << nombre << " es adulto." << std::endl;
    } else {
        std::cout << nombre << " no es un adulto." << std::endl;
    }
    return 0;
}
