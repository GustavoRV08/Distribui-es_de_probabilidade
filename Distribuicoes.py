from math import factorial
from math import exp

def bernoulli(p, k):
    return pow(p, k)*pow(1-p, 1-k)

def geometrica(p, k):
    return pow(1-p, k-1)*p

def hipergeometrica(N, K, n, k):
    return (binomio(K, k) * binomio(N - K, n - k))/binomio(N, n)

def pascal(r, k, p):
    return binomio(k - 1, r - 1)*pow(p, r)*pow(1 - p, k - r)

def binomial(n, k, p):
    return binomio(n, k)*pow(p, k)*pow(1 - p, n - k)

def poisson(n, p, k):
    media = n*p
    return (exp(-media)*pow(media, k))/factorial(k)

def binomio(a, b):
    return factorial(a)/(factorial(a-b)*factorial(b))