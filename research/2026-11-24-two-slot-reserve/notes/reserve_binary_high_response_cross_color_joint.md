# High-response binary Euler mass is predominantly cross-color

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **BHC38**.
Status: proved static same-prior joint estimate, pending independent audit.
This does not prove the enhanced stable-current estimate or the PDE target.

## Scope and exact sources

Use QSE37 (source `ffc8eb9089f566b50757e9585d72eb0c371b3139`),
QPW37 (`c337495c490be8db08d030dac395896bb9bb237f`), and the
Gaussian exponential-moment argument in QDI37
(`01e4659df3a61311d5660120188aa93a86cf54b1`). All the following
objects use one finite prior mu, mass M, and its one fixed Gaussian
K=K_Gamma in phase dimension n. There is no posterior refitting.

The extra assumption in this note is EXACT binary completeness:
mu=mu_0+mu_1 with disjoint measurable color classes, and v_i=1 on
class i and zero on the other class. Thus the native gray mass is
zero. Set m=2/p, 0<p<=1/4, k>=1, c=(k+1)/k.
The source minimizers in QSE are s_i, and t_i=c s_i. On each active
class, QPW's maximum principle gives 0<t_i<=1. Zero color measures
are omitted.

Put

    P=K mu, A_i=K(t_i^m mu_i), R_i=A_i/P,
    B_i=K(R_i^(p-1)), C_i=t_i^m B_i,
    a_i=t_i^(m-1)B_i.

The normalized exact source equation is

    a_i=1+k(1-t_i) >= 1.                         (H1)

This source coverage is particular to the binary v_i=1 active
classes. It must not be asserted at a general fractional-simplex
point. Let Z=sum_i Q_k(v_i)-M. The exact normalization identity is

    Z=k sum_i int(1-t_i)dmu_i,   0<=Z<=M.         (H2)

The upper bound follows from Q_k(v_i)<=N_p(v_i)<=M and summing the
two slots. Consequently, for 0<b<1,

    sum_i mu_i{t_i<=b} <= Z/[k(1-b)].             (H3)

## The original source/output/base-source triple

Define the finite positive measures

    dTau_i(z,y,z')
      = t_i(z)^m K(y-z)mu_i(dz) R_i(y)^(p-1)dy
                   * K(y-z')mu(dz')/P(y).        (H4)

Their source/output marginal is the actual normalized Euler joint.
Their output marginal is P R_i^p dy, at most P dy. Their base-source
marginal is J_i(z')mu(dz'), where J_i=K(R_i^p)<=1. The base-source
conditional in H4 is the original Gaussian posterior, not the
colored Euler posterior. The source marginal is C_i mu_i.

Fix constants 0<a<b<1. Let E_i(a) be the event

    t_i(z)<=a  and  z' has the same color i as z.

The true source-response ratio is
chi_i=k(v_i/s_i-1)=k(c/t_i-1); thus t_i<=a is a definite
high-response sector chi_i/k>=c/a-1.

### Theorem H: quantitative cross-color allocation

Let delta=sum_i Tau_i(E_i(a)). Then

    delta <= Z/[k(1-b)] + M(a/b)^m.              (H5)

In particular, for fixed a<b, the same-color portion of this
high-response joint is O(M/k)+O(M exp(-c_(a,b)/p)). All other
mass of the high-response joint has an opposite-color base source.
The estimate uses actual Euler mass, not unweighted source mass.

### Proof

Split E_i by t_i(z')<=b or t_i(z')>b. On the first piece, the
base-source marginal bound J_i<=1 and disjointness of the color
classes give a total at most sum_i mu_i{t_i<=b}; H3 applies.

At a fixed output y, the ORIGINAL base posterior assigns mass

    int_{color i, t_i>b} K(y-z')mu_i(dz')/P(y)
                  <= A_i(y)/(b^m P(y))=R_i(y)/b^m.

Inserting this in H4 and using t_i(z)<=a gives

    sum_i Tau_i(E_i(a),t_i(z')>b)
       <=(a/b)^m sum_i int mu_i(dz)int K(y-z)R_i(y)^p dy
       <=(a/b)^m M.

This proves H5, with no finite-support or density assumption on mu.

## A compatible physical pair-noise bound

Write xi=Gamma^(-1/2)(y-z) and xi'=Gamma^(-1/2)(y-z').
For any fixed 0<lambda<1/4, the same Holder calculation as QDI T4,
applied to t_i<=1, proves

    int (a_i dmu_i) E_{rho_i} exp(lambda p|xi|^2)
                      <=M(1-4lambda)^(-np/4).     (H6)

Here rho_i=K(y-z)R_i(y)^(p-1)dy/B_i(z). Since C_i=t_i a_i<=a_i,
the left side controls the source-noise exponential moment of Tau_i.
For completeness, at a fixed y apply Holder in the ORIGINAL base
posterior to t_i^(m-1) exp(lambda p|xi|^2), with exponents
m/(m-1) and m. The first moment is R_i, yielding the power
R_i^(1-p/2). After multiplication by P R_i^(p-1), R_i^(p/2)<=1
and Jensen for exponent p/2 leave the genuine standard-Gaussian
moment (1-4lambda)^(-np/4). This is valid for measurable priors
by Tonelli and positive integrands.

On the union of same-color events E_i, integrating out z first
and using R_i^p<=1 gives the sharper base-noise bound

    sum_i int_{E_i} exp(lambda|xi'|^2)dTau_i
                        <=M(1-2lambda)^(-n/2).    (H7)

Indeed the restriction to base color i makes the sum of base
measures exactly at most mu K; the same base point is not counted
once for each color.

For a finite measure of event mass delta and a nonnegative random
quantity W, Jensen gives

    int_E W dTau <= delta log[(int_E exp W dTau)/delta].

Apply this to lambda p|xi|^2 using H6 summed over the two colors,
and to lambda|xi'|^2 using H7. Since p<=1/4 and
|xi-xi'|^2<=2|xi|^2+2|xi'|^2, there is a dimension-dependent C_n
such that

    p sum_i int_{E_i}|Gamma^(-1/2)(z-z')|^2 dTau_i
                   <= C_n delta log(e M/delta).   (H8)

The continuous value at delta=0 is zero; delta<=M because its
base-source marginal is bounded by mu. One can replace full
phase displacement by its orthogonal physical projection.
For fixed a<b and k>=2, H5 then yields the explicit bound

    p sum_i int_{E_i}|Gamma^(-1/2)(z-z')|^2 dTau_i
       <=C_(n,a,b) M[log(e k)/k
                         +(1+1/p)exp(-c_(a,b)/p)]. (H9)

The constants do not depend on the source support, source rarity,
Gaussian covariance, k, or native stage.

## Consequences and precise remaining obligation

H5-H9 rigorously exclude a particular failed allocation: a
macroscopic high-response Euler population cannot be assigned to
arbitrary same-color base sources while ignoring the other native
slot. At exact binary completeness, almost all of its mass is
cross-color, and the discarded same-color pair-noise has the
displayed explicit price.

These estimates do NOT establish the stronger W7 current bound.
They do not convert the cross-color source/output/base-source joint
into a positive receiving current, and H9's 1/k error is generally
too large to be hidden in W7's required Cp clock. The actual
source-dependent raw selector, full stable marks and deterministic
copy retain their separate obligations.

Next executable action: prove a reciprocal Gaussian finite-shift
inequality charging cross-color triple displacement to the literal
receiving penalty on the opposite color. If an approximation
discards the same-color portion, keep H9's price rather than
claiming an O(p) error. A different allocation may avoid that loss.

