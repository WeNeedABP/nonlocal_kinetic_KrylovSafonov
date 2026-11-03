# Positive age makes the actual full-tail pressure vanish on short selected slabs

Date: 3 November 2026. Author: `/root`, with the fixed-velocity version
independently identified by `/root/intrinsic_pairing`.
Status: written auxiliary theorem; independent audit requested.
This pays a specific pressure amplification interface on the SAME actual
GSL laws. It does not assert a density, a source-sensitive communication
sign, or the unrestricted Holder estimate.

## PAP1. Exact actual-law premises

Work in one position and one velocity, with sigma=2s in (0,2). Original
conservative kinetic laws have the full predictable increment-even stable
bounds and bounded initial phases. Their immutable labels are known at
the original launch time t0. Fix a macroscopic source-selection interval
[a,b] with a-t0>=t_*>0. The interval length, t_*, the structural row bounds,
and the one bounded deterministic source channel are fixed.

For each small h, choose ANY GSL slab J=[s,s+ell h] contained in [a,b],
where ell>0 is fixed and ell h<=1. The good-fidelity selection may choose
a different deterministic slab for each original profile. All estimates
below are uniform over that choice. For each color use its TRUE GSL law,
with its true no-source left history, one actual distinguished source,
original residual row before it and original postfuture afterward.
Take independent copies when forming products of laws.

Three exact inherited inputs are used:

(P1) PTC5 and GSL9 give a common beta in (0,min(1,sigma)) and C such that

    sup_y Q_i(|X_s-y|<=r) <= C r^beta,                 (PAP1)

for every r>0 (with the bound capped by one if desired). Indeed PTC5
applies to the ORIGINAL law at its elapsed time s-t0>=t_*; conditioning
on an initial label preserves the row bounds. GSL9 dominates the selected
left law by that label-conditioned original law times exp(lambda_A(b-a)).
No h-dependent conditioning density occurs.

(P2) GCR7 gives, for R above a fixed threshold R0,

    Q_i(sup_(t in J)|V_t|>R) <= C R^(-sigma).         (PAP2)

The original macroscopic maximal tail, the fixed survival density at s,
and the one bounded distinguished mark are all retained in this bound.
There is no finite first moment premise when sigma<=1.

