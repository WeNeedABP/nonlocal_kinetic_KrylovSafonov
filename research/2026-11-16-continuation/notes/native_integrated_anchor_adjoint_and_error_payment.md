# Integrated anchor adjoints pay the native error without a pointwise weight quotient

Date: 2026-11-16 UTC. Author: `/root/native_current`.
Abbreviation: **IAA**, version 1.
Status: written auxiliary proof; independent audit requested.
Scope: **d=1**, the existing FCL finite-physical-cutoff native laws,
and the normalized actual harmonic pair of HPC. This is not a proof of
the remaining sender-current sector estimate or the target theorem.

## 1. Exact inputs and conclusion

Fix the same native classical stage, original row q, physical cutoff
delta>0, literal source measures B_I, common reward, and Student ground
g used in FCL/HPC. Write sigma=2s in (0,2), nu(dw)=|w|^(-1-sigma)dw.
All actual future laws, original colors and physical receiving tails
are unchanged. The source times precede an anchor interval J=(A,B),
which in turn strictly precedes the common reward strip. Horizons are
at most H.

For each ground parameter e let u_i^e be HPC's complementary actual
harmonic values, so u_0^e+u_1^e=1. For immutable color I define

    beta_(I,I)=0, beta_(I,1-I)=1,
    E_i^e=u_i^e-beta_(I,i),
    p_i=eta+(1-2eta)u_i^e,
    b_(I,i)=eta+(1-2eta)beta_(I,i),                 (IAA1)

where 0<eta<=1/4. Thus |E_i^e|=u_I^e and p_i=b_(I,i)+(1-2eta)E_i^e.
Use the actual clipped reference field

    h_0(r,y,z)=eta+(1-2eta)U_delta(r,y,z), h_1=1-h_0.

Choose fixed 0<a<b<infinity and nonzero nonnegative smooth profiles

    kappa in C_c^infinity((a,b)),
    omega in C_c^infinity((A,B)),
    pi(e)=e kappa(e).                              (IAA2)

Normalizing the two finite profile masses is optional. Constants below
may depend on these fixed structural choices, as well as the original
parameter tuple and H. They are independent of the native classical
index, the physical cutoff delta and eta, except for the displayed
logarithmic factor.

Let L_eta=log((1-eta)/eta). In the actual-row part of SLC's logarithmic
current, use the exact profiles pi(e)omega(T), and split p as in IAA1.
Then the complete native-error contribution obeys

    |C_actual(E)| <= C(1+L_eta) d_delta.             (IAA3)

Here d_delta is the same pi-weighted native own-bit source budget as
FCL13; an equivalent larger fixed-profile budget is allowed. No inverse
physical-cutoff rate and no individual coefficient derivative occurs.
All true-anchor faces are retained inside the transformed weight.

This pays only the ACTUAL q(r,x,v,w) part of the native error. The
reference row q(r,x-(T-r)e,v+e,w) is not frozen under parameter changes,
so IAA3 does not estimate its native-error contribution.

There is also an order-one two-profile estimate for the pure-bit actual
current, proved in section 6. It bounds that current by an entropy with
strictly larger auxiliary profiles. It is not a closed Gronwall bound.

## 2. The annular positive-shear profiles are compatible with both faces

This section explains why IAA2 need not discard the source floor.
The source ages u=T-s lie in one fixed compact interval [u0,u1] with
u0>0. GSL8 supplies compact spatial mass |x|<=R_x of each color at
every actual source time. Choose a compact target spatial interval Y
far enough to the left of [-R_x,R_x]. Then all shears

    e=(x-y)/u,   |x|<=R_x, y in Y, u in [u0,u1]

lie in one compact interval [a1,b1] contained in (0,infinity).
Choose a<a1<b1<b and kappa strictly positive on [a1,b1]. In GSL22
replace p_age(e) by pi(e). The same exact change of variables gives

    K_(pi,u)(x;y,z)
      =u^(-1) r_0(z+(y-x)/u) pi((x-y)/u) g(z)/a_0. (IAA4)

