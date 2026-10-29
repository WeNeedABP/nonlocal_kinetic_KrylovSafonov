# A two-sided sign control pays the full absolute velocity curvature

Date: 2026-10-29. Author: /root/binary_current.
Status: proved auxiliary controlled-law reduction; independent audit requested.
This is a NEW-law construction with its own paid source. It is not an
original-law bound, a scalar generator identity, or a solution of the target.

Frozen dependencies read completely:

- MRP, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25;
- SMT, ../2026-10-28-window/entropy_approximation_sharp_martingale_thinning.md,
  cbf650921983414ad3e42c9a703d458b339f5169;
- BRS, binary_bounded_reservoir_reset_source_cost.md,
  3bf49b58db0d67a6d328049a7b42aff5c2bcff5f, BRS1--3;
- DJC, binary_full_diagonal_posterior_cross.md,
  bde5624368089bbfe6ccb7cc8af8fc031482a42b;
- EBD, coupling_exponential_bracket_diagonal_response.md,
  de2d30dfb8d0cb24d6e3c2110d5c013fa37af877;
- OLU, binary_original_law_spatial_tag_upgrade.md,
  dff516979027fa63cb85d0d789f7e5fd17514f06, for controlled-law compactness.

## TSC1. Finite-annulus control and exact negative curvature drift

Fix alpha and MRP's ORIGINAL law P, continuous sharp field U_alpha,
true square-integrable M_t=U_alpha(t,Z_t), and initially measurable bit I.
Write e_I=1-2I, nu(dw)=|w|^(-d-sigma)dw, and

    D_w U(t,z)=U(t,z+(0,w))+U(t,z-(0,w))-2U(t,z).

Fix c0=lambda/2. On an even finite annulus E_n={1/n<=|w|<=n}, change
the original predictable multiplier k to

    k_n^Q(t,w)=k_t(w)-c0 e_I sign(D_w U(t,Z_(t-)))1_(E_n)(w),
    sign(0)=0.                                         (TSC1.1)

This combines removal on tag-OUTWARD paired curvature with addition on
tag-INWARD paired curvature. It retains evenness and the FIXED bounds

    lambda/2 <= k_n^Q <= Lambda+lambda/2.              (TSC1.2)

The likelihood integrand is the finite-annulus ratio
b=(k_n^Q-k)/k, with |b|<=1/2. Its squared compensator rate has a finite
deterministic bound for each n. The localized stochastic exponential
has a uniform-in-localization L2 bound by Ito and Gronwall, and its
logarithm is finite. Thus it defines a true strictly positive finite-
horizon likelihood and an equivalent law Q_n, preserving the entire
initial tagged law. The constants of that likelihood may depend on n;
they are NOT used to transfer any original occupation estimate.

The new velocity truncation drift is still zero. Indeed the changed
row is even, so the finite-annulus first moment of its difference
vanishes. The full stable bounds TSC1.2, kinetic identity and absence
of a continuous velocity martingale are retained.

Apply the likelihood product rule to the EXACT unclipped M. Its
possible continuous martingale part has zero covariation with this
purely discontinuous likelihood. Since the change is finite, all
drift integrals are ordinary finite-annulus integrals. With
Y=I+e_I U_alpha(t,Z_t), the new-law decomposition is

    Y=Y0+N_n-A_n,
    A_n(t)=(c0/2)int_0^t int_(E_n)|D_w U_alpha(s,Z_s)|nu(dw)ds.
                                                           (TSC1.3)

The sign and the factor 1/2 follow by EVEN pairing of the raw field
increment. Under Q_n the profile growth and the stable maximal moment
bound make the localized identity a true integrable identity, for
every fixed n. No differentiability of U is needed.

## TSC2. New-law range and curvature estimates are uniform in the annulus

Choose once beta<min(1,sigma), and reduce alpha so the original spare
beta moment pays all fixed powers of the range envelope used below.
By TSC1.2, the NEW laws have a uniform maximal phase beta moment.
The exact deterministic MRP range bound consequently gives

    O_*:=sup_(t<=T) dist(U_alpha(t,Z_t),[0,1]),
    ||O_*||_(L2(Q_n))<=C alpha,                        (TSC2.1)

