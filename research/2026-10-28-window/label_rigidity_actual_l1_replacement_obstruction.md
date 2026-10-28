# Actual-law L1 replacement can diverge despite small color budgets

Date: 2026-10-28. Author: `/root/label_rigidity`, from a construction
proposed by `/root/mixed_current` at `/root`'s request.
Status: complete explicit obstruction; separate audit requested.
The Fourier-measure obstruction below is independently reconstructed
using Cesaro means. This is not a counterexample to the classical target
or to the full two-anchor MRP/LSP construction.

## LRO1. Precise conclusion

Fix dimension one, 1<sigma<2, and 0<lambda<Lambda. There is ONE
deterministic increment-even multiplier k(w) in [lambda,Lambda], periodic
in log|w|, and ONE conservative actual kinetic law with this multiplier,
compact initial phase data, and X'=V, with the following property.

There are smooth periodic fields b_n(v) in [0,1] and alpha_n decreasing
to zero such that, uniformly over n,

    ||b_n||infinity <=C alpha_n,
    [b_n]_(C^(alpha_n)) <=C alpha_n,
    E TV(actual drift of b_n(V);[0,T]) <=C T alpha_n,
    E int_0^T Gamma_k b_n(V_t)dt <=C T alpha_n^2.       (LRO1.1)

They have one-color near-binary error E|b_n(V_t)-0|<=C alpha_n at all
times. Nevertheless, for ANY prescribed positive sequence A_n tending
to infinity, they can be chosen so that replacement by any one fixed
scalar stable multiplier c>0 satisfies

    E int_0^T |(L_c-L_k)b_n(V_t)|dt >=T A_n.            (LRO1.2)

Thus actual source variation, actual jump energy, boundedness and a
uniform small Holder modulus do not by themselves control the weighted
L1 generator replacement. The actual law and its coefficient are not
changed with n. Here L_c is c times the isotropic order-sigma generator;
c can in particular be chosen in [lambda,Lambda].

## LRO2. A single allowed kernel with a slowly oscillating multiplier

Write

    C_sigma=int_R (1-cos y)|y|^(-1-sigma)dy>0,
    C(tau)=int_R (1-cos y)|y|^(-1-sigma)
                                      exp(i tau log|y|)dy.

The integrand is absolutely integrable near both zero and infinity.
Dominated convergence makes C(tau) continuous, and C(0)=C_sigma.
Choose a sufficiently small fixed tau>0 with C(tau) nonzero. Put
a=(lambda+Lambda)/2 and choose 0<b<(Lambda-lambda)/2. Define

    k(w)=a+b cos(tau log|w|),  w!=0.                    (LRO2.1)

This is an even Borel stable multiplier with global logarithmic period
2pi/tau. For integer frequency n!=0, its positive characteristic symbol is

    psi(n)=int_R (1-cos(nw))k(w)|w|^(-1-sigma)dw
          =|n|^sigma[a C_sigma
                         +b Re(C(tau)|n|^(-i tau))].   (LRO2.2)

It lies between lambda C_sigma|n|^sigma and
Lambda C_sigma|n|^sigma. Let

    m(n)=C_sigma |n|^sigma/psi(n), n!=0,   m(0)=0.

For positive n, m(n)=M(log n), where M is a bounded positive smooth
nonconstant periodic function. Nonconstancy follows from C(tau)!=0 and
b>0. Its period is 2pi/tau.

## LRO3. The sequence m cannot be Fourier coefficients of a finite measure

This elementary fact is the load-bearing L1 multiplier obstruction.
If a finite complex measure mu on the circle had Fourier coefficients
mu_hat(n)=m(n), then dominated convergence applied to the normalized
geometric sum would give

    (1/N)sum_(n=1)^N m(n) ->mu({0}),                    (LRO3.1)

since (1/N)sum_(n=1)^N exp(-inx) tends to zero at every nonzero circle
point and equals one at zero, with absolute value at most one.

The same Cesaro averages do NOT converge for m(n)=M(log n). Indeed,
uniformly in the phase log N,

    (1/N)sum_(n=1)^N M(log n)
       -int_0^1 M(log N+log x)dx ->0.                  (LRO3.2)

To check this, first discard x<delta, whose integral and sum have absolute
value at most C delta+O(1/N). On [delta,1], the functions of x have a
common Lipschitz bound ||M'||infinity/delta, so their Riemann-sum error
tends to zero uniformly in log N. Then let delta decrease to zero.

Define the smooth periodic function

    H(s)=int_0^infinity exp(-u)M(s-u)du.

The integral in (LRO3.2) is H(log N). Differentiation and integration by
parts give H'+H=M. Hence H cannot be constant because M is nonconstant.
For every phase s, integers N_j nearest to exp(s+j*2pi/tau) satisfy
log N_j-(s+j*2pi/tau)->0. Thus H(log N) has at least two different
subsequential limits. This contradicts (LRO3.1). No finite measure with
the coefficients m exists.

