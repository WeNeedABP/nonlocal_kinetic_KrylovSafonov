# Independent audit of NVO35 native velocity observers

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

CANDIDATE_VERSION: `notes/contact_native_velocity_observers_and_finite_matrix_source.md`,
exact Git blob **d4666281c91eec44d24b557481f79e5e53fc7c11**.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent complete reconstruction of
N1--N18 after reading the entire frozen source and its BVO35 antecedent
`72ae0e9d9b54803536b6d2fecfb458e43e7f9c50`. The reviewer did not author
NVO35. Prior collaboration supplied the underlying balanced-law setting;
this audit does not claim independence from that shared setting.

SCOPE_CHECKED_AND_NOT_CHECKED: compact velocity observers, actual-source
measure domination, exact transport commutator, local small-mark matrix,
original-field Taylor-remainder pairing, and their declared fixed-stage
limit order. No local kinetic equation, positive full phase diffusion,
posterior substitution, spatial observer payment, or communication claim
is included.

VERDICT: **NO_GAP_FOUND** in the written auxiliary scope.

ISSUES: no repair requested.

## 1. Observer domination and legal source localization

At `r=A h^(1/sigma)`, each polynomial observer and each required twofold
convolution has height at most `C r^(-d)` and support in `B_(2r)`.
On this support the fixed BVO Gaussian is bounded below by a positive
constant, depending on A and the shapes, times `h^(-d/sigma)`. Thus its
pointwise domination has constants independent of h and of derivatives
of G. Positivity permits restriction to `n|K0` before convolution.
The 3r source buffer covers all onefold and twofold receiving sources.
The actual source integral is on K1; the virtual continuation contributes
only its bounded mass `h P(auxiliary exit)` times the stated fixed-stage
supremum. No exterior material derivative was used.

## 2. The three scaling inequalities

For a unit vector e, evenness and zero integral of `D_ee phi` give

    D_ee SG=(1/2) int D_ee phi(w) delta_w^2 G dw.

The weight comparison is `|D_ee phi(w)|<=C r^(sigma-2)|w|^(-d-sigma)`.
This proves the matrix-norm Hessian estimate with a fixed dimensional
constant. For the first derivative, Cauchy--Schwarz with the stable
weight has second factor

    int |D_e phi(w)|^2 |w|^(d+sigma) dw = C r^(sigma-2).

Jensen and `phi(w)<=C r^sigma |w|^(-d-sigma)` give the final discrepancy
bound. These arguments require only the complete receiving values of G
and the displayed J_G,E_G, not a derivative bound on G in the constants.

## 3. Exact transport sign and neighboring observer

The normalizations satisfy

    c_(m+1)/c_m=(m+1+d/2)/(m+1).

Consequently

    D phi_(m+1,r)=-(d+2m+2) w phi_(m,r)/r^2.

Integration by parts yields the positive receiving first moment

    int w phi_(m,r)(w)G(v+w)dw
         =[r^2/(d+2m+2)] D_v S_(m+1,r)G.

On the other hand `Y` at the sender differs from `Y` at receiver v+w
by `-w.grad_x`. The negative first-moment contribution therefore moves
to the left with a PLUS sign in N9. Testing its absolute value against
u adds a second compact convolution of the ORIGINAL |YG| and is paid
by the same source domination. The cross derivative has not been
identified with a positive diffusion.

## 4. Matrix and label estimates

The angular integral over a Euclidean ball gives the structural
positive bounds for A_delta. Conditional averaging against the SAME
positive observed carrier preserves these bounds for B, including when
the source row is stored on a finite history extension. Its size is
`C(delta r)^(2-sigma)`. Multiplying N8 and using actual observer payment
cancels the r powers exactly, giving `C delta^(2-sigma) D_obs` for both
local curvature and quadratic gradient energy. Adding the already paid
material expression gives N14.

For N15 one can use

    |g_m-i|^2 <=2|G-i|^2+2|g_m-G|^2

at the observed source. The first term uses the explicitly additional
actual label budget and the bounded virtual error; the second is
`C r^sigma E_G` and is paid by D_obs. No label fidelity follows from
source action alone.

## 5. Most fragile step: signed Taylor duality without an inverse mesh

Taylor expansion is performed on phi, not on G or on the merely
measurable row. At each ORIGINAL sender, the paired collision leading
term is `A_delta:D^2 phi`. The fourth-order remainder is supported in
`B_(2r)` and has size

    C r^(-d-4) int_(|w|<=delta r)|w|^4 nu(dw)
       = C delta^(4-sigma) r^(-d-sigma).

This gives N17 against a fixed wider Gaussian. Integrating the same
constant-row semigroup over `[Lh,2Lh]`, with L fixed sufficiently large,
provides the required wider-Gaussian BVO minorant with a smaller positive
constant. No L depending on the stage or h is needed. The remainder
has zero velocity mass because both the paired forward collision and
the matrix divergence have zero velocity mass at each base.

For the native pairing, self-adjointness of the even observer gives
EXACTLY

    <R_delta,G>
      = int_(K0) [L_small^k(SG)-A_delta:D^2(SG)] dn.

The row remains at the original sender throughout this duality. The
first absolute value is bounded by `Lambda S J_G` using Jensen/Fubini
for the paired increment and then the FULL stable receiving integral.
Its integral is D_obs. The second is bounded pointwise by
`C delta^(2-sigma) J_G` using N8, and its integral is D_n. This proves
N18 without using the absolute remainder density or a fourth derivative
of G. In particular, the inverse-h factor in N17 is not silently
multiplied by a native label error. N18 does not supply a total variation
bound or an estimate against another posterior.

## 6. Limit order and surviving obstruction

The source compact, classical stage, and finite observer shapes are
fixed before h. All source suprema are then finite, and h may satisfy
`h B_*=o(alpha)` together with the earlier stagewise requirements. The
result is O(alpha) for the declared ORIGINAL-field actions, local matrix
energy, and signed remainder pairing. There is no uniform h selected
from structural source and height bounds alone.

The exact cross transport current and the difference between the
original/specified smoothed feature and a density posterior remain.
Neither is removed by this audit. The unrestricted target is unchanged.
