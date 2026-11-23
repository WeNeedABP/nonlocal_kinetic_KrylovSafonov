# Below order one, non-even auxiliaries pay full original height variation

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **SBV35**.
Status: finite-stage auxiliary-law strengthening for 0<sigma<1;
independent audit requested.

The ORIGINAL PDE row remains increment-even and satisfies the exact
saved target assumptions. Only a deliberately constructed auxiliary
velocity action is enlarged to allow non-even rows. Below order one,
these are genuine uncompensated finite-variation jump processes with
uniform stable bounds. Their extremal action sees individual first
increments, so the ranked source construction pays the full absolute
jump variation of the original height, rather than only paired curvature
or a squared feature increment.

One consequence is a structural FIRST MOMENT of the maximum original
height along the entire stopped operational path. This is stronger than
the earlier weak-L1 maximal-height probability bound. It still supplies
no receiving-height trace at a selected spatial meeting and no target
Holder theorem.

## 1. Scope, ancestry and the drift convention

Use the complete original nonnegative height and fixed-stage regularity
of RNA35,
`challenge_ranked_negative_actions_full_native_operational_resources.md`,
exact **dcd23163a52aac8d39c89447eb11e44046027a61**, independently audited
at **2e9f563b635e6f181dbea8461cf3abfce35fa0d3**. Its data come from
HSC35, exact **0e8249ad3d1424af7cec8284c31d0acd452aa368**. The variant
with independent physical Poisson observations uses PRR35,
`communication_poisson_ranked_residual_full_native_resources.md`, exact
**9861e7669b6f83a68d63b72edd59544cdb42fd6e**.

Throughout this note

    0<sigma<1,       nu(dw)=|w|^(-d-sigma)dw.

For an auxiliary row a(w), not necessarily even, its generator is
LITERAL and UNCOMPENSATED:

    L_a F(v)=int [F(v+w)-F(v)] a(w)nu(dw).             (S1)

There is no additional continuous finite-variation velocity drift.
This is not a claim of zero drift in the different convention that
subtracts grad F.w on |w|<=1. In that convention the compensating drift
is `int_(|w|<=1) w a(w)nu(dw)`, which need not vanish. Its absolute
integral is finite when sigma<1. All estimates below use S1 and the
actual uncompensated path, so this convention cannot be silently changed.

The older non-even-source note
`../../2026-11-03-window/alternative_noneven_source_tail_current_criterion.md`,
exact **a4c3740a7ce686928b5b23b52fee44c7bbeec7ea**, concerns marking one
non-even finite channel inside an unchanged even physical law. It was
read to check scope. It is not the non-even auxiliary action construction
or total-height-variation estimate below.

The extension of the one-sided power and the stronger maximal-height
consequence were independently checked in discussion with
`/root/contact_envelope`. The complete written finite-stage result here
is submitted for separate audit.

## 2. First-increment extremal algebra

Let F>=0 at every live source and every receiving velocity, with the
same C^1 material regularity, local C^2 velocity regularity and full
sub-sigma receiving growth as RNA/HSC. Define

    P1=int (F(v+w)-F(v))_+ nu(dw),
    N1=int (F(v+w)-F(v))_- nu(dw).                    (S2)

Both are finite and continuous on each legal fixed-stage compact.
At small marks, `|F(v+w)-F(v)|<=C_stage |w|` and sigma<1 makes
the absolute integral finite. At large marks use the complete receiving
growth exponent beta<sigma. These arguments also give the required
uniform receiving/operator moduli at the fixed stage.

If the ORIGINAL even row k satisfies lambda<=k<=Lambda and

    (Y+L_k)F<=C,       Y=partial_t+v.grad_x,

then its absolutely convergent integral gives the pointwise extremal
consequence

    YF+lambda P1-Lambda N1<=C.                       (S3)

If the original source was stated almost everywhere, continuity of
YF,P1,N1 extends S3 to the source compact. No measurable-row source
trace is used. Source evenness is preserved in the original equation;
it is simply not needed for the elementary lower bound S3.

Fix the same structural parameters as RNA:

    0<c<lambda,       0<eta0<lambda-c,
    M=Lambda-c,       eta1=lambda-c-eta0>0,
    0<kappa<1,        q_r,q_t>0.

The physical action is the constant EVEN reference Y+L_c, the kinetic
auxiliary action is Y+kappa L_c, and the pure velocity auxiliary rows
may now be any of a finite family a_I with eta0<=a_I<=M, without an
evenness constraint. Set

    R=eta0 P1-M N1,
    K=YF+kappa c(P1-N1),
    b=(Lambda-kappa c)/M,
    D=lambda-kappa c-b eta0
      =eta1+(1-kappa)c(1-eta0/M)>0.

Exactly as in RNA,

    D P1<=C-K-bR.                                    (S4)

For the comparator-only PRR variant, use instead
`K=(Y+L_c)F`; then its central identity becomes

    K+eta1 P1+R<=C.                                  (S5)