## LRO4. Smooth tests with bounded actual source norm

Work on the circle with normalized Haar measure dv/(2pi). Let F_N be
the Fejer probability kernel,

    F_N(v)=sum_(|n|<=N)(1-|n|/(N+1)) exp(inv),
    f_N=F_N-1.

It is nonnegative with mean one, so f_N has mean zero and
||f_N||L1<=2. Define the real smooth trigonometric polynomial g_N by

    g_hat_N(0)=0,
    g_hat_N(n)=-f_hat_N(n)/psi(n), n!=0.                (LRO4.1)

Since L_k has symbol -psi, the exact equation is L_k g_N=f_N.
The lower symbol bound and sigma>1 give

    ||g_N||infinity <=C sum_(n>=1)n^(-sigma)<=G<infinity, (LRO4.2)

uniformly in N. For any fixed 0<beta<sigma-1, the inequality
|exp(inh)-1|<=C_beta |n h|^beta similarly gives a uniform global
C^beta bound. These statements also hold for the periodic extension
of g_N to the real velocity line.

The isotropic operator L_1 gives

    L_1 g_N=m(D)f_N=:H_N.

The norms ||H_N||L1 are unbounded. Otherwise the signed measures
H_N(v)dv/(2pi) would have a weak-star convergent subsequence of uniformly
bounded total variation. For every fixed integer n its Fourier coefficient
converges to m(n), because the Fejer coefficient tends to one for n!=0
and both zero modes vanish. The limiting finite measure would contradict
LRO3. Consequently, for every fixed c>0,

    ||(L_c-L_k)g_N||L1
       =||c H_N-f_N||L1 >=c||H_N||L1-2

is unbounded. No bound by the actual source L1 norm can hold.

## LRO5. Realization on one actual kinetic law

Let L_t be the additive symmetric Levy process with density
k(w)|w|^(-1-sigma)dw. Choose V_0 uniformly on [-pi,pi), independently
of L, put V_t=V_0+L_t, choose X_0=0, and set X_t=int_0^t V_s ds.
This is an actual conservative kinetic law with the exact fixed kernel,
zero symmetric-truncation drift and no continuous velocity martingale.
Its initial phase law is compactly supported. Modulo 2pi, V_t is Haar
uniform at every time, because independent addition preserves Haar measure.

For every periodic integrable H,

    E H(V_t)=int H(v)dv/(2pi).

In particular E int_0^T |L_k g_N(V_t)|dt<=2T. The periodic integration
identity for the even translation-invariant kernel is

    int Gamma_k g_N=-2 int g_N L_k g_N.

It follows by integrating L_k(g_N^2)-2g_N L_k g_N and using Haar
invariance. Therefore

    int Gamma_k g_N <=2||g_N||infinity ||f_N||L1<=4G.    (LRO5.1)

All tests are smooth and bounded for each N, so their actual jump
martingale formulas are legitimate; their derivative bounds need not be
uniform in N.

Choose C_*=G+1 and b_(alpha,N)=alpha(C_*+g_N). For sufficiently small
alpha this lies in [0,1] and has norm at most (2G+1)alpha. For
0<alpha<=beta its global C^alpha seminorm is <=C alpha: use the uniform
C^beta estimate for |v-w|<=1 and the uniform sup bound otherwise.
Its actual drift is alpha f_N(V_t)dt, and its actual jump energy is
alpha^2 Gamma_k g_N. This proves every bound in (LRO1.1), uniformly in N.

Finally choose any alpha_n decreasing to zero with alpha_n<=beta and
the stated range restriction. Unboundedness in LRO4 permits N_n so that
||(L_c-L_k)g_(N_n)||L1>=A_n/alpha_n. Haar stationarity gives exactly
(LRO1.2) for b_n=b_(alpha_n,N_n). Constants are annihilated by both
generators, so the added range shift does not affect this conclusion.

## LRO6. Exact scope

The construction supplies a deterministic log-periodic kernel, one actual
law, and smooth fields with vanishing actual source variation and jump
energy, yet arbitrarily large weighted L1 isotropic replacement error.
It therefore refutes an estimate using ONLY those single-color budgets,
even when a small Holder seminorm and compact initial phase law are added.

It does not supply a nontrivial binary initial tag, both sharp profile
anchors, or an exact immutable spatial label. Its classical source has
a controlled ACTUAL-law L1 norm, not a uniform pointwise L_infinity norm:
||f_N||infinity grows with N. Thus it is neither a classical target
counterexample nor a refutation of an estimate that also uses the full
two-anchor or structural profile constraints. Log-periodic coefficients
may themselves belong to a valid proper-class Holder theorem. The
obstruction concerns this particular weighted replacement step.
In particular it does not refute choosing the deterministic increment
profile k itself as the reference; that choice has zero replacement
error in this example.
