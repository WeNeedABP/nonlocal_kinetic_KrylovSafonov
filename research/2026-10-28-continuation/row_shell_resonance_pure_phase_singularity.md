# Shell resonance forces purely singular adjoint occupation

Date: 2026-10-28. Author: `/root/audit_new`.
Status: complete auxiliary candidate; independent audit requested.
This is a direct strengthening of HLP/HLS's single-law construction.
It supplies no immutable spatial tag and no classical Holder counterexample.

## HPS1. A nonkinetic theorem with finite source or sink

Fix `0<sigma<2`, `0<lambda<Lambda`, and an integer `M>=3`. Put

    a=(lambda+Lambda)/2, e=(Lambda-lambda)/2, n_j=M^j,
    k(y,w)=a+e sum_(j>=1) cos(n_j y)
                               1_(1/n_j<|w|<2/n_j).

The shells are disjoint, so k is Borel, increment-even, and belongs to
`[lambda,Lambda]`. Let L be its nonkinetic generator on the circle of
period `2pi`, using real stable increments. Suppose mu is a nonnegative
finite measure on `(0,U) times circle` satisfying a forward equation

    partial_u mu=L^*mu+F                              (HPS1.1)

in distributions, where F is a finite signed measure. Then mu is
PURELY SINGULAR with respect to ordinary spacetime Lebesgue measure.
Local finiteness on compact interior time intervals gives the same
local conclusion by a time cutoff.

In particular this applies to the occupation of every actual weak
solution for k, for any initial law, and to finite-source/killed forward
laws. It also applies after adding an arbitrary bounded finite-rate
jump generator: its weak generator contribution is a finite measure,
so it can be included in F. No geometric-shell separation estimate
such as HLP's small D_M, stationarity, or Fourier covariance estimate
is needed. Strict contrast is essential because e must be positive.

## HPS2. The resonant constant and uniformly bounded high frequencies

Use HLP's notation

    c_sigma=integral (1-cos w)|w|^(-1-sigma)dw,
    Q(z)=integral_(1<|w|<2) (1-cos(zw))|w|^(-1-sigma)dw,
    Q_n(k)=n^sigma Q(k/n).

For any nonzero integer k,

    L exp(iky)=-exp(iky)
          [a c_sigma |k|^sigma+e sum_i Q_(n_i)(k) cos(n_i y)].

The series converges uniformly for fixed k, because disjointness gives
`sum_i Q_(n_i)(k)<=c_sigma |k|^sigma`. Define

    b_j(y)=-n_j^(-sigma) L exp(i n_j y).

The same-index shell supplies one constant term. Precisely,

    b_j=d+R_j,             d=e Q(1)/2>0,             (HPS2.1)

where R_j is a uniformly convergent trigonometric series whose
coefficient l1 norm is bounded by a constant independent of j. Every
frequency appearing in R_j has absolute value at least
`(1-1/M)n_j`: the only removed zero frequency was `n_j-n_j`; the
remaining ones are `n_j`, `2n_j`, and `n_j+/-n_i` with i different
from j. It follows that

    sup_j ||R_j||_infinity<infinity,
    integral f(y) R_j(y)dy ->0 for every f in L1(circle). (HPS2.2)

For the second assertion, the absolute value is bounded by the common
l1 norm times the supremum of the Fourier coefficients of f above
that frequency threshold. The Riemann--Lebesgue lemma makes that
supremum tend to zero. No probabilistic independence of frequencies
is being assumed.

## HPS3. Localizing a high-frequency test costs a lower order error

For a fixed smooth periodic phi and integer k>=2, evenness gives

    L(phi exp(iky))-phi L exp(iky)
      =exp(iky) integral [ (1/2)cos(kw) delta_w^2 phi
                    +(i/2)sin(kw)(phi(y+w)-phi(y-w)) ]
                         k(y,w)|w|^(-1-sigma)dw.     (HPS3.1)

For `|w|<=1`, the integrand is bounded by

    C_phi Lambda [|w|^2+|w| min(1,|k w|)]|w|^(-1-sigma).

For large w it is bounded by an integrable constant times the stable
tail. Splitting the small integral at `1/k` proves a uniform bound

    ||L(phi exp(iky))-phi L exp(iky)||_infinity
       <=C_phi Lambda B_sigma(k),                   (HPS3.2)

where `B_sigma(k)=1` for sigma<1, `1+log k` for sigma=1, and
`1+k^(sigma-1)` for sigma>1. In every case
`B_sigma(k)/k^sigma ->0`.

The same bound is uniform for a smooth compactly supported spacetime
test phi(u,y), using its uniform spatial derivatives. Test HPS1.1
with `n_j^(-sigma) phi(u,y) exp(i n_j y)`. The time derivative and
finite forcing terms are O(`n_j^(-sigma)`), while HPS3.2 makes the
product error vanish. Thus

    integral phi(u,y) b_j(y) mu(du,dy) ->0          (HPS3.3)

