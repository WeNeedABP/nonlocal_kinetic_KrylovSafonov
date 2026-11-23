# An unweighted-base intrinsic floor with a paid convex baseline and actual law

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **RFL37**.
Status: proved constant-base functional, full source ledger, bounded-Euler
actual-law interface, and frozen leading-current comparison. The complete
live receiving/copy estimate remains open.

## 1. Relation to the earlier sum and the new floor

The unweighted-base sum is already PNS35,
`../../2026-11-22-rigorous-transfer/notes/contact_signed_sum_of_power_norms_and_gray_boundary.md`,
exact `4ecf79fe9a8d8b3228c8e5a10491035b24c0ef3a`, with audit
`fefb68e166b5bd20fa7b92e42898cf4baeaf80f9`. Its positive Jensen gap
and paid moving baseline are MPB35, exact
`4e437d99318afbef62b53d73116b5ac553331a01`, audited at
`315027eb8efdbea2a1eb079d0ad3d2d2c5fbf326`.

This note is a separate r=0 supplement to IFL37,
`potential_intrinsic_posterior_floor_source_and_actual_law.md`, exact
`e627cd588e8adbd65ec8c1671442d770280ae0ad`, audited at
`01c84204d56c4b7428b807eb69750daa28997022`. It also uses IFG37,
`repair_intrinsic_floor_two_slot_leading_clock.md`, exact
`a30dec27a579f15544f9bef2e21846a986b8ef8e`, and its IPG source
`fe04cee6ec0958b87c7891d4e7f4e89cbffe5197`. The full sources were
read. No old raw optimizer is transferred to this new objective.

Fix c>=1, 0<p<=1/4, k=c/p, L_0>0, and

    e=exp(-L_0/p),       f_e(x)=(x+e)^p-e^p.             (R1)

All parameters are fixed before choosing the common physical law.
Its mass is M>0. On the original complementary native caps set

    u_i=1-f_i/H, 0<=u_i<=1, u_0u_1=0,
    P=K mu, a_i=K(u_i^k mu), x_i=a_i/P,
    N_e=int P sum_i f_e(x_i),
    g_e(u)=f_e(u^k), G_e=sum_i g_e(u_i),
    U_e=int G_e dmu, Z_e=N_e-U_e.                       (R2)

The base is the conservative original prior, not a field-weighted
population. Thus P>0 at every output for every positive Gaussian and
every trial prior of mass M. A zero colored mass is allowed. The added
slot eP is intrinsic to this same prior, and its subtraction e^p is
retained in each term.

## 2. Exact bounded Euler tests and nonnegative source loss

