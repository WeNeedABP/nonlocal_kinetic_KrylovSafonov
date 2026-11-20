# Every sublinear power controls a prescribed Gaussian-amplitude Fisher

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.

Status: new fixed-family observation theorem, dyadic corollary, and an
abstract summable-label-error extension. Independent audit requested.
The actual kinetic copy and source carriers must still be matched.

This follows the complete counterexample note
`mollification_gaussian_amplitude_band_spike_counterexamples.md`,
`34969583cbef43867c378adc178389e84dff8402`, independently audited at
`4927c0676a326a3523ef52bfd9e191a045e9792b`. That note rules out the
LINEAR fixed-band estimate. It does not rule out the sublinear powers
proved here.

Targeted source searches found the existing conditional Gaussian-score
legality in PRC-L v2,
`../../2026-11-13-continuation/notes/fixed_floor_posterior_legality_for_complete_ballistic_current.md`,
`1869d07b4d3dfd8eae17a05b2f88b0e8178f6049`, and the Gaussian
risk-moment estimates BGR27 v2,
`../../2026-11-17-morning-continuation/notes/alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
`bd492bf2be595774ac9e6634a668012f8a67462c`. Both complete sources
were reopened. The Gaussian posterior moment mechanism is inherited;
the application below is to ALL fixed amplitude derivatives and the
nonnegative band interpolation they imply.

## 1. Statement for a scalar heat amplitude

Let 0<=n<=p be finite measures on R^D, with M=p(R^D)<infinity. They
are fixed throughout the amplitude family. Let G_t have covariance
2t Id and set

    p_t=G_t*p, n_t=G_t*n, beta_t=n_t/p_t,
    V(t)=int n_t^2/p_t,
    F(t)=int p_t |grad beta_t|^2.                   (A1)

If M=0 every expression is zero. Otherwise p_t>0 at positive t.
For EACH 0<beta<1 there is a finite constant C_(D,beta), independent
of the measures and of t>0, such that

    t F(t)<=C_(D,beta) M^(1-beta)
                              [V(t/2)-V(2t)]^beta. (A2)

There are no latent moment, density, label-mass lower bound or posterior
floor assumptions. The endpoint beta=1 is false by the cited examples.
The label beta in the exponent of A2 is unrelated to the posterior
beta_t; the notation is kept only to match the proposed application.

The heat identity is exact:

    V'(t)=-2F(t),       0<=V(t)<=M.                  (A3)

In particular the bracket on the right of A2 is nonnegative.

## 2. Gaussian polynomial scores bound every fixed amplitude derivative

Write A=dn/dp, 0<=A<=1. Under the normalized p-prior, let
`Y=X+sqrt(2t)Z`, where Z is standard Gaussian and independent of X.
For each integer j>=0 there is a polynomial P_j of degree at most 2j
such that

    partial_t^j G_t(y-x)/G_t(y-x)
                         =t^(-j) P_j((y-x)/sqrt(2t)).        (A4)

The coefficients depend only on j,D. This follows by differentiating
the explicit Gaussian; no derivative of the prior is taken. Thus

    (partial_t^j p_t)/p_t=t^(-j)E[P_j(Z)|Y],
    (partial_t^j n_t)/p_t=t^(-j)E[A P_j(Z)|Y].        (A5)

Leibniz and the reciprocal rule show that the kth derivative of
`n_t^2/p_t` is a finite sum of p_t times products of the relative
scores in A5, with total derivative order k. Each product is bounded
in L1(p_t) by conditional Holder followed by ordinary Holder. Explicitly,
for J factors with orders j_l and bounded factors A_l in {1,A},

    int p_t prod_(l=1)^J |E[A_l P_(j_l)(Z)|Y]|
       <=M prod_(l=1)^J (E|P_(j_l)(Z)|^J)^(1/J).    (A6)

Every moment on the right is a genuine Gaussian moment. Therefore

    |V^(k)(t)|<=C_(D,k) M t^(-k),       k>=1.       (A7)

This is a scalar integrated derivative bound; it does not assert
pointwise uniform derivatives of the posterior.

For completeness, the first nontrivial calculation is

    V''(t)=2 int (n'_t-beta_t p'_t)^2/p_t
                       +int [2beta_t n''_t-beta_t^2 p''_t]. (A8)

The first term is bounded by the second moment of the Gaussian
amplitude score `(|Z|^2-D)/(2t)`, and the other terms by the L1 norms
of the second Gaussian derivatives. This directly gives A7 for k=2.

All differentiated integrands have the uniform local-in-t integrable
bounds supplied by A6. One can first use compactly supported priors,
differentiate there, and pass to arbitrary finite priors. Alternatively,
on a compact positive t interval, Gaussian polynomial tails give
uniform integrability outside large output balls, while p_t is bounded
away from zero on compact output sets. These facts justify the
derivatives and their continuity. No moment of X enters either argument.

## 3. A nonnegative interpolation argument on logarithmic amplitude

Fix t>0 and define on |u|<=log 2

    f(u)=t exp(u) F(t exp(u))=-(1/2)t exp(u)V'(t exp(u)).

It is nonnegative. A7 and the chain rule show, for every fixed m>=0,

    ||partial_u^m f||_infinity<=C_(D,m) M.           (A9)

Also, exactly,

    Delta:=V(t/2)-V(2t)=2 int_(-log2)^(log2) f(u)du. (A10)

Here is a self-contained interpolation proof. Fix an integer m>=1.
Choose a smooth compactly supported signed kernel eta_m on [-1,1]
with integral one and vanishing moments of orders 1,...,m-1. Such a
kernel is obtained by solving the finite moment system for polynomial
multiples of one positive smooth bump; its moment matrix is positive
definite. All its constants depend only on m.

For 0<delta<log2, Taylor's formula, A9 and the moment conditions give

    |f(0)-int eta_(m,delta)(u) f(u)du|
                                      <=C_(D,m) M delta^m.

Because f>=0, its signed convolution is at most its absolute-kernel
bound. Using A10,

    f(0)<=C_m Delta/delta+C_(D,m) M delta^m.         (A11)

Optimize delta at a fixed multiple of `(Delta/M)^(1/(m+1))` when
this fits inside the band. Otherwise Delta/M is bounded below by a
fixed positive constant and the m=0 bound in A9 supplies the same
conclusion. If Delta=0, continuity and nonnegativity give f(0)=0.
Thus

    t F(t)<=C_(D,m) M^(1/(m+1)) Delta^(m/(m+1)).     (A12)

Given beta<1, choose m with m/(m+1)>=beta. Since Delta<=M,
A12 implies A2. No claim is made that its constants stay bounded as
beta increases to one.

Already m=1 gives the particularly simple square-root estimate

    t F(t)<=C_D sqrt(M [V(t/2)-V(2t)]).              (A13)

It can also be seen directly: A7 bounds the log-amplitude Lipschitz
constant of f by C_D M, so a positive value f(0) occupies an interval
of length at least c_D f(0)/M. Its integral then pays f(0)^2/M.

## 4. Ordered anisotropic covariance families

The same proof applies to a fixed-prior Gaussian family G_(C(t)) of
covariance 2C(t), provided C(t)>0, C is smooth, C'(t)>=0, and for
every fixed k the normalized derivatives obey

    ||C(t)^(-1/2) t^k C^(k)(t) C(t)^(-1/2)||<=B_k.   (A14)

The Gaussian differentiation formula again has polynomial scores
with uniformly bounded coefficients at each fixed order. The exact
dissipation is now

    F_C(t)=int p_t grad beta_t^T C'(t) grad beta_t,
    V'(t)=-2F_C(t).                                 (A15)

Replace F by F_C in A2--A13, with constants also depending on the
finitely many B_k used. The positivity of C' is needed for the
nonnegative interpolation step, not just for derivative legality.
An arbitrary covariance family is not asserted to satisfy it.

For example, for any fixed a>0 the full kinetic Gramian

    C(t)=int_0^t s^(a-1) J_s J_s^T ds,
    J_s w=(s w,w),
    C(t)=[[t^(a+2)/(a+2),t^(a+1)/(a+1)],
          [t^(a+1)/(a+1),t^a/a]] tensor Id          (A16)

is positive definite for t>0 and has C'(t)=t^(a-1)J_tJ_t^T>=0.
Conjugation by `diag(t^(1+a/2)Id,t^(a/2)Id)` reduces A14 to fixed
positive matrices. Thus all the stated constants are structural for
this family, including a=2/sigma. This is a fixed full-phase prior
observed through the declared Gramian; it is not a claim that every
spatial-only projection can be put in that form.

A fixed additional positive convolution can be absorbed into the
initial measures. If there is an external parameter omega, each
family may have its own fixed prior and covariance satisfying uniform
A14. Integrating the potentials and dissipations over a FIXED finite
parameter measure preserves A7, A10 and the theorem with total mass
`M_total=int M_omega`. The averaging measure and the priors must not
change with the amplitude being differentiated.

## 5. Dyadic prescribed amplitudes have a sublinear total cost

On ONE fixed heat/covariance family set t_j=2^(-j)t_0, j=1,...,N.
Let Delta_j=V(t_(j+1))-V(t_(j-1)). The bands overlap only twice,
and telescoping gives

    sum_(j=1)^N Delta_j<=2M.

Apply A2 and Holder to obtain

    sum_(j=1)^N t_j F_C(t_j)
                       <=C_(D,beta) M N^(1-beta),   (A17)

for EVERY fixed beta<1. This is sublinear in the number of bands.
It is not a uniform finite sum at beta=1. The counterexamples explain
why that endpoint cannot be recovered by simply declaring the labels
fixed or the posterior bounded.

More generally nonnegative weights w_j give

    sum_j w_j t_j F_C(t_j)
       <=C M (sum_j w_j^(1/(1-beta)))^(1-beta),      (A18)

on a finite set of dyadic bands, with the same fixed-family premise.
These conclusions concern actual integrated observation information,
not a physical source whose prior changes unnoticed from band to band.

## 6. A precise summable-label-error extension

There is a useful way to preserve the dyadic statement when the
labels vary by an independently proved small amount. Let fixed
reference coloured measures be nu_0^*,nu_1^*, with total mass at most
M_*. At index j let nu_i^(j) be another pair, of total mass at most
M_bar, and suppose

    sum_i ||nu_i^(j)-nu_i^*||_TV<=epsilon_j,
    sum_j epsilon_j<=E_*<infinity.                  (A19)

For each index j, hold ITS OWN two measures fixed while varying the
covariance through the three amplitudes t_j/2,t_j,2t_j. Let V_j and
F_j be that family, and V_* the single reference family.

The homogeneous perspective `n_1^2/(n_0+n_1)` has partial derivatives
`-beta^2` and `2beta-beta^2`, of absolute value at most one. Positive
convolution contracts total variation. Thus, at EVERY amplitude,

    |V_j(t)-V_*(t)|<=epsilon_j.                     (A20)

The nonnegative frozen-label drop Delta_j of V_j satisfies

    sum_j Delta_j<=2M_*+2E_*.

Consequently A2 and Holder give

    sum_(j=1)^N t_j F_j(t_j)
       <=C M_bar^(1-beta) N^(1-beta)(2M_*+2E_*)^beta. (A21)

The same result holds after integration over a fixed external parameter
measure when A19 is an INTEGRATED total-variation bound and the total
mass bounds are interpreted on that measure. One first applies A2 to
each index's integrated family, then uses A20 and telescoping.

The new coherent square-root source window C17 in
`duality_characteristic_square_root_features_and_once_paid_current.md`,
`56f9d01231e3a51fda00c6efa620b396ecaf9e06`, provides errors of order
sqrt(t_j) for its PHYSICAL-trace feature measures, after their declared
physical-time/clock averaging. Such errors are summable. A21 records
exactly how that kind of estimate can enter a fixed-prior covariance
argument. It does not transfer the physical dt error to the operational
noise carrier a du, and it does not remove the velocity current of a
changing spatial projection.

## 7. Remaining kinetic interface

A17 or A21 could make a genuine copy loss sublinear in logarithmic
width, or make it vanish if a separately justified outer factor is of
order 1/N. That is a conditional application, not a proved target step.
One must verify that the required physical copy term is this conditional
Fisher with this actual carrier, that the covariance family is ordered,
and that coefficient labels or target labels are fixed or have the
stated paid error. A q-dependent coefficient feature, an altered parent
law, or an omitted projection current is not covered by this theorem.

The exact unrestricted target remains open. The positive result is the
all-prior sublinear amplitude bridge A2, its ordered-Gramian extension,
and the honest dyadic estimates A17 and A21.
