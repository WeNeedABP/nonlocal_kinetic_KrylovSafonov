# One actual row with a smooth product source and locally non-L2 spatial occupation

Date: 2026-11-16 UTC. Author: /root. Identifier: SBO26, version 1.
Status: complete candidate; independent audit requested.

This concatenates the positive Fourier construction of LPF26. The new
point is that a later burst does not require its incoming distribution
to be Haar. Nonnegativity of ALL incoming phase characteristic values
allows the periodic frequency equation to dominate its Haar solution.
One Borel timewise row, rather than a family of different rows, then
has locally non-L2 spatial occupation from one fixed smooth product
source. This remains an adjoint occupation obstruction, not a bounded
classical solution counterexample to the authoritative Holder target.

## 1. Precise statement

Fix d=2 and sigma=1/4. There exist fixed 0<lambda<Lambda, one Borel
increment-even kinetic row q(t,x,v,w) between lambda and Lambda,
one smooth compact spatial probability density f_X, and one fixed
full smooth Student velocity density eta, with the following property.
The actual conservative FMP law starting from f_X tensor eta satisfies

    dt Law(X_t)(dx) is not in L2 on J times B_R(0)       (SBO1)

for every R>0 and every open time interval J containing T_*=3/4.
The interval may be intersected with (0,1). The row is in FMP's
GENERAL TIMEWISE Fourier-measure class with strict reserve, and it is
the constant baseline for t>=T_*. Neither fixed outgoing frequency
labels nor any original native near-bit package are asserted.

We interpret failure of L2 to include a measure without a density.
If a local density exists, its squared norm on the displayed set
is infinite. The source, row and law are each fixed once and for all.

## 2. Frozen periodic inputs and the source

Use LPF26's fixed parameters

    p=1/8, beta_-=1/320, beta_*=1/160, beta_+=1/128.

Choose its fixed sufficiently small c>0, its Mellin number
epsilon=1/R_(beta_*)(c) in (0,1), and put

    lambda=1-epsilon,       Lambda=1+epsilon,
    J_c(w)=componentwise nearest-integer rounding of c w/|w|^2.

Choose an odd rounding convention, so J_c(-w)=-J_c(w). Values on
rounding ties may be set by any Borel odd convention. The periodic
reference row on the 2pi torus is

    q_per(y,w)=1-epsilon cos(J_c(w).y).

In particular marks with J_c(w)=0 have multiplier 1-epsilon; they
are not silently deleted or changed to the baseline.

RPF3--4, with LPF's fixed exponents, give constants a,C>0 and

    T_N=max(1, log(2C/a)+(beta_+-beta_-)log(1+N))

such that the actual periodic law started from Haar has nonnegative
Fourier coefficients Phi^H_s(n), and

    Phi^H_s(n)>=a N^(-beta_+)
       whenever s>=T_N and N/2<=|n|<=N.                (SBO2)

Those statements use the positive, killed frequency chain, its
rounded-label Mellin barriers and its exact deterministic-time
extraction. Its accepted-step number is geometrically controlled.
They are actual-law Fourier identities, not a formal adjoint series.

For the source, take the fixed LPF density

    phi=1_([-pi,pi]^2)/(2pi)^2 * z,
    f_X=phi*phi_tilde,

where z is any fixed nonnegative smooth compact probability density.
Take eta(v)=C(1+|v|^2)^(-A) with A>d/2 and 2A-d>p.
Both Fourier transforms are nonnegative at EVERY real frequency:
fhat_X=|phihat|^2, and the Student transform is a positive gamma
mixture of Gaussian transforms. In particular the initial phase
characteristic function is real and nonnegative everywhere. The
Haar periodization of f_X is available but will not be needed for
the later bursts.

## 3. Positive incoming coefficients dominate the Haar solution

Let pi be ANY probability on the torus whose Fourier coefficients
are real and nonnegative. Its zeroth coefficient is one. Therefore

    pihat(n)>=1_(n=0) for every n in Z^2.               (SBO3)

For the periodic q_per evolution, the bounded characteristic
equation is

    Phi=G_pi+epsilon K Phi,

where K is positive and has norm at most one. G_pi(s,n) is stable
damping times pihat(n); hence G_pi>=G_Haar coordinatewise. The
absolutely convergent Neumann series, or subtraction of the two
exact actual-law equations, gives

    Phi^pi_s(n)>=Phi^H_s(n) for every s,n.              (SBO4)

