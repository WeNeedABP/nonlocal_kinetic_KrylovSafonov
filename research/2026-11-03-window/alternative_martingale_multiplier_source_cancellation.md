# Signed broad arrival/death cancellation with the original martingale as multiplier

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete fixed-physical-test companion to BCM; audit requested.

The positive broad arrival and its true negative age-death cannot be
separated in the mixed population. Their signed work can be estimated
quantitatively even after multiplication by the ORIGINAL martingale,
without differentiating that martingale/profile. The remaining smooth
test is fixed in physical coordinates; an unpriced MC pullback is not
covered.

## MSC1. Exact population and test

Use BCM's original actual law, fixed bounded genuine source of rate
nu, normalized linear age Z_eta, and phase source

    Q_eta=A-D_eta,
    int F dA=nu^(-1)E sum_(source s<=T)F(s,Z_s_POST),
    int F dD_eta=E int_0^T Z_eta(t)F(t,Z_t)dt.

Here Z_t in the source arguments denotes the physical phase/history,
while Z_eta is the age weight; write b_eta(t)=eta Z_eta(t) for the
small cohort weight. Its exact differential is

    db_eta=-Z_eta dt+nu^(-1)dN_source.              (MSC1)

Let Y=U-I be an original square-integrable martingale minus its immutable
initial label. U is not clipped. It may be the genuine classical state
profile martingale, with its actual bounded forcing restored separately.
Set

    Delta_2=E|Y_T|^2,
    F_eta=eta Delta_2+nu^(-1)E[N(T)|Y_T|^2].        (MSC2)

Assume the displayed count/error correlation is finite; the estimate
retains it exactly. Let phi(t,x,v) be a bounded smooth compact-phase
test, C1 in t,x and C2 in v, vanishing near physical times 0 and T.
Let G phi=(partial_t+v.grad_x+L_K)phi be its actual predictable
generator. Stable upper bounds and the compact v support give uniform
bounds for |G phi| and for the jump-square density

    Gamma_K(phi)=int |phi(t,x,v+w)-phi(t,x,v)|^2 K_t(w)dw.

These constants depend only on phi and the structural upper row bound,
not on derivatives of U or on eta.

## MSC2. Exact signed product identity

Apply the semimartingale product rule to b_eta Y phi. At a true source,
the db_eta term uses the simultaneous POSTvalue of BOTH Y and phi.
All other physical jumps are retained in Y and phi. The time faces
vanish by the support of phi. Taking expectations yields

 Q_eta[Y phi]
   =-E int_0^T b_eta(t)Y_t G phi(t,Z_t)dt
      -E int_(0,T] b_eta(t-)d[Y,phi(Z)]_t.          (MSC3)

The bracket weight is the predictable PREweight b_eta(t-).
It does not include the newly born weight at that source jump.
The source term on the LEFT does include its actual POSTvalue.
This distinction is precisely the simultaneous-jump product rule.

The physical test has no continuous martingale part because X has
finite variation and V has no continuous martingale part. Therefore
its bracket with Y is the sum of actual jump covariances. Even if Y
has an additional continuous martingale part, that part contributes
no covariance here and only increases the positive bracket bound
used below. Localize first in count and martingale size. The finite
moment bounds below and the class-D bound for b_eta Y phi remove
the localizations; no future event is inserted into a compensator.

## MSC3. The two positive budgets

LAF/BCM9 gives

    E int_0^T Z_eta(t)|Y_t|^2dt<=F_eta.            (MSC4)

The predictable cohort-weighted martingale bracket satisfies the
separate bound

    E int_(0,T] b_eta(t-)d[Y]_t<=F_eta.            (MSC5)

Here is its chronology. The seed b_eta=eta exp(-t/eta) contributes at
most eta E[Y]_T<=eta Delta_2. A source at s contributes only at later
times t>s, with weight nu^(-1)exp(-(t-s)/eta)<=nu^(-1). Conditional
isometry at its TRUE POST stopping history gives

 E([Y]_T-[Y]_s | F_s)
       =E(|Y_T-Y_s|^2 | F_s)
       <=E(|Y_T|^2 | F_s).

Summing the actual source stops, then using conditional expectation,
gives nu^(-1)E[N(T)|Y_T|^2]. The source jump at s is excluded from
this new cohort's future bracket, exactly as b_eta(t-) requires.
Older cohorts still see that jump with their own proper weights.

For the smooth test, actual compensation and E b_eta(t)=eta give

    E int_(0,T] b_eta(t-)d[phi(Z)]_t
       =E int_0^T b_eta(t)Gamma_K(phi)(t,Z_t)dt
       <=C_phi eta T.                             (MSC6)

The compensator is the full original row; a marked non-even source
has not been removed and no new symmetric residual is assumed.

## MSC4. Uniform signed work bound without derivatives of U

By Cauchy--Schwarz, MSC4 pays the first term in MSC3 by

    ||G phi||_infinity eta sqrt(T F_eta).

Weighted bracket Cauchy--Schwarz, followed by expectation and MSC5--6,
pays the second term by sqrt(C_phi eta T F_eta). Thus for eta<=1,

    |Q_eta[(U-I)phi]|
                 <=C_(phi,T) sqrt(eta F_eta).      (MSC7)

In particular, if the actual source-count terminal error bound is
F_eta<=C Delta, the result is C_(phi,T) sqrt(eta Delta). If U is
uniformly bounded, F_eta is uniformly finite and the signed work
still tends to zero like sqrt(eta), independently of its derivatives.
An unbounded original profile needs its displayed actual terminal
moment/correlation budget; boundedness is not silently inferred.

For comparison, the same product with Y=1 gives the direct weak
source estimate

    |Q_eta[phi]|<=C_phi eta T                     (MSC8)

for the stated zero-time-face tests. With nonzero time faces, the
exact additional term is
E[b_eta(T)Y_T phi(T)]-eta E[Y_0 phi(0)], and it must be retained.
For MSC8 these faces are at most 2eta||phi||_infinity. For a general
martingale multiplier they may instead be bounded directly by the
actual terminal moments, e.g. E b_eta(T)^2<=eta^2+eta/(2nu).

If the deterministic original profile differs from U by a uniformly
bounded accumulated forcing error D_0, replacing U by that profile
in MSC7 adds at most 2T D_0||phi||_infinity, using both actual source
masses. Clipping U itself is never used as a martingale argument.

## MSC5. Precise limitation for the mixed-chart route

MSC7 quantifies the SIGNED cancellation of true broad arrivals and
true age deaths in the original-martingale gauge. It does not make
the positive arrival small, and it cannot be applied to that term
alone. It also differs from BCM9's separate nonnegative fidelity
bounds: the extra sqrt(eta) here comes from the actual cohort current
and its predictable bracket product.

A test pulled back from an eta-dependent MC chart generally has
derivatives containing the forward chart matrix and its pressure.
Those are not bounded by the fixed C_(phi,T) above. Likewise replacing
the actual-velocity multiplier U by U evaluated at an intermediate
receiving threshold changes the product identity. A lawful extension
must price those exact extra derivatives/threshold terms, with the
same true death source. No such extension or favorable EWR sign is
asserted here.

Exact sources:

- BCM, `alternative_finite_clock_broad_cohort_mixture.md`,
  `207d3b3f9874271190e66aa64703f9c5b06465f9`.
- LAF, `alternative_linear_age_original_profile_fidelity.md`,
  `b97bed3a45f1e921baa195ee582024fc0d9a3177`.
- The bracket calculation MSC5 and multiplier product MSC3 are
  reconstructed above for the original actual source chronology.
