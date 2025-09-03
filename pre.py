import matplotlib.pyplot as plt
import numpy as np 
import pre 
## Parametros 

N = 100_000 # N realizacoes

# Experimento 

U = np.random.uniform(0,4,N)
X = np.empty_like(U)

idx1 = U <= 1 ## 
idx2 = U > 1 ##

X[idx1] = np.random.uniform(0,2,idx1.sum())    # Uniforme 
X[idx2] = np.random.binomial(1,2/3,idx2.size) # Bernoulli(2/3)

## Calculos

dx = 0.01
xs = np.arange(-0.5,2.5,dx)
pdf_X_teo = (xs <= dx) * (dx < xs)
pdf_X_sim = pre.hist(X,xs)

cdf_X_teo = (
     (0)   *  (xs < 0)
    
   + (1/4 + (1/8)*xs) * (0 <= xs)*(xs< 1)
   + (7/8 + (xs - 1)) * (1 <= xs)*(xs < 2)
   + (1)              * (2 <= xs)
)
cdf_X_sim = np.cumsum(pdf_X_sim) * dx

plt.subplot(2,1,2)
plt.plot(xs,cdf_X_sim)
plt.ylim(-0.1,0.6)
plt.xlabel("$x$")
plt.ylabel("$f_X(x)$")
plt.grid()

ev_X_teo = (3/4)
ev_X_sim = np.mean(X)

print(f"Sim :E[x] = {ev_X_sim:g}")


# Saida

plt.subplot(2,1,1)
plt.bar(xs,pdf_X_sim,width=0.8*dx)
plt.plot(xs,pdf_X_teo)
plt.ylim(-0.1,0.6)
plt.xlabel("$x$")
plt.ylabel("$f_X(x)$")
plt.grid()
plt.show()