On compact receiving Y,Z this kernel has a positive lower bound,
uniform in the original compact x and the stated ages. Integrating
against any nonzero nonnegative omega preserves the common density
for both colors at the same physical source time. Consequently the
clipped opposite-bit relative entropies have a fixed positive coarse
floor: their pointwise sum is minimized at h=(1/2,1/2), where it is
2[log 2-H_bin(eta)]>0. Native p-to-bit errors are paid as in HPC4.

For the terminal face, fix the positive stable density p_age used in
GSL19--20. Compact support and boundedness give pi<=C p_age pointwise.
Also omega is bounded. The actual nonnegative terminal own-bit
integrand is therefore dominated by the previously paid full stable
average and its true-anchor time integral. FCL's fixed-stage cutoff
passage and HPC5 apply with a changed structural constant. The
source budget changes by a fixed bounded-ground comparison only.
No anchor beyond J or beyond the reward horizon is introduced.

## 3. Exact path pullback and the anchor domain

Pull the e-ground continuation back to the SAME original g-ground
physical path, using EGLP12. At time r, with actual state (x,v), its
source-prefix weight is

    W_r^e = g(v+e)/g(v) C_r(e),
    C_r(e)=exp(-int_s^r [V_e-V_0](ell,Z_ell) dell). (IAA5)

The original row and its physical cutoff are fixed in this formula.
The parameter e does not change the physical path. GPC2 and the
relative Student derivative bounds give, for k=0,1,2,

    |partial_e^k C_r(e)| <= C C_r(e),
    |partial_e^k E_i^e(r,x,v)| <= C u_I^e(r,x,v).   (IAA6)

The k=0 statement in the second bound is equality. The derivative
bounds are HPC10. The exponential C_r and its reciprocal are bounded
by constants depending only on H and the structural tuple. These
statements are uniform in e, delta and the native index.

At a fixed physical time r inside a source continuation, change the
true anchor to xi=(T-r)e. Since e>0,

    pi(e) de dT = kappa(e) de dxi,
    T>r iff xi>0,
    Y=(x-xi,v+e).                                  (IAA7)

Define for xi>0, extending the profiles by zero,

    psi_(r,xi)(e)=kappa(e)omega(r+xi/e),
    m_(r,xi)(e)=psi_(r,xi)(e) W_r^e.               (IAA8)

The anchor restriction is EXACTLY retained in omega(r+xi/e), and the
future restriction is exactly xi>0. No derivative in xi is used.
For every fixed xi>0 the function psi is a globally smooth compactly
supported function of e; kappa vanishes near e=0. Its nonzero support
has 0<xi<bH. Direct differentiation gives

    psi' = kappa' omega-kappa omega' xi/e^2,
    psi''=kappa''omega-2 kappa'omega' xi/e^2
             +kappa omega'' xi^2/e^4+2 kappa omega' xi/e^3.

Hence

    sup_(0<=r<=H) sum_(k=0)^2
       int_(xi>0) int_R |partial_e^k psi_(r,xi)(e)| de dxi
          <= C_(a,b,H,kappa,omega) < infinity.     (IAA9)

IAA9 is an absolute integrated bound. It does NOT assert a uniform
ratio of any derivative or generator to psi on a pinched slice.

## 4. Full-mark weighted L1 adjoint estimate

Freeze an actual physical state/path and set G(e)=g(v+e). Let a(w) be
any nonnegative bounded even multiplier, with bound A. It may be the
entire actual frozen multiplier q(r,x,v,w). Include the same indicator
1_(|w|>delta) when defining both operators below:

    L_a A(e)=(1/2) int a(w) delta_w^2 A(e) nu(dw),
    L_a^G F(e)=int a(w) G(e+w)/G(e)[F(e+w)-F(e)]nu(dw).

For every smooth compactly supported A,

    int G |L_a A| de <= C int G (|A|+|A''|) de.     (IAA10)

For |w|<=1 use
delta_w^2 A(e)=w^2 int_(-1)^1(1-|t|)A''(e+tw)dt,
and local translation comparability of G. For |w|>1, Tonelli and
the complete Student convolution give

    int_(|w|>1) G(y-w)nu(dw)<=C G(y).