(P3) For every nonnegative compact probability density g on the real
line, let D=X-X', W=V-V', psi(v)=arctan(v), and

    C(v,w)=(v-w)(psi(v)-psi(w))>=0,
    A_t^g=integral_s^t g(D_u) C(V_u,V'_u)du.

BCI15 gives at every actual pair stopping time S in J

    E[A_end^g-A_S^g | F_S] <= C_psi.                 (PAP3)

The conditional bound is uniform in g, h, the incoming states and their
whole histories. Its direct proof tests F(D)[psi(V)-psi(V')], F'=g,
with 0<=F<=1. The endpoints are bounded, both residual drifts of psi
are bounded, and the pair has at most two actual distinguished increments,
each bounded by 2||psi||_infinity. No forced hazard is bounded by hand.

In the opposite-color fidelity-surviving scope, add the exact GCR clearance
and its conditional count bound. For every g supported in the fixed
clearance tube, the linear clock

    B_t^g=integral_s^(t wedge Theta) g(D_u)|W_u|du

then has the corresponding uniform conditional future bound

    E[B_end^g-B_S^g | F_S] <= C_K.                   (PAP4)

This follows by GCR4's conditional level-count bound and the pathwise area
formula, integrated in the level against g. The actual fidelity deaths
remain in Theta. It is not asserted for arbitrary source-age tags or
same-label paths lacking the clearance.

## PAP2. A short-slab clock localization lemma

Let H=s+ell h. Suppose A is either of the nonnegative clocks above, with
conditional future potential at most C_A. Let g have support in [-r_g,r_g].
Set

    S_R=inf{t>=s: max(|V_t|,|V'_t|)>R} wedge H,
    E_R={|X_s-X'_s|<=2R ell h+r_g}.

Immediate exit at s is included in S_R. Before S_R both actual velocities
are bounded by R. Since positions are continuous and X'=V,

    |D_t-D_s|<=2R(t-s)<=2R ell h,       s<=t<S_R.

Thus g(D_t) can be nonzero there only if E_R holds. E_R is measurable
at the ACTUAL left edge s. The clock is continuous, so its value at the
single exit time has no additional jump contribution. Consequently

    E A_(S_R) <= E[1_(E_R) A_H]
              <= C_A P(E_R).                         (PAP5)

On {S_R<H}, apply the SAME conditional future bound at S_R, using the true
post-exit velocity and the unchanged selected future. It gives

    E[A_H-A_(S_R)] <= C_A P(S_R<H)
                   <= C R^(-sigma).                  (PAP6)

For the killed linear clock, S_R is stopped additionally at Theta when
convenient; the positive remaining clock is zero after fidelity death.
The same estimate follows, and no counterfactual future is inserted.

Independence of the two original selected experiments at the left edge,
followed by (PAP1) for either one, gives

    P(E_R) <= C(2R ell h+r_g)^beta.                   (PAP7)

The estimate is for a pair of ACTUAL left laws, not a Lebesgue prior or
a free-extrapolation law. It holds for two copies of the same color too.
Combining (PAP5)--(PAP7),

    E A_H <= C_A'[(R h+r_g)^beta+R^(-sigma)].        (PAP8)

A bounded exponential path-clock estimate alone would not give this
conclusion. Positive-age concentration and the left-measurable encounter
localization are the additional ingredients.

## PAP3. The full-tail rate

First fix h and send r_g to zero. Choose

    R=max(R0,h^(-beta/(beta+sigma))),
    gamma=beta sigma/(beta+sigma)>0.

Both terms in (PAP8) are then bounded by C h^gamma. Thus

    limsup_(r_g->0) E integral_J g(D_t) C(V_t,V'_t)dt
                    <= C h^gamma,                    (PAP9)

and, for the same genuinely surviving opposite-color paths,

    limsup_(r_g->0) E integral_(J before Theta)
                         g(D_t)|W_t|dt
                    <= C_K h^gamma.                  (PAP10)

There is NO velocity killing in these conclusions. S_R is an estimate
and restart device only; it does not change either actual population.
The large-jump tails and genuine forced source marks remain present.
The constants retain t_*, the macroscopic interval and fixed source
parameters. Letting source rate or t_* degenerate requires a new estimate.

## PAP4. The same-chart pressure and binary matrix products

Observe the actual mixture only in position first, with a compact smooth
probability kernel phi_e; put g_e=phi_e*check(phi_e). This is a nonnegative
probability density supported in a shrinking interval. For its moments
rho_e,j_e,m_psi,e,P_psi,e,

    COV_e=rho_e P_psi,e-j_e m_psi,e
         =(1/2) integral integral C(v,w) nu_e(dv)nu_e(dw).

The exact overlap identity gives

    integral_J integral COV_e dx dt
       =(1/2) E integral_J g_e(X-X')C(V,V')dt,        (PAP11)

with the independent pair drawn from the same fixed mixture. Genuine
fidelity killing only decreases this nonnegative pressure. Equations
(PAP9)--(PAP11) imply

    limsup_(e->0) integral_J integral COV_e <= C h^gamma.  (PAP12)

For the original threshold r, let h_<r=(rho_<r,j_<r) and
h_(I,<r) be its immutable-color counterpart. BCI's exact symmetric pair
algebra, with the ORIGINAL-threshold straddling estimate

    |(w,v) intersect[-L,L]|
                      <=(1+L^2)|psi(v)-psi(w)|,

bounds the integrated average-tag term by C_L C(v,w) and the
opposite-label term by C_L |I-I'||v-w|. Hence (PAP9)--(PAP10) give

    limsup_(e->0) integral_(J x R_x x [-L,L])
        (|N_e h_<r,e|+|N_e h_(I,<r),e|)
                    <= C_(K,L) h^gamma,             (PAP13)

where N_e=[[P_psi,e,-m_psi,e],[-j_e,rho_e]]. This is the SAME law's
matrix and binary current. No positive dominated subcurrent theorem
or transition between two different charts is used.

As a consequence, for any original receiver profile U bounded by B on
the tested physical position/threshold compact,

    limsup_(e->0) integral
       |N_e[h_(I,<r),e-U(t,x,r)h_<r,e]|
                    <= C_(K,L,B) h^gamma.            (PAP14)

No derivative of U or density of the original law occurs in this step.
This is a mass estimate, so multiplication by the bounded receiver value
needs no chain rule. Its ordinary profile-energy estimate is a separate
input for the remaining diagonal/source-clock parts of DS.

For common time observation use the BCI4 order: fix spatial width first,
then remove time observation, then choose one common diagonal on compact
exhaustions. The relevant first velocity flux is locally integrable by
BCI1, and bounded smoothed density factors give the stated L1 product
passage at fixed spatial width. Thus (PAP12)--(PAP14) persist for the
lawful MC/KRC common observation. Arbitrary cross-time pair estimates
are not asserted.

The chart integral of |N_e E_e|/det DS_e equals its physical integral
exactly. Thus (PAP14) pays the previously unbounded PRESSURE part of
forward-chart amplification, even on the full stable tails.

## PAP5. Time faces, buffers and the exact limitation

Equations (PAP9)--(PAP14) concern the actual slab and its true alive laws.
They include bulk pressure concentrating at either one-sided time edge,
by retaining the whole interval before taking observation limits. They
do not assign the limiting atom to an unmarked physical face, and they
do not erase true initial, terminal, source, death or threshold faces.

A compact normalized interior time cutoff multiplies the current after
observation. Its value is bounded by one, so it preserves the displayed
pressure bounds. Its derivative produces a SEPARATE boundary term of
size O(1/h); that term must be paid using the original physical-profile
fidelity, not silently absorbed into (PAP14). If free endpoint extensions
on buffers of length O(h) are needed, their velocities are the actual
endpoint velocities. The same encounter localization uses distances
O(Rh); a free leg has at most one level crossing and bounded monotone
pressure potential. Adding the finitely many legs gives the same bounds,
with their genuine restriction faces retained.

The whole forward derivative is DS=diag(a,1)+N+[[0,0],[G_1,0]]. This note
pays N. Its time/source clock, the true extra-source POSTvalue boundary,
rare fidelity deaths and normalized cutoff faces remain separate unless
combined with PWF/BVW/GSC as in the companion whole-work argument.

The estimates do not give macroscopic communication: summing h^gamma over
O(1/h) slabs is not a small bound, and gamma<1. Nor do they apply to a
nonlinear source-age reweighting whose left law has an h-dependent
unbounded density relative to the original law. The original-P/EWR
posterior-current identification and a favorable receiving-log sign are
not conclusions of this theorem. PCT/SCP do not contradict it: their
fresh left anchors have separation O(h), so (PAP1) with fixed positive
age and structural constants fails.

## Exact sources and review scope

* PTC: `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  blob b2e48bd3e2adf15c23fc469d1f9b6860b004ccca; PTC1--5 read completely.
* GSL: `../2026-11-02-evening/trace_first_source_good_slab_fidelity.md`,
  blob c31c759024c320ff67c7a42f009d2b4d97ddd1c7; entire note read.
* BCI: `../2026-11-02-evening/copy_bounded_moment_binary_current_interface.md`,
  blob 6df7a4e034721f2202fc7cced87ae58b2c8909b8; entire note read.
* GCR: `../2026-11-02-evening/copy_good_slab_crossing_restart_and_caps.md`,
  blob 72799dea76fafcb9f7b5ecb7fc4a7c8cc463beef; entire note read.
* UCR: `../2026-11-02-evening/root_uniform_crossing_restart_without_velocity_stop.md`,
  blob ef151b6dc274e24aa4acc1c7bd1acc4ced13b291; entire note read.

The new step is the left-edge encounter localization followed by the
conditional potential at a genuine first velocity exit. This removes the
velocity localization at the quantitative cost in (PAP8), and supplies
the same-law binary pressure-matrix error bound (PAP14).