independently of n. This is obtained under Q_n itself from the original
deterministic field bound; it is not a likelihood transfer from P.

The unchanged initial law has E|Y0|<=C alpha. Taking expectations
in TSC1.3 and using Y_T>=-O_* yields

    E_(Q_n) A_n(T)<=C alpha,
    E_(Q_n) int_0^T int_(E_n)|D_w U_alpha|nu(dw)dt
                                                  <=C alpha. (TSC2.2)

The constants depend on the fixed original structural parameters and
T, not on n or its potentially enormous jump rate. SMT's Tanaka proof
also yields O(alpha) clipped deficit, clipping-source variation and
clipped energy under every Q_n.

## TSC3. Coupled annulus limit at FIXED alpha

Take n to infinity BEFORE taking alpha to zero. Retain I, the complete
phase path, and the new predictable control measure with the fixed
interval TSC1.2. OLU3/MRP4 stable compactness supplies a joint limit Q
with the same initial tagged law, kinetic identity, no continuous
velocity covariance, and an actual even predictable multiplier in
TSC1.2. It is not asserted to equal the original k, or to be a
state-only coefficient before a separate spatial-tag projection.

For every fixed finite annulus E_m the functional

    C_m(t)=(c0/2)int_0^t int_(E_m)|D_w U_alpha(s,Z_s)|nu(dw)ds

is continuous under the relevant almost-every-time path convergence
after compact localization. The integrand is continuous in s,z,w;
the fixed annulus has finite measure. The same spare phase moment
gives uniform integrability as the localization is removed. Thus
TSC2.2 and then monotone convergence give

    E_Q int_0^T int_(R^d)|D_w U_alpha(t,Z_t)|nu(dw)dt
                                                   <=C alpha. (TSC3.1)

One can retain the compensator direction as well. For n>=m,
Y+C_m is a Q_n supermartingale, because its remaining decreasing
drift is A_n-C_m. Uniform integrability and the same fixed-annulus
passage preserve this supermartingale property under Q. In particular
Y itself is a class-D supermartingale. Write its Doob--Meyer
decomposition

    Y=Y0+N-A,       A0=0,       A increasing predictable.

The phase process has no predictable jumps, since its jump compensator
has a dt density; continuity of U implies the same for Y. Consequently
A is continuous. This can also be checked at its countable predictable
jump times: the conditional mean of a martingale jump is zero, while
the predictable A jump is known immediately before that time.

Uniqueness of the predictable finite-variation decomposition of the
supermartingale Y+C_m shows that A-C_m is increasing for every m.
The full integral in TSC3.1 is finite almost surely. Its cumulative
clock is therefore absolutely continuous, and increasing m proves

    A_t-A_s >=(c0/2)int_s^t int |D_w U_alpha(r,Z_r)|nu(dw)dr
                       for all 0<=s<=t<=T.             (TSC3.2)

Use rational endpoints first and then continuity. An additional
nonnegative limiting drift is allowed. Equality with the displayed
curvature clock, and pointwise convergence of the discontinuous
sign-selected coefficient, are NOT asserted.

The limiting law retains TSC2.1. Expectations in its decomposition give
EA_T<=C alpha. Thus both the source and the full unweighted ABSOLUTE
linear velocity curvature are paid on this ONE limiting actual law.

## TSC4. The decreasing source has a useful L2 bound

Integration by parts in A Y, first at bounded localizations, gives

    E A_T^2/2=E int_0^T Y_t dA_t-E[Y_T A_T]
             <=E A_T+2E[A_T O_*].                     (TSC4.1)

At the localizations the same O(alpha) expectation bound for A holds
by optional sampling and the negative overshoot. Since
||O_*||_2<=C alpha, the quadratic inequality in ||A_T||_2 yields

    E A_T<=C alpha,       E A_T^2<=C alpha.             (TSC4.2)

Fatou removes the localization. This does not claim the stronger
O(alpha) L2 norm available for the ORIGINAL clipping source in CSM;
the new decreasing source has L2 norm O(sqrt(alpha)).

The corrected process

    Mtilde_t=U_alpha(t,Z_t)+e_I A_t                    (TSC4.3)