The perspective in R2 is concave and homogeneous. Its old derivatives are

    T_i=p(x_i+e)^(p-1),
    T_*=sum_i[f_e(x_i)-x_i f_e'(x_i)],
    0<T_i<=p e^(p-1), 0<=T_*<=2(1-p).                 (R3)

At the original source vector `(1,u_0^k,u_1^k)`, its value is exactly
G_e. Concavity therefore gives

    L_e(z,y)=T_*(y)+sum_i u_i(z)^k T_i(y)-G_e(z)>=0,
    int mu(dz)K(y-z)L_e(z,y)dy=Z_e>=0.                (R4)

This is the literal original Gaussian posterior. It neither replaces
that posterior nor assumes any source estimate under it. The bounds in
R3 are uniform over all priors at fixed p,e; they can grow exponentially
as p decreases.

## 3. A convex baseline with no field-base derivative

For u>0, direct differentiation gives

    g_e'(u)=kp u^(k-1)(u^k+e)^(p-1),
    g_e''(u)=kp u^(k-2)(u^k+e)^(p-2)
                         [(kp-1)u^k+(k-1)e]>=0.       (R5)

Consequently

    0<=g_e'(u)<=c u^(c-1),
    0<=g_e(u)<=u^c, 0<=G_e<=g_e(1).                  (R6)

The endpoints follow by continuity; k>=4 ensures the needed fixed-stage
regularity at u=0. The case c=1 is included. The last bound uses the
native disjointness u_0u_1=0.

Use the actual DCC/PGC source

    A_q u_i>=-C_s/H+(delta/H)J_i,
    A_q u_i>=0 at u_i=0,       0<delta<=a<=q<=b.       (R7)

Let `B_(e,i)^q` be the full receiving Bregman of g_e under q. Then

    A_q G_e>=-cC_s/H+(delta/H)sum_i g_e'(u_i)J_i
                                      +sum_i B_(e,i)^q.         (R8)

If `U_e(0)>=M g_e(1)-epsilon_0`, put
`E_e=epsilon_0+c C_s M S/H`. Exact actual Dynkin, paired chain rule,
and q>=a>=delta give

    int_0^S int [sum_i B_(e,i)^q
              +(delta/H)sum_i g_e'(u_i)J_i]dmu dt <=E_e,
    int_0^S int J_(G_e)dmu dt <=E_e/delta,
    int_0^S int |A_qG_e|dmu dt <=epsilon_0+2cC_sMS/H,
    int_0^S int |YG_e|dmu dt
                   <=epsilon_0+2cC_sMS/H+bE_e/delta.             (R9)

Here `J_(G_e)=int |delta_w^2 G_e|nu(dw)/2` uses all marks. The paired
chain rule giving its bound is

    J_(G_e)<=(1/H)sum_i g_e'(u_i)J_i+sum_i B_(e,i)^1.

All constants in R9 are independent of p,e at fixed c and the source
tuple. The entrance error is bounded by c/H times the own-height
entrance error. The actual baseline maximum is M g_e(1), not M.
There is no derivative or mixed receiving term from a field-weighted
base, because the base source in R2 is identically one.

## 4. The exact scalar source remains at most 2cM/H

Write `phi_j=K^*T_j`. At a source the nonnegative height-source price is

    pi_e=(k/H)sum_i u_i^(k-1)phi_i.

Holder under the original prior gives
`K(u_i^(k-1)mu)<=P^(1/k)a_i^(1-1/k)`. Since
`T_i<=p(a_i/P)^(p-1)` at positive a_i, each slot obeys

    k int u_i^(k-1)phi_i dmu
       <=kp int P^(1-p+1/k)a_i^(p-1/k)dy <=cM.       (R10)

Here p-1/k=p(1-1/c)>=0. A zero colored slot gives zero. Therefore
`int pi_e dmu<=2cM/H`, and the adverse scalar source costs at most
`2c C_s M/H`. The favorable `pi_e delta J` and every full receiving
remainder have not been spent in this bound.

## 5. The actual live receiving scalar and literal copy

The base physical term is simply `L_q phi_*`, with no field-base
cross. At an active source of color i, write u=u_i>0 and
`s_+=u_i(z+Lw)/u`, `s_-=u_i(z-Lw)/u`, so 0<=s_+,s_-<=1/u.
The source-completed paired colored lower contribution is

    (q u^k/2){phi_i(z+Lw)s_+^k+phi_i(z-Lw)s_-^k-2phi_i(z)
             -k phi_i(z)(s_++s_--2)
             +(delta/q)k phi_i(z)|s_++s_--2|}.        (R11)

This keeps both mean-changing branches and the true receiver cap.
Inactive sources retain their nonnegative colored births. If a multiple
of U_e is added to the raw objective or to an analyzed functional, its
receivers are the literal `g_e(us_+)` and `g_e(us_-)`; its derivative
and favorable paired source must also be retained. Replacing that
baseline by u^c in the finite scalar is not an identity.

For any receiving Gaussian K_s, the exact finite-copy identity is

    N_e(K_s)-N_e(K)
      =int mu(dz)dy [K_s-K](y-z)
                    [T_*+sum_i u_i(z)^kT_i]-D_s,
    D_s>=0.                                           (R12)

D_s is the full concave adaptation gap. The actual RTO variance mark
and its cap remain unchanged. Bounded Euler tests imply a majorant
`C_(p,e) M min(s kappa^2,1)`, integrable for the entire stable variance
measure and its capped tail. The baseline U_e has no covariance copy.

## 6. The unregularized-observer actual law

Fix a classical native stage, a finite physical CONTROL annulus, and
a closed positive-age band. Retain the full constant stable physical
background and the full capped RTO observer chosen before the law.
Declare one raw averaged objective, for example N_e, Z_e, or
N_e+M_b U_e. The construction is separate for each declared objective.

For weakly converging trial priors of fixed mass M, the Gaussian arrays
converge pointwise, P stays strictly positive, and R3 bounds all tests.
Backprojection and its first two physical mark derivatives therefore
converge locally uniformly in the source. Their bounds are
`C_(p,e)(1+kappa^2)`, whose observer expectations are finite and
uniformly integrable on the positive-age band by CFC. No individual
colored-mass band and no field-weighted-base band is required.

The unweighted base test phi_* is global, so the finite control annulus
does NOT restrict all relevant sources to the cap-support enlargement.
Instead use the bounded Euler tests: the raw phase test Psi, including
any fixed multiple of G_e, has a global bound C_(p,e). Its paired
increment on that finite annulus is bounded by 4C_(p,e), and the annulus
has finite stable measure. Local-uniform objective continuity on every
compact, together with uniform tightness of the actual trial/occupation
laws, controls the complementary source tail. This proves the integrated
uniform value-gap convergence actually needed in SLO. No uniform compact
support of all source tests is assumed.

Apply the exact lagged-prior SLO/HSL construction, evaluating the
CURRENT-time cap fields at each lagged prior. Source constraints remain
unchanged and closed; ordinary Markovization preserves their affine
row dependence. Uniform objective continuity passes the value gap and
gives a source-feasible ordinary law optimal for the declared
covariance-AVERAGED objective. Observer averaging precedes optimization.

Unlike IFL's weighted base, no trial-base regularizer is needed here:
`P=Kmu>0` for every trial probability law. The intrinsic e-floor alone
bounds the rare colored tests. The actual RTO covariance needs no
artificial deterministic covariance floor; its polynomial inverse
moments suffice. Constants in the law construction may depend on the
fixed stage, band, p,e. No uniform p-to-zero selector continuity or
automatic transfer of a previously optimized law is claimed.

## 7. Exact endpoint and frozen-current comparisons

Let N and U_c be the unfloored PNS/MPB quantities on this same prior.
The elementary bound `x^p-e^p<=f_e(x)<=x^p` gives

    N-2e^p M<=N_e<=N,
    U_c-e^p M<=U_e<=U_c,
    Z-2e^p M<=Z_e<=Z+e^p M,       e^p=exp(-L_0).      (R13)

These comparisons retain the floor cost explicitly. In particular the
new native/cohort endpoint must be applied on this actual law; no
stage-independent fine estimate is imported from MPB's Lipschitz bound.
If a fine gap floor must be below 1/H, L_0 may be chosen after H,
with every subsequent L_0-dependent constant still recorded.

For frozen feature transport, use the two passive source pairs

    (mu,(u_i^k+e)mu),       a_i+eP=K[(u_i^k+e)mu].

The exact subtraction `2e^p int P=2e^p M` has zero frozen physical
current and zero covariance copy. IFG/IPG therefore gives

    J_(e,frozen)>=-C p kappa^sigma[N_e+2e^p M].         (R14)

The constant is independent of p,e and the relative slot masses,
provided the actual row retains a positive lower bound. This is an
observation-integrated paired-current estimate, not a sourcewise
negative-part estimate. Poisson association applies to the unsubtracted
sum `N_e+2e^p M`, so IPS37's scaled capped observer gives the absolute
calendar bound `-C p^(1-sigma/2)M/tau`.

Independently, R4 and the Gaussian paired cosh bound give the frozen
gap estimate `-C kappa^sigma Z_e`, without a small-p factor. Neither
bound is a `-Cp kappa^sigma Z_e` theorem. The linear subtraction's zero
current does not justify subtracting its mass from the right side of
R14.

## 8. Exact remaining obligation

This r=0 route removes a live field-base cross, keeps the fixed-c small
source and paid baseline, and supplies an actual raw law with bounded
Euler tests under the literal observer. Its sum and positive gap are
not new claims; the intrinsic floor and bounded-law interface are the
additional construction here.

The full live scalar R11, its source reserve, and R12's literal finite
copy still require a combined lower estimate at the intended observer
intensity. The old static Fisher/KL and zero-face countertests exclude
some shortcuts, not this complete native current. No complete current
comparison or regularity theorem is asserted.

Version note: the first frozen source, Git blob
`19839c36350f4b0fe8c0846b1924bae8a56a7467`, is preserved byte for byte at
`../versions/potential_unweighted_base_intrinsic_floor_and_actual_law_19839c36.md`.
The independent review identified the global unweighted base test in
section 6. This version replaces its incorrect compact-enlargement
wording with the bounded finite-annulus tight-tail argument. No displayed
functional, source, or current identity is changed.