No paired second-difference identity is used in S2--S5. The equality
`L_c F=c(P1-N1)` follows directly from its absolutely convergent integral.

## 3. A finite action library with the full stable floor

At the fixed classical stage choose finitely many cells of a finite
mark annulus, now WITHOUT pairing opposite cells. Include all endpoint
coefficient choices on those cells, retain eta0 outside them, and let
R_J be the minimum of their literal S1 generators. Then

    0<=R_J-R<=e_J                                    (S6)

uniformly on the live compact, with e_J as small as desired.

Indeed, the pointwise minimizing coefficient is eta0 where the first
increment is positive and M where it is negative. Omitting the small
marks loses at most

    C_stage int_(|w|<epsilon)|w|nu(dw)
                         <=C_stage epsilon^(1-sigma).

For the omitted negative outer tail use `(F(v+w)-F(v))_-<=F(v)`.
Uniform continuity on the remaining finite receiver annulus pays the
finite partition. These are ordinary finite approximations to the
first-increment extremum, not deletion of any actual small or large
mark from the process.

Each constant action is explicitly the full symmetric eta0-stable
floor plus a finite-rate, possibly non-even, UNCOMPENSATED excess on
the finite annulus. It is therefore an actual Levy process. The rate
may grow with the finite library stage; the structural estimates below
do not depend on that rate or the annulus cutoffs.

## 4. Stable maximal estimates and nonaccumulation still hold

For any stopped interval of expected operational duration A, an actual
adapted uncompensated row bounded above by Lambda_* obeys

    P(sup |V-V_start|>r)<=C A r^(-sigma).              (S7)

To see this, split the actual marks at a fixed small multiple of r.
The probability of a larger mark is bounded by its compensated count,
`C A r^(-sigma)`. The sum of absolute sizes of the smaller marks has
expectation at most

    C A int_(|w|<=r)|w|nu(dw)
                         <=C A r^(1-sigma).

Markov's inequality proves the same tail for their total variation.
This proof uses no centering, martingale cancellation or evenness of
the actual auxiliary row. Conditional versions after a mode start
follow from the same predictable compensation. In particular the
usual sub-sigma maximal moments and large-box estimates remain valid.

Use RNA's exact hysteresis rule with its finite functions
`E_I=-L_(a_I)F-q_r` and `E_K=-KF-q_t`, and the same threshold gaps.
The finite action functions are continuous. Every nonterminal mode
change still requires a fixed-stage displacement r_delta>0. S7 and
bounded live kinetic drift give the same conditional positive
probability of a long mode or a true termination. RNA's conditional
Borel--Cantelli argument therefore excludes accumulation of switches.

All original source, velocity, spatial, height and calendar guards
remain TRUE whole-law exits. Complete receiving F values are stored.
The construction never clips F or replaces a large exit by a contact.

## 5. The ranked height, clock and first-increment resources

Replace RNA's P,N by P1,N1 everywhere in its Sections 3--5. Equations
S3--S6 are exactly the algebraic premises used there; S7 supplies the
construction estimate that previously used even rows. Thus its literal
stopped height ledger is

    E F_terminal
      +eta1 E int_physical P1 du
      +E int_auxiliary D_I du
          <=H0+C_p T=:K0,                              (S8)

where H0=E F_initial, D_I=-A_I F>0 during every held auxiliary mode,
and `C_p=C+q_r+3delta+e_J`. The kinetic auxiliary action has the same
cost q_t as in RNA. In particular

    E U_total<=T+K0/q_r.                               (S9)

The same physical bounds and ranking comparison with the held D_I
give the full operational estimate

    E int_0^U [P1+N1+|YF|]du<=C_*(H0+T),              (S10)

for delta,e_J<=1 and fixed positive structural costs. Constants are
independent of the native exponent, classical derivatives, height and
phase guards, action-library cardinality and annular cutoffs.

For an explicit check of the auxiliary estimate, RNA's inequalities
`K_-<=q_t+D_I+delta` and `R_-<=q_r+D_I+delta+e_J` inserted into S4
give `P1<=A0+A1 D_I`. Then
`N1=(eta0 P1-R)/M` gives the same bound on N1. Finally S3 bounds YF
above by C+Lambda N1, and the lower bound on K bounds it below by
`-q_t-D_I-delta-kappa c P1`. Integrating uses S8--S9. Thus S10 is
not merely a statement that an earlier squared-energy calculation
continues to hold.

The same bounded-live-survivor/nonnegative-terminal split as RNA
justifies true terminal limits and every unbounded receiving value.
No finite second moment of the full stable velocity or F is required.

## 6. Full path variation and a first moment of the maximum height

At sigma<1 the actual velocity has finite variation on every bounded
operational interval. The composition with the classical F therefore
has the pathwise variation bound, including the terminal jump,

    Var_[0,U] F(t_u,X_u,V_u)
       <= int_0^U a_u |YF(t_u,X_u,V_(u-))|du
          +sum_(s<=U) |F(t_s,X_s,V_s)-F(t_s,X_s,V_(s-))|,
    a_u in {0,1}.                                    (S11)