is now a TRUE square-integrable martingale. Its jumps are exactly
Delta U_alpha, because A is continuous. The terminal near-bit error
satisfies E|Mtilde_T-I|^2<=C alpha, and I is initially measurable.
Hence the full martingale bracket and original field jump energy on Q
also satisfy

    E[Mtilde]_T<=C alpha,
    E int_0^T int |Delta_w U_alpha|^2 k_t^Q(w)nu(dw)dt<=C alpha.
                                                           (TSC4.4)

The possible continuous part of Mtilde is included in this bracket.

Applying the SMT Tanaka calculation to Y gives, for the SAME sharp
clipped field F,

    sup_t E_Q|F(t,Z_t)-I|<=C alpha,
    E_Q TV(B^F;[0,T])<=C alpha.                       (TSC4.5)

Its source is continuous predictable BV. These conclusions are
constructed under Q; they are not borrowed from the original law P.

## TSC5. The full live cross remains vanishing under this controlled law

Construct DJC's live posterior m_h using the actual Q prior and its
own coefficient k^Q. The prior-free score and sharp-modulus estimates
give the EBD readout transform N^read with

    E_Q exp(c sqrt(alpha)|N_T^read|)<=C,
    E_Q (N_T^read)^2<=C/alpha.                        (TSC5.1)

The signed jump integrand uses sign(Delta U_alpha). TSC4.3 supplies a
true martingale with exactly those jumps, so its product identity is
the same nonnegative full absolute cross integral as in DJC.

Here the extra terminal source A cannot be dropped. Put
W=|F_T-I|+A_T. By TSC4.2 and TSC4.5,

    E W<=C alpha,       E W^2<=C alpha.

For d=E W>0, the entropy of the density W/d satisfies

    E[W log(W/d)]
       <=E W^2+d log(1/d)<=C alpha log(e/alpha),       (TSC5.2)

using (W log W)_+<=W^2. The zero-d case is immediate. Entropy pairing
with TSC5.1, plus Cauchy--Schwarz for the O(alpha)-L2 overshoot, proves

    E_Q int_0^T int k_t^Q(w)|Delta_w F(t,Z_(t-))|
       int q_(T-t)(g)|Delta_w m_(T-t)(Z_(t-)+g)|dg nu(dw)dt
                    <=C sqrt(alpha)log(e/alpha).      (TSC5.3)

Thus the source correction does not reintroduce an unpaid terminal
layer in the live response. Every posterior and expectation here is
under Q, not under the pre-control original law.

## TSC6. Stronger scalar-action premise, and the exact unpaid bridge

For ANY bounded even comparison row c_t(w), TSC3.1 gives on Q

    E_Q int_0^T |(L_(k^Q)-L_c)U_alpha(t,Z_t)|dt<=C alpha. (TSC6.1)

In particular all fixed scalar stable multipliers have small action
difference on this ONE field. The operators in this formula are
absolutely defined in the even paired sense for Q-almost every time
and state, by the full absolute-curvature integral. This removes the
unbounded linear-action debt for this auxiliary controlled family.

It still does not identify its forward generator on arbitrary tests:

    L_(k^Q)^*rho = L_c^*rho + a small finite measure

has NOT been proved. Nor does it pay U's defect along a newly selected
scalar law. The original scalar replacement obstruction cannot be
invoked without checking the stronger absolute-curvature premise, but
the premise itself is not an automatic source-transfer theorem.

SFC applies to this actual Q family with its paid clipping source and
full cross TSC5.3. The two-anchor initial law is unchanged. Therefore,
on a fixed copied terminal diagonal, its residual coefficient current
still supplies the positive initial mixed uncertainty, up to
O(sqrt(alpha)log(e/alpha)), exactly as in DJC6. Its coefficient covariance
need not be a field increment. The fact that TSC3.1 is small does not
alone bound that covariance current.

A target-closing next theorem could exclude actual sharp two-tag
families satisfying TSC3.1--5.3, or prove a scalar comparison from these
precise premises. Such a theorem must retain their common continuous
sharp field, original two anchors, all stable jumps, and exact source;
it cannot replace them by generic source/energy data. No such final
comparison is claimed here.
