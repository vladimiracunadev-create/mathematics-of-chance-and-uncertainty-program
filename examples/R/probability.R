# R base: probabilidad exacta de intersección de conjuntos sintéticos.
n <- 10; k <- 3
p <- dhyper(0:k, k, n-k, k)
stopifnot(abs(sum(p)-1) < 1e-12)
print(p)