The material term is present in physical and kinetic auxiliary modes;
it is zero in pure velocity auxiliary modes. The complete receiving
field defines every jump in the sum, including true exits. Compensation
of this nonnegative absolute-jump sum gives

    E sum_(s<=U)|Delta F_s|
       =E int_0^U int |F'-F| a_mode(w)nu(dw)du
       <=Lambda_* E int_0^U(P1+N1)du.                  (S12)

Consequently S10 implies

    E Var_[0,U] F<=C_*(H0+T),
    E sup_(u<=U) F(t_u,X_u,V_u)
                           <=H0+C_*(H0+T).            (S13)

The second assertion is a STRONG first-moment maximal-height estimate,
not only `P(sup F>H)<=K0/H`. It applies to any measurable selected time
on the stopped path, including a stopping time defined using an
independent second path. At such a time it controls the original own
height at the actual own velocity. It does not control an arbitrary
receiving velocity at that selected spacetime base.

For the original bounded feature G=exp(-aF), the scalar map on [0,infinity)
has Lipschitz constant a. Hence, with no quadratic-variation argument,

    E Var_[0,U] G<=a C_*(H0+T).                        (S14)

In particular for a=alpha/2 this total variation is O(alpha). The full
original first-increment action is also paid directly:

    E int_0^U int |G'-G| k(w)nu(dw)du
                     <=a Lambda C_*(H0+T),
    E int_0^U |YG|du<=a C_*(H0+T).                    (S15)

Since 0<G<=1, its squared jump energy is bounded by the same first
increment integral. RNA's complete Bregman estimates additionally
remain valid, but they are not needed to prove S13--S15.

## 7. Poisson physical intervals and common native fields

Alternatively apply the same substitutions S2--S6 to PRR35. Its
pure-velocity negative-action rule, with the actual physical generator
K as comparator, is unchanged. S7 proves its mode construction. The
full fixed-stage functions P1,N1,YF are continuous, so its integrated
Poisson defect argument applies verbatim. Physical intervals remain
the exact EVEN constant-c kinetic reference, and every auxiliary
freezes t,X. Thus PRR's full unscaled and native ledgers become
first-increment ledgers. Equations S11--S15 follow with the explicit
Poisson defect tolerances added to the right-hand sides.

PFC's Campbell and exact physical forecast formulas use only these
physical intervals and the fact that auxiliaries freeze t,X. They
are unchanged. Its auxiliary capacity test requires the extension of
the one-sided power discussed next, rather than a claim that the new
auxiliary rows are even.

For complementary original native heights, use one finite library for
both. The live own height F_i<H and F_0+F_1>D_alpha>2H identify the
current argmin uniquely. RNA/PRR's common extended-state policy and
CHK true old-own-height exit rule apply unchanged. An initial label
is not stored as an extra control input. The different auxiliary class
does not change the original PDE hypotheses or the complete native fields.

## 8. Which natural-clock tools survive the non-even extension

For 0<sigma<1, the smooth one-sided power underlying PFS/FGC remains
valid for every full row a between positive bounds, WITHOUT evenness,
in convention S1. At source z=1, the negative first-increment integral
of z_+^p has a coefficient bounded as p increases to sigma: near zero
the integrand is O(|w|), integrable because sigma<1, and the negative
large-mark tail is bounded. Its positive far receiving tail instead
has a pole c/(sigma-p). Choosing p<sigma sufficiently close to sigma
therefore makes its full generator nonnegative. At negative sources
the field is zero and every receiving increment is nonnegative.
Scaling and the same frozen-row smoothing prove the translated and
capped lower-generator statements. Thus FGC/GRC's auxiliary test
argument is valid with these new non-even rows and modified structural
constants. Their physical reference remains the even constant one.

CTS's full stable natural-clock halfspace proof also survives at this
restricted order. The favorable large proposal has a lower channel
from the positive lower row, with probability c R^(-sigma) in its
fixed early window. Over a tube duration kappa R^sigma, all smaller
marks have expected TOTAL variation at most C kappa R; choose kappa
small to retain a positive long-tube probability. Other large marks
are handled by their full upper-rate bound. This replaces the centered
small-mark martingale estimate in the same disjoint-annulus argument.
The exact calendar activity, true failures and annular counting remain
as in CTS; no tail or drift is discarded.

For sigma>=1 the literal first-increment integral generally diverges
at small marks. Finite-annulus non-even excesses also generate a
truncation drift whose size need not stay bounded as the inner cutoff
vanishes. Neither S7 in this convention nor the first-increment
resources above have been proved uniformly in that regime. This note
makes NO such claim.

## 9. Remaining obligation

The new resource is an actual first moment of full pathwise height
variation and maximum height, together with full first-increment native
variation, for a properly specified auxiliary law when sigma<1.
It permits honest own-height evaluation at selected path times. It does
not permit evaluating the receiving integral or the original source at
an arbitrary selected crossing time, and it does not force two paths
to share the same velocity at a spatial crossing. The communication
step needed for the exact target remains open.