The finite outgoing large-tail mass is also included. Restricting to
|w|>delta only reduces these absolute paired/tail bounds. Thus IAA10
has no delta dependence, and no physical receiving tail was deleted.

Conjugation gives

    L_a^G F = [L_a(GF)-F L_a G]/G,
    |L_a G|<=C G.

Consequently, putting A=GF,

    int G^2 |L_a^G F| de
       <=C int G (|A|+|A''|) de.                  (IAA11)

Now choose

    F_i=m E_i/G^2,
    A_i=G F_i=psi C_r E_i/g(v).

IAA6 and the product rule imply

    int G^2 |L_a^G(m E_i/G^2)| de
      <=C int (|psi|+|psi'|+|psi''|) W_r^e u_I^e de. (IAA12)

For parameters in the fixed compact [a,b], the positive quantity
W_r^e u_I^e is relatively comparable at different e, by EGLP's
fixed-state value comparison and exact prefix comparison. If it
vanishes at one parameter it vanishes at every parameter. Choosing
one compact interval on which kappa>0 therefore yields

    sup_(e in [a,b]) W_r^e u_I^e
       <= C int pi(e) W_r^e u_I^e de.              (IAA13)

Combining IAA9, IAA12 and IAA13 proves the pathwise, timewise estimate

    int_(xi>0) int G^2 |L_a^G(m E_i/G^2)| de dxi
       <= C int pi(e) W_r^e u_I^e de.              (IAA14)

This includes all zero-extension effects of BOTH original anchor
faces and of the shear support. There is no condition on a receiver
relative to those supports.

## 5. Application to the actual-row native-error current

At positive delta the exact finite-rate reversibility identity is

    int m E_i L_a^G phi_i de
       =int G^2 phi_i L_a^G(m E_i/G^2) de,          (IAA15)

where phi_i(e)=log h_i(r,x-xi,v+e). This is GPC14 with its complete
zero extension. The identity needs no derivative of phi_i. Its
absolute bound is ||phi_i||_infinity<=|log eta|<=C(1+L_eta).
IAA14 thus pays the absolute current at the fixed physical path/time
by C(1+L_eta)int pi W_r^e u_I^e de.

Integrate against the ORIGINAL g-ground law from each literal source,
then sum the colors. The exact pullback IAA5 and conditional
harmonicity give

    int B_I E^g[int pi(e) W_r^e u_I^e(r,Z_r) de]
      =int B_I int pi(e)rho_e(v_s) u_I^e(s,z_s) de
      <=d_delta,                                  (IAA16)

with the appropriate source cohort before r. Integrating r over its
actual interval costs at most H. This proves IAA3. Each source has
its original actual continuation; there is no renewal or substitution
of a reference law. Physical cutoff passage can be taken in FCL's
prescribed fixed-stage order after this uniform estimate is used.

## 6. A two-profile bound for the pure-bit actual current

Choose nonnegative smooth enlarged profiles kappa_big,omega_big with
supports still inside a positive bounded shear interval and the
true allowable anchor interval, and which are bounded below by a
positive constant on neighborhoods of supp kappa and supp omega.
This requires choosing the small profiles strictly inside the allowed
intervals at the outset. Define m_big by IAA8 with those profiles.

For the same frozen actual parameter operator,

    -G^2 L_a^G(m/G^2) <= C m_big                  (IAA17)

pointwise in e,xi and uniformly in r,v,delta and the native index.
Indeed, outside the positivity set of m, m/G^2=0 and its generator
is nonnegative, so the left side is nonpositive. On that set the
paired small-mark derivative estimate and finite large-tail estimate
used for IAA11 give an absolute bound C G(e)/g(v). The fixed compact
support, positive lower bounds of the enlarged profiles there, and
the bounded positive C_r show m_big>=c G(e)/g(v). This proves IAA17.
For clarity, the derivatives used here are absolute derivatives of
psi C_r/G, with e confined to the fixed compact support; they do not
divide by the pinching small profile.

Let D_beta(e,xi)=sum_i d(b_(I,i)|h_i(r,x-xi,v+e))>=0. Since the b_i
are constants in e and sum to one,

    sum_i b_i L_a^G log h_i = -L_a^G D_beta.

Apply IAA15 and then IAA17 to obtain

    C_actual,beta[small profiles]
       <= C int_(xi>0) int m_big D_beta de dxi,     (IAA18)

before the original-path and physical-time averages. The logarithmic
entropy floor enters only when comparing D_beta with D_raw(p|h):
their absolute difference is <=C(1+L_eta)u_I^e. Thus the right side
of IAA18 is bounded by the enlarged-profile raw entropy plus a paid
native error.

IAA18 does not bound the small-profile current by its OWN entropy,
and it does not estimate the reference-row current. An infinite
nested-profile argument with uniform constants is not supplied.

## 7. The exact surviving gate and the scope of the pinching test

With C_actual(p) and C_reference(p) denoting the two pieces of SLC's
sender current, IAA3 gives

    C_log = C_actual(b)-C_reference(p)
                    +O(C(1+L_eta)d_delta).          (IAA19)

The harmonic dissipation J_H still has its original p weights and
its REFERENCE row. It has not been replaced by a pure-bit version.
The target-sufficient strict sector bound remains unproved.

The GPC16 example is consistent with IAA9--14. If a pinched slice
has m_ell(e)=ell^4 phi((e-a)/ell), then

    int |(-Delta)^(sigma/2)m_ell| de
           =ell^(5-sigma) int |(-Delta)^(sigma/2)phi|,

whereas its mass is ell^5. The quotient can diverge like ell^(-sigma)
while the absolute defect is integrable over a family of small
slices. IAA14 improves the naive bounded-integrand argument by
using actual same-state parameter comparability of the NATIVE error,
so the integrated defect is paid linearly by d_delta. This does not
pay an order-one pure-bit term by the native budget.

Next executable action: test whether the reference-row term in IAA19
can be paired with the enlarged-profile entropy in IAA18 and the
positive J_H without moving the original law or losing either true
anchor face. Any such estimate must retain q(r,x-xi,v+e,w); IAA10
cannot be applied to it as a frozen e-independent multiplier.

## Source versions and verification level

- FCL v1, `research/2026-11-15-continuation/notes/spatial_finite_rate_hidden_shear_entropy_ledger_and_native_limit.md`,
  blob `c660ddcf041cbbd39a7383a1761c5e98a535857f`; matching audit
  `540c85143c4e219538c165671a4916a602a68ec5`.
- GSL v1, `research/2026-11-15-continuation/notes/spatial_ground_conjugated_galilean_shear_and_native_row_defect.md`,
  blob `03a0b2b480ae49193e12665f8cb1baeb61fc7044`.
- SLC v1, `research/2026-11-15-continuation/notes/spatial_grouped_native_entropy_and_sender_logarithmic_defect.md`,
  blob `b7d11f600e71b2d5593631cb3abecae6321cd117`; matching audit
  `72e5f9a2cab3ff726c66fb46f258f7df4065e637`.
- EGLP v2, `research/2026-11-15-continuation/notes/lag_ground_parameter_likelihoods_and_bellman_values_are_relatively_lipschitz.md`,
  blob `77029d4a3a9b56b062ee4f79836d209a49244a86`.
- GPC v1, `research/2026-11-15-continuation/notes/spatial_ground_parameter_bellman_curvature_and_anchor_faces.md`,
  blob `cccfb9bf65ab8da2851fd49f3b1b103db8136fc8`.
- HPC v1, `research/2026-11-15-continuation/notes/spatial_normalized_harmonic_ground_family_and_sender_current.md`,
  blob `16d369795f25e4801143796f7ab6a6264463c4d3`; matching audit
  `414111e6544b6102210e6c7fac1c88a786cbc2dc`.

The parent suggested testing the integrated pinched-layer debit rather
than inferring an averaged failure from GPC16. The annular source
selection, complete weighted L1 adjoint estimate, native-error payment
and two-profile inequality were derived here. This is a written proof
awaiting a version-specific independent audit, not formal verification.