for every smooth compactly supported spacetime phi.

## HPS4. The absolutely continuous part must vanish

The b_j are uniformly bounded. Smooth test density in L1(mu) therefore
extends HPS3.3 to every bounded Borel test supported in a compact
interior time interval. Decompose

    mu=rho(u,y) du dy+mu_s,

and choose a Borel set A carrying the absolutely continuous part and
having zero mu_s mass. Use a test `1_A zeta(u)`, where zeta is any
nonnegative smooth interior time cutoff. By HPS2.1,

    integral 1_A zeta b_j dmu
      =d integral zeta rho du dy
          +integral R_j(y)[integral zeta(u)rho(u,y)du]dy.

The bracket is an L1 function of y, so HPS2.2 makes the second term
vanish. HPS3.3 makes the left side vanish. Since d>0, rho has zero
mass under every such cutoff. This proves HPS1.

This step does not incorrectly infer that arbitrary weak limits of
singular measures stay singular. The oscillating measures are uniformly
dominated by the SAME finite mu, which is exactly what licenses the
L1(mu) approximation and the test supported away from mu_s.

## HPS5. An actual smooth-started kinetic law with purely singular phase occupation

HLS3 constructs an actual real-increment law Y for this k, started at a
smooth compact density whose periodization is Haar. The proof uses
finite Poisson interlacing and convergence on smooth tests; it supplies
the actual process needed here, not merely forward measures. HPS1
shows that its projected operational-time occupation is purely singular.
Choose a null Borel carrier N in `(0,A_T) times circle` for it.

Fix `T>0`, and apply HLP4's focal lift

    c(t)=T-t,
    tau(t)=integral_0^t c(r)^sigma dr,
    V_t=V_0+integral_0^t c(r)^(-1) dY_(tau(r)),
    X_t=Y_(tau(t))-c(t)V_t,                  0<=t<T,

with independent smooth compact V_0 density g. The actual deterministic
state coefficient is

    k_kin(t,x,v,w)=k(x+c(t)v,c(t)w),                  (HPS5.1)

and retains exactly lambda, Lambda and increment evenness. HLP4's
terminal-extension proof supplies a finite cadlag V_T and allows a
conservative continuation after T. The initial phase density is the
smooth compact density `h(x+Tv)g(v)` from HLS3.

For almost every physical time and path,

    (tau(t), (X_t+c(t)V_t) mod 2pi) in N.             (HPS5.2)

The time change is a C1 diffeomorphism with strictly positive derivative
on every compact interval inside `(0,T)`, so it preserves null-time
exceptions locally. The preimage of N under the map in HPS5.2 has
three-dimensional Lebesgue measure zero: at almost every t its y
section is null, and `(x,v)->x+c(t)v` has derivative one in x.
Fubini in x,v and then t proves the assertion. Consequently the
ENTIRE phase occupation `dt Law(X_t,V_t)` is purely singular on
`(0,T) times R^2`, not just a fixed positive singular component.

At the same time its spatial marginal has the ordinary density from
HLP4.4: `||p_T(t,.)||_infinity<=||g||_infinity/(T-t)` for t<T.
It is locally bounded away from the focal time and globally Lq for
every q<2 after the standard continuation. There is no contradiction:
the singular phase carrier is a velocity-dependent projection.

## HPS6. The finite-receiver resolvent obstruction is genuine

The same nonkinetic proof applies after any positive-time restart and
to finite-source or finite-sink forward equations. Under the focal
change of variables, any actual phase process with the coefficient
HPS5.1 produces the corresponding nonkinetic forward equation; on
compact preterminal strips the time change has bounded positive
Jacobian. Thus an absolutely continuous initial or injected phase
measure does not force a nonzero absolutely continuous future phase
occupation component for this coefficient.

In particular, if a finite original jump channel has a bounded mark
density J and the spatial occupation has density rho(t,x), its receiver
measure has phase density bounded by `||J||_infinity rho(t,x)` in the
receiving velocity. This receiver measure is absolutely continuous.
Nevertheless the conservative occupation after such jumps in this
model lies on the null phase carrier just established. A proof that
tries to propagate full phase AC from this finite-channel receiver
therefore needs an additional hypothesis, and cannot be justified by
stable bounds and a finite source alone.

This does not rule out spatial L1 or L2 arguments, and constructs no
all-time spatial tag. The direct shell-resonance proof is independent
of the more elaborate two-branch nonkinetic antecedent used in KES.
It strengthens HLP/HLS's single-law phase conclusion without changing
their high-Lp spatial threshold claims.
