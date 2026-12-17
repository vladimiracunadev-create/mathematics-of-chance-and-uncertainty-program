#include <iostream>
// Caso pequeño: número de subconjuntos de 3 elementos entre 8.
int main(){int n=8,k=3,r=1;for(int i=1;i<=k;i++)r=r*(n-i+1)/i;std::cout<<r<<"\n";return r==56?0:1;}