No positivity of the signed difference pi-Haar as a spatial measure
is claimed. The order is solely coefficientwise on the COMPLETE
frequency lattice. Positivity of the exact frequency operator is
what preserves that order. A general initial law with complex or
negative Fourier coefficients would not satisfy this argument.

The same positivity holds on the full real phase-frequency space
for every original negative-cosine timewise row used below. FMP's
exact kinetic Duhamel equation is Phi=G+epsilon K_t Phi, with
K_t positive and norm at most one. The free term is nonnegative
when the incoming phase characteristic function is nonnegative
everywhere. Its convergent series proves

    Phi(t;k,ell)>=0 for all real k,ell,t.               (SBO5)

This is valid directly for the entire concatenated Borel row. It
does not require an induction through infinitely many endpoints.

## 4. The single Borel row and its actual law

For integers j>=1 put

    S_j=T_*-2^(-j-1),    T_j=T_*-2^(-j-2),
    H_j=T_j-S_j=2^(-j-2),
    N_j=ceil(exp(j^2)),
    M_j=ceil([ (1+sigma)T_(N_j)/H_j^(1+sigma) ]^(1/sigma)).

The disjoint half-open intervals [S_j,T_j) partition [1/2,T_*).
For t in this jth interval set a=T_j-t and define

    q(t,x,v,w)
      =1-epsilon cos( J_c(M_j a w). M_j(x+a v) ).       (SBO6)

Set q=1 off their union, including t=T_* and t>=T_*.
Endpoints T_j=S_(j+1) can be assigned the value of the next
interval; their values have no effect on the compensator.

Every row is increment-even and lies in [lambda,Lambda]. It is
Borel in all variables, and for each fixed t,w it is continuous
in the base (x,v). For a>0 it is represented by the symmetric
two-atom measure at the phase frequencies

    plus/minus (M_j J_c(M_j a w), a M_j J_c(M_j a w))

with multiplier -1. Outside the bursts use multiplier zero.
Thus FMP applies to this ONE general timewise Fourier-measure row
on the whole finite time interval, including its accumulation time.
It gives the actual conservative law, characteristic equation,
and Markov restart. There is no assumption that the statewise
derivatives or frequency labels are uniformly bounded in j.

The upper stable bound supplies one uniform actual moment bound

    E sup_(0<=t<=1)|V_t|^p + E sup_(0<=t<=1)|X_t|^p <= C.  (SBO7)

Here the fixed source has a finite p moment, p<sigma and p<1.
The usual stable maximal-tail argument uses the original even
row and its upper bound; it retains every physical jump and
does not condition on favorable feedback. In particular

    |Phi(t;k+u,0)-Phi(t;k,0)|<=C|u|^p                 (SBO8)

uniformly in t and k, and for t<=T_j

    |Phi(t;k,0)-Phi(T_j;k,0)|<=C|k|^p(T_j-t)^p.       (SBO9)

The latter follows from X_(T_j)-X_t=int_t^(T_j)V_s ds and SBO7.
It is used only when both times are in the same final subinterval
of the burst, and it needs no regularity of q in time or space.

## 5. Every burst attains the same frequency lower bounds

On [S_j,T_j], the actual projected process

    Y_t=M_j[X_t+(T_j-t)V_t] mod 2pi

has no deterministic transport term. Its jump is M_j(T_j-t)w.
The change of marks z=M_j(T_j-t)w gives exactly q_per in y and
the deterministic stable clock

    A_j(t)=M_j^sigma int_(S_j)^t (T_j-r)^sigma dr.

Its final clock is M_j^sigma H_j^(1+sigma)/(1+sigma)>=T_(N_j).
By SBO5 the incoming law of Y_(S_j) has coefficients

    E exp[i n.Y_(S_j)]
      =Phi(S_j;M_j n,M_j H_j n)>=0.                   (SBO10)

Its zeroth coefficient is one. SBO4 therefore applies even
though the law at S_j is generally not Haar or a product law.
At the focal endpoint Y_(T_j)=M_j X_(T_j), SBO2 gives

    Phi(T_j;M_j n,0)>=a N_j^(-beta_+),
                         N_j/2<=|n|<=N_j.            (SBO11)

