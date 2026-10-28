# Exact coefficient–color covariance and a short-time payment obstruction

Date: 2026-10-28. Author: `/root/mixed_current/covariance_bound`.
Status: auxiliary derivation, author checked; independent review pending.
This is a scoped obstruction to direct payment of the **mixed** passive
current by the original color jump energy or by the square root of the
source defect. It is not an admissible counterexample to the repository's
Hölder problem, and it does not refute a vanishing-current theorem on one
fixed positive physical time interval.

Inputs read: FMC1–FMC5 in
`finite_scale_mixed_current_reduction_20261027a.md` (Git blob
`4ac0802eb21c33818c6fdd9ceff8503a959f1e82`), NBM1–NBM5 in
`near_binary_uniform_microscopic_copy_budget_20261027a.md` (blob
`fb6d9edbeccc4dc30efbe578a274903e74ef5add`), and ISS1–ISS6 in
`stable_copy_interval_score_source_check_20261027a.md` (blob
`b9622a2d549f9a27696336b54724d206522d3da1`).

## MC1. An exact frozen-current formula

Let `O=Z+G_h`, where `G_h` is the standard reflected kinetic stable copy,
independent of the hidden prior. Write

    p(o)do=Law(O),       m(o)=E[F(Z)|O=o],
    a(o,w)=E[k(Z,w)|O=o],
    c(o,w)=E[F(Z)k(Z,w)|O=o]-m(o)a(o,w),
    dm(o,w)=m(o+(0,w))-m(o).

For each finite mark annulus the exact passive-current identity is

    T_k(h)=int p(o) int [2c(o,w)dm(o,w)
                              -a(o,w)dm(o,w)^2] nu_sigma(dw)do. (MC1.1)

Indeed

    [2F m(o+w)-m(o+w)^2]-[2F m(o)-m(o)^2]
             =2(F-m(o))dm(o,w)-dm(o,w)^2,

and conditional expectation gives (MC1.1). For the full even stable
kernel, take symmetric mark cutoffs and pass using the centered
second-difference form. MC1.1 is therefore understood with that symmetric
limit when its first term is not absolutely integrable separately.
The original definition in FMC1 is unambiguous and finite at every fixed
positive copied horizon by its relative second-derivative bounds.

If `F=I` is binary on the hidden prior and `m=P(I=1|O)`, put
`a_i(o,w)=E[k(Z,w)|O=o,I=i]` wherever that conditional event has positive
probability. Then exactly

    c(o,w)=m(o)(1-m(o))[a_1(o,w)-a_0(o,w)].             (MC1.2)

In particular, if `lambda<=k<=Lambda`,

    |c(o,w)|<= (Lambda-lambda)m(o)(1-m(o)).             (MC1.3)

The coefficient is sharp: take `k=lambda+(Lambda-lambda)I` at the mark
under consideration. This is a conditional information quantity; it is
not a color-jump energy. If instead `E|F-I|<=delta`, the comparison with
the binary covariance has integrated error at most

    int p |Cov(F,k|O)-Cov(I,k|O)| <=2(Lambda-lambda)delta. (MC1.4)

To prove this, subtract the constant lambda from k, use the triangle
inequality in the two terms of conditional covariance, and integrate.
No regularity of k or density of the hidden law is needed.

## MC2. Frozen positive current despite identically zero jump energy

Fix `d=1`, `1<sigma<2`, a copied horizon `h_*=1`, and a stable-copy
amplitude `A>0`. Let `k_h` denote its full phase density. It is continuous,
strictly positive, vanishes at phase infinity, and has the relative
first/second derivative estimates of ISS. For completeness, nondegenerate
Fourier decay follows from

    int_0^h |eta-r xi|^sigma dr >=c_h |(xi,eta)|^sigma.

Strict positivity can also be seen by conditioning on the positive
stable subordinator in the Brownian-subordination construction: the
Gaussian phase covariance has positive determinant because the clock
has positive mass in two separated slope intervals. Its conditional
density is strictly positive everywhere. The Fourier bound supplies a
finite continuous density; averaging the Gaussian densities identifies
it with a strictly positive density. These facts also follow directly
from ISS1's two-sided positive profile.

