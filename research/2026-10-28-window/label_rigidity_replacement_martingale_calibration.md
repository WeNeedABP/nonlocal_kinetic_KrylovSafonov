# The exact martingale condition changes the Fejer replacement example

Date: 2026-10-28. Author: `/root/label_rigidity`.
Status: explicit calibration delimiting the LRO obstruction.

Work in dimension one with 1<sigma<2, exactly as in LRO. Use LRO's ONE
deterministic log-periodic kernel, symbols psi(n), smooth
g_N, and actual additive kinetic law. Its stationary field
alpha(C+g_N(V_t)) has small actual source variation but is not itself a
martingale. The source maintains every high-frequency mode for the whole
physical interval. The following exact martingale modification behaves
differently.

Let P_s be the velocity semigroup with Fourier multiplier exp(-s psi(n)),
and define, for 0<=t<=T,

    U_(N,alpha)(t,v)=alpha[C+P_(T-t)g_N(v)].

The conditional expectation property gives
U_(N,alpha)(t,V_t)=E[alpha(C+g_N(V_T))|F_t], so this is a true bounded
martingale. Positivity and sup-norm contraction of P_s keep its range
in [0,C'alpha]. Its full martingale energy is O(alpha^2), and clipping
to [0,1] changes nothing for small alpha. The fixed uniform C^beta bound
is also retained, either by translation-semigroup contraction or by
the same Fourier estimate.

For any predictable scalar comparison c_t in a fixed bounded positive
interval, the pointwise Fourier expansion of (c_t L_1-L_k)P_s g_N is
bounded absolutely by the sum of
C |n|^sigma |g_hat_N(n)| exp(-s psi(n)), uniformly in its current scalar
value. No Fourier regularity of the state/history-dependent c_t is used.
Therefore Tonelli and psi(n)>=c |n|^sigma give

    E int_0^T |(c_t L_1-L_k)U_(N,alpha)(t,V_t)|dt
      <=C alpha sum_(n!=0) int_0^T
                  |n|^sigma |g_hat_N(n)| exp(-s psi(n))ds
      <=C alpha sum_(n!=0)|g_hat_N(n)|
      <=C alpha sum_(n>=1)n^(-sigma)
      <=C'alpha.                                        (RMC1)

This bound is uniform in N and does not even require Haar averaging.
It also holds for the bounded-jump version, whose symbols have the same
lower order-sigma bound at integer frequencies.

This calculation does NOT prove a general weighted replacement theorem
for variable coefficients or history-dependent laws. It does show that
the explicit LRO divergence disappears after imposing the true
martingale evolution on this additive example. LRO therefore refutes an
estimate based only on the listed source-variation, energy, and modulus
budgets; it does not dispose of an argument using the exact pre-clipping
profile martingale, the location/mechanism of the clipping source, or
the sharp ancient two-anchor constraints. Those remain genuinely extra
potential inputs for the unrestricted research route.