Choose one fixed sufficiently small a1>0 and set

    delta_j=a1 M_j^(-1)N_j^(-1-beta_+/p).

For all sufficiently large j this is less than H_j/2. SBO9
then retains half the lower bound in SBO11 throughout the
actual physical time window [T_j-delta_j,T_j]. There are at
least c N_j^d lattice points in the selected annulus.

## 6. Fixed-ball localization and divergence

Fix R>0. Take a nonnegative nonzero psi in C_c^infinity(B_(R/2))
and chi=psi*psi_tilde. Then chi is nonnegative, supported in
B_R, and chihat=|psihat|^2 is nonnegative everywhere and bounded
below on some fixed ball about zero. As a literal finite-measure
identity,

    (chi Law(X_t))hat(k)
      =(2pi)^(-d) int chihat(u) Phi(t;k-u,0)du.         (SBO12)

The ENTIRE integrand is nonnegative by SBO5. By SBO8, restricting
to |u|<=a2 N_j^(-beta_+/p), with fixed small a2>0, gives on the
time and lattice ranges just established

    (chi Law(X_t))hat(M_j n)
       >=c_R N_j^(-beta_+(1+d/p)).                     (SBO13)

Suppose now that the occupation has a finite L2 density on a
neighborhood J times B_R of (T_*,0). For large j its final time
window lies in J. At almost every such time, chi times the
spatial density has fixed compact support. Periodization modulo
2pi has at most C_R nonzero translates, so Parseval implies

    sum_(k in Z^d)|(chi Law(X_t))hat(k)|^2
                  <=C_R ||rho(t,.)||_(L2(B_R))^2.      (SBO14)

The selected frequencies M_j n are distinct integer vectors.
Summing SBO13 squared and integrating over delta_j gives

    int_(T_j-delta_j)^(T_j) int_(B_R) rho(t,x)^2 dx dt
      >=c_R M_j^(-1)
          N_j^(d-1-2beta_+-(2d+1)beta_+/p)
      =c_R M_j^(-1)N_j^(43/64).                       (SBO15)

Since T_N<=C log(eN), sigma=1/4 and H_j=2^(-j-2),

    M_j<=C 2^(5j)(1+j)^8.

On the other hand N_j>=exp(j^2). The right side of SBO15
therefore tends to infinity. Every one of these integrals would
be bounded above by the assumed finite L2 norm on J times B_R,
a contradiction. This proves SBO1. The argument works separately
for each fixed R and J; the constructed row is independent of them.

## 7. Scope and relation to the target

This strengthens LPF's FAMILY obstruction to a single actual
timewise row with one fixed smooth product source. The failure
occurs at an interior time T_*=3/4, and q can be the constant
baseline afterwards. All receiving tails and original dynamics
are retained. A distributional formal cusp, an atomic initial
velocity, or a changing source is not used.

The result does not prove that the spatial occupation is singular
with respect to Lebesgue measure. It does not rule out a structural
L^(1+delta) bound with a sufficiently small contrast-dependent
delta. It does not provide a native immutable bit, receiving
fidelity, common harmonic field, or failure of colored overlap.
Most importantly, an adjoint concentration obstruction is not a
counterexample to the requested backward Holder estimate. The
saved authoritative target remains unresolved.

## Frozen dependencies and requested audit

- LPF26 v1, root_local_positive_fourier_product_column_obstruction.md,
  89f1761beb8b6e91c92177338718cc3c76fe5108: positive real Fourier
  source, full-frequency positivity, fixed-ball localization and
  the exact exponent 43/64. Its independent audit is in progress.
- RPF26 v1, fourier_rounded_mellin_modes_and_smooth_product_column_obstruction.md,
  dcc6037fe0d6a71ba4f88943ce7ebf8d87286e87; root audit
  54f58a03b546fed152e222804ae126569c18d1b0: the periodic actual
  frequency equation, Mellin comparisons and time extraction.
- FMP v1, f61c863c3375a4b1fafcf8c65dceda872340ddc6; audit
  0b02deaf61f031ad5797c7af79dff6864a9435e5: one actual Borel
  general-timewise law and the exact bounded characteristic series.

The new checks are coefficientwise domination from a NON-Haar
incoming law, validity of one Borel row across the accumulation,
the H_j-dependent clock, uniform real-frequency moment continuity,
and the divergence of the local norm within one fixed law.