Choose a smooth nondecreasing `F:R-> [0,1]` such that

    F(x)=0 for x<=-1,        F(x)=1 for x>=1,
    ||F'||_infinity<=1.

Such a profile exists: take a nonnegative smooth derivative of integral
one supported in `(-1,1)` with maximum at most one. Regard F as a phase
color independent of v. Thus, for **every** velocity jump multiplier,

    Gamma_K F(x,v)=0.                                    (MC2.1)

For `0<alpha<1` and the kinetic phase metric of NBM,

    |F(x)-F(y)|<=min(1,|x-y|)
                  <=|x-y|^(alpha/(1+sigma))
                  <=d_k((x,v),(y,w))^alpha.              (MC2.2)

The sharp Hölder prefactor is exactly one, uniformly as alpha decreases.

For M>0 take the four-atom prior with mass 1/4 at each point

    z_0=(-2,0),     z_1=(2,0),
    z_+=(-2,M),     z_-=(-2,-M).

The labels are 0,1,0,0, respectively. In particular the near-binary
error is exactly zero. Write `m_M` for its copied posterior and set

    A_M(w)=int k_1(g)[m_M(z_0+g)^2
                                 -m_M(z_0+g+(0,w))^2]dg. (MC2.3)

This is the passive utility increment at the hidden state z_0, whose
color is zero. At each fixed g, as M increases,

    m_M(z_0+g) -> k_1(z_0+g-z_1)
                   /[k_1(g)+k_1(z_0+g-z_1)],
    m_M(z_0+g+(0,M)) ->0,
    m_M(z_0+g-(0,M)) ->0.                               (MC2.4)

For the second and third limits, the matching anchor contributes the
fixed strictly positive denominator term `k_1(g)/4`, whereas the sole
label-one numerator tends to zero at infinity. For the first limit both
anchor densities vanish. Bounded convergence therefore gives

    lim_(M->infinity) A_M(M)
     =lim_(M->infinity) A_M(-M)=c_*>0,                   (MC2.5)

where c_* is the integral of the strictly positive square in the first
line of (MC2.4) against k_1(g)dg. Fix one sufficiently large finite M.
Continuity in w provides an even compact mark set E, disjoint from zero,
containing small intervals around M and -M, on which `A_M(w)>c_*/2`.
Choose an even smooth bump `0<=beta<=1`, supported in E, not identically
zero. Choose also a smooth compactly supported phase bump `0<=chi<=1`
equal to one at z_0 and zero at the other three atoms. Put

    k(z,w)=lambda+Delta chi(z)beta(w),     Delta>0.       (MC2.6)

Choose lambda>=A. This is a smooth, increment-even, stable-comparable
**residual** multiplier with ellipticity pair `(lambda,lambda+Delta)`.
The full actual multiplier will be `k_tot=A+k`; thus subtracting exactly
the copy's additive amplitude A leaves k and retains a positive lower
bound. Its residual passive current at h=1 is

    T_k(0,1)=lambda T_1(P_M,F;1)
                  +(Delta/4) int beta(w)A_M(w)nu_sigma(dw). (MC2.7)

The baseline current T_1 is finite. Its sign is nonpositive by (MC1.1)
with a constant multiplier and c=0, though only finiteness is needed.
The coefficient of Delta is strictly positive. Choose a sufficiently
large, but finite, Delta once and for all. Then

    T_k(0,1)>0,       E Gamma_K F(Z)=0,
    E |(v partial_x+L_K)F(Z)|=0.                        (MC2.8)

The last identity holds because all four spatial atoms lie on plateaus
where F'=0. Thus an instantaneous mixed-current upper bound tending to
zero with the full color-jump energy and the instantaneous source is
false even with an exact binary prior and the sharp modulus (MC2.2).

All parameters, the prior, and F in this example can be fixed while
alpha tends to zero in (MC2.2). What is absent is the required near-binary
actual evolution on a fixed positive physical time interval. The example
therefore cannot be substituted for the target's failure sequence.

## MC3. Actual short-time realization and its sharp scale limitation

The preceding construction does have a literal actual evolution. Use
additive symmetric stable velocity noise of multiplier lambda+A and add
the finite jump channel `Delta chi(z)beta(w)nu_sigma(dw)`. Independent
finite-rate proposals and acceptance chi(z) construct a conservative
Markov process exactly, with `X'=V`, no continuous velocity martingale
part, and zero symmetric-truncation drift. Its full multiplier is
`k_tot=A+k`, with k as in (MC2.6). The residual passive current T_k is
evaluated on this same full actual law. Start from P_M and retain the
initial binary tag I.

Use the same time-independent F. Its live source is

    g(t,x,v)=v F'(x),       Gamma_KF=0.                  (MC3.1)

Although g is not globally bounded in v, it is integrable under this law
because sigma>1. This is sufficient for the NBM/NCA integrated-source
interface used here; no global bounded-source target claim is made.

For all sufficiently small T, put `S_T=sup_(t<=T)|V_t|`. The usual
small-jump martingale/large-jump split gives

    P(S_T>R)<=C T R^(-sigma),       R>=2M+1.            (MC3.2)

The constant depends only on the now fixed upper stable bound and M.
The proof is elementary: split at R/2, use the stable tail to bound a
large jump, and apply the L2 maximal inequality to compensated jumps
below R/2; evenness removes their truncated drift. Therefore, for
R>=2M+1,

    E[S_T 1_(S_T>R)]<=C T R^(1-sigma),                 (MC3.3)

by integrating the tail; sigma>1 is used here.

If F'(X_t) is nonzero, then `|X_t-X_0|>=1`, because every initial x is
either -2 or 2. Since `|X_t-X_0|<=T S_T`, this implies `S_T>=1/T`.
Choose T so that 1/T>=2M+1. It follows that

    G_T:=E int_0^T |g(t,Z_t)|dt
          <=T E[S_T 1_(S_T>=1/T)]<=C T^(1+sigma),
    sup_(t<=T) E|F(X_t)-I|<=G_T,
    E int_0^T Gamma_KF(Z_t)dt=0.                        (MC3.4)

The second line also follows pathwise by integrating F'(X_t)V_t.

At fixed positive copied horizons, the passive current is continuous at
the initial actual prior: `Law(Z_t)` converges weakly to P_M, the bounded
color is continuous, and the coefficient is smooth. Convolution gives
locally uniform convergence of p and q; positivity gives the same for
their posterior quotient. The copy's relative first/second derivatives
bound all centered utility increments by
`C min(|w|^2,1)` uniformly for h in a compact neighborhood of 1.
That bound is integrable against nu_sigma. Tightness of the hidden law,
followed by the copy's probability tail, pays the remaining phase tails.
Dominated convergence proves joint continuity in (t,h) at (0,1).

Consequently there are fixed `eta>0,c>0,T_0>0` such that

    T_k(t,h)>=c for 0<=t<=T_0, 1-eta<=h<=1+eta.

In particular, for every 0<T<=T_0,

    int_0^T int_(1-eta)^(1+eta) [T_k(t,h)]_+ dhdt
                                      >=2 eta c T.     (MC3.5)

This current occupies a fixed **macroscopic copied horizon**. Combining
(MC3.4) and (MC3.5) refutes any universal estimate of its form

    integrated mixed positive current <=C G_T^theta

with a T-independent C and `theta>1/(1+sigma)`, even when the full
original jump energy is zero and the sharp near-binary modulus holds.
In particular the square-root payment `C sqrt(G_T)` fails for sigma>1.
Adding a term proportional to T, or allowing constants that diverge as
T decreases, changes the assertion and is not refuted.

Equivalently take `alpha=T^(1+sigma)` in the sharp modulus and the
near-binary/source bounds. The physical interval then shrinks with alpha.
This does **not** disprove an o(1) mixed-current conclusion on one fixed
physical time interval: (MC3.5) itself tends to zero. It instead supplies
a concrete failure test for proposed direct energy/source estimates and
shows why a macroscopic mixed reveal term cannot be silently identified
with the already paid live-color cross term.

## Remaining obligation

No fixed-time near-binary actual-law macroscopic estimate has been proved
or refuted here. A successful argument must use propagation over a fixed
time interval, spatial-label geometry, or another actual-evolution input
beyond the pointwise original color energy and a square-root source
payment. The target remains unresolved.
