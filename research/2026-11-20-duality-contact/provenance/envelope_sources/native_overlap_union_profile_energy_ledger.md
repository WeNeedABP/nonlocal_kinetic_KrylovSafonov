# One positive native union profile with a retained color-energy debit

Date: 2026-11-06. Author: `/root/native_overlap`. Abbreviation: NUP.

Status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This puts both native finite-color loci into one positive proximal
profile and retains a favorable full-source square-increment term on
its actual selected envelope scheme. It does not prove that the color
of a common-profile winner is constant in time, and it does not prove
spatial overlap.

## 1. Inputs, convention, and ancestry

Write `sigma=2s`, `nu(dq)=|q|^(-d-sigma)dq`, and

    T=partial_t+v dot grad_x,
    L_k f=(1/2)int delta_q^2 f k(t,x,v,q)nu(dq),
    lambda<=k<=Lambda,  k(q)=k(-q).

The SAME native classical field `W_j`, source, row, and original full
receiving values are retained. At valid sources

    T W_j+L_(k_j)W_j=g_j,
    ||g_j||/alpha_j -> 0

on every fixed source compact in the native diagonal. The exact input
versions are:

- NCI, `../../2026-11-04-window/root_native_classical_failure_interface.md`,
  blob `c45d18bd327ed2d39805ddb4a85b829cb6dd9aa8`.
- LPB, `../../2026-11-04-window/core_log_power_positive_native_barrier.md`,
  blob `c591ecec4c62239a4c9f26567af3cba1280250a2`, and its audit
  `challenge_audit_log_power_native_barrier.md`,
  blob `05403f5d6c99830f5b9d2f98d6de5ce6f2790b99`.
- MTP, `native_overlap_merged_time_phase_barrier.md`,
  blob `b44b21627a56a54f3dcba9c6a8ce1b21124ad63b`, and parent audit
  `../audits/root_audit_merged_time_phase_barrier.md`,
  blob `94ea913f5a6aa9c976bdedf4d62247590dcb7277`.
- FLR, `../../2026-11-04-window/challenge_native_finite_locus_reduction.md`,
  blob `9b1d427185a693d19b7930ff652bf8a839cddb37`.
- NSE, `../../2026-11-04-window/core_native_brownian_center_envelope_law.md`,
  blob `15ac751466206b6d6582058b09d1e3eaa28de537`, and its audit
  `root_audit_native_stochastic_envelope.md`,
  blob `a2c053e34eef9ea3d125d9ea1804514f7e12084d`.
- NBG, `root_native_gaussian_bregman_budget.md`,
  blob `4e800bf771666424f65c879bafbe8883890a53a2`.

The elementary concave-square identity below is not presented as new.
The original-law energy ancestry includes AHB, especially AHB4,
`../../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`. Original-law signed
transform and clipping budgets in
`../../2026-10-29-window/binary_signed_transform_response.md`
(`cf9cc2863eadc05919a00c5d3bc6c1eb14897f81`) and
`binary_clipping_source_moments.md`
(`e314a17161e9ddb1faf4e8918ceae4bacaebfef7`) were read as scope checks.
No estimate from those laws is transferred to the law constructed here.
The present point is a global positive **common native proximal profile**
and its own retained source ledger.

## 2. Why a four-alpha barrier gives safe global positivity

Use MTP's radius

    r_t=(2+t)^(1/sigma),
    y=(x-tv)/(1+t),
    R_t=(r_t^2+|y|^2+|v|^2)^(1/2),
    P_alpha=1+(R_t^(2alpha)-1)/(2alpha),
    Q_alpha=1+(R_t^(4alpha)-1)/(4alpha).

Take `0<alpha<min(1/4,sigma/16)`. MTP positivity supplies one structural
constant `C_0` such that, globally on each original receiving strip in
the prescribed diagonal,

    dist(W_j,[0,1]) <= C_0 alpha_j P_(alpha_j).          (NUP1)

For `R>=1`, the log-power is increasing in its exponent, so `P<=Q`.
Writing `A=R^(2alpha)>=1`,

    alpha [(A-1)/(2alpha)]^2
       =(A-1)^2/(4alpha) <= (A^2-1)/(4alpha).

Consequently, for the displayed alpha range,

    alpha P_alpha^2 <= 2 Q_alpha.                       (NUP2)

Let `Phi(w)=w(1-w)`. If `d=dist(w,[0,1])`, then
`Phi(w)>=-d-d^2`. Choose once and for all

    K >= 1+C_0+2C_0^2,

increasing it if needed for the two separate positive deficits, and put

    U_j=Phi(W_j)/alpha_j+K Q_(alpha_j).                  (NUP3)

Then NUP1--2 give the literal global bound

    U_j >= Q_(alpha_j) >= 1+log R_t >= 1.                (NUP4)

All constants are structural. No exterior value is changed. This proof
uses the already-established whole-strip native positivity, including
its fixed-alpha exterior diagonal; it does not assume that the limiting
sharp field is classical.

There is a reason to keep `4alpha` here. The original exterior estimate
for `W_j^2` has exponent `2alpha`. A `2alpha` barrier has the same far
exponent, so increasing the exterior radius alone cannot absorb an
arbitrary fixed-strip prefactor in that estimate with one fixed K.
The displayed algebra using the known `2alpha` overshoot bound avoids
that issue. The `4alpha` barrier still has the same logarithmic limit.

MTP's full absolute collision calculation and transport calculation
apply verbatim with exponent `4alpha`:

    |L_k Q_alpha| <= C Lambda (2+t)^(4alpha/sigma-1),
    T Q_alpha <= sigma^(-1)(2+t)^(4alpha/sigma-1).         (NUP5)

In particular the barrier source converges on each fixed time strip
to a bound `C/(2+t)`. The horizon is fixed before alpha tends to zero.

## 3. The exact source identity retains a square-increment term

Define the actual nonnegative full receiving energy

    Gamma_k W(t,x,v)
       =int [W(t,x,v+q)-W(t,x,v)]^2 k(t,x,v,q)nu(dq).

The first-difference square is locally integrable by classical velocity
regularity, and its actual far tail is integrable because the native
growth exponent satisfies `2alpha<sigma`. Increment evenness gives
the exact chain rule

    L_k Phi(W)=(1-2W)L_k W-Gamma_k W.

No source--receiver symmetry is used. Therefore at the native equation
points

    (T+L_(k_j))U_j + Gamma_(k_j)W_j/alpha_j
       =(1-2W_j)g_j/alpha_j+K(T+L_(k_j))Q_(alpha_j)
       <=a_j(t)+epsilon_j,                             (NUP6)

where on every required fixed source compact `epsilon_j->0` and
`a_j(t)=C(2+t)^(4alpha_j/sigma-1)`. On a fixed compact the factor
`1-2W_j` is bounded, by the native range bound, so the source diagonal
is sufficient. This is a new source inequality on the same field;
it is not an expectation borrowed from an original martingale law.

For later essential-source passages retain only the continuous
finite-radius baseline energy

    E_R(W;t,x,v)
       =int_(|q|<=R)[W(t,x,v+q)-W(t,x,v)]^2 nu(dq).

One has `Gamma_k W>=lambda E_R(W)`. Fixed receiving radii and source
compacts are chosen before the classical index. The same near-zero
classical estimates and finite-annulus continuity as NSE/NET pass this
nonnegative finite-radius term to a selected classical contact. The
positive far receiving tail of U need not be passed: it is discarded
using NUP4 and the explicit negative-tail bound. Thus the usable
contact inequality does not evaluate a rough row at an exceptional
source, and does not assume continuity of distant Borel receivers.

## 4. Its finite locus is the union of the two color loci

For comparison use the two positive deficits with the SAME new barrier,

    H_(j,0)=W_j/alpha_j+KQ_(alpha_j),
    H_(j,1)=(1-W_j)/alpha_j+KQ_(alpha_j).

If `m_j=min(W_j,1-W_j)`, the identity

    U_j=min(H_(j,0),H_(j,1))-m_j^2/alpha_j              (NUP7)

holds for every real W, including its overshoots. On a fixed phase/time
compact, NUP1 gives `m_j>=-C_comp alpha_j`. If `U_j<=H` there, then
`Phi(W_j)<=alpha_j H`. For `0<=m_j<=1/2`,
`m_j-m_j^2>=m_j/2`, hence `m_j<=2alpha_j H`. Consequently

    |m_j|<=C_(comp,H)alpha_j,
    m_j^2/alpha_j<=C_(comp,H)alpha_j.                   (NUP8)

The same estimate holds along bounded sublevels of either H field.
Use a common epigraph subsequence for the three positive coercive
fields, with the same synchronization conventions as FLR. Formulae
NUP7--8 then imply exactly

    U=min(H_0,H_1).                                    (NUP9)

For the liminf direction, select a color along a subsequence attaining
the minimum in NUP7. For recovery, use the recovery sequence of the
finite selected H field and NUP8. Uniform coercivity confines all such
finite sublevels on a fixed strip. Thus the construction has one
proximal finite locus containing both original color anchors. It does
not identify their spatial projections.

## 5. The actual common-profile selected ledger

Fix `b>0` and use the actual NSE split-step construction for

    D_j(t,x,c)=inf_v [U_j(t,x,v)+b|v-c|^2].              (NUP10)

Equivalently its maximizing potential is `F_j=1-alpha_j U_j` with
penalty `B_j=alpha_j b` and deterministic upper reference `M=1`.
Both original anchor positions have a bounded initial D with the
same initial center, after taking their native approximation error
to be `o(alpha_j)`. All subsequent choices are actual minimizers of
the SAME U profile, regardless of that initial anchor.

At an active winner v, `U_j(v)<=D_j` and
`b|v-c|^2<=D_j`. Positivity and minimizing comparison give

    delta_q^2 U_j >= -2 min(b|q|^2,D_j).

With `P_R(U)=int_(|q|<=R)(delta_q^2 U)_+ nu(dq)`, NUP6 and the
finite-radius passage in Section 3 therefore yield

    T U_j + (lambda/2)P_R(U_j)
             +(lambda/alpha_j)E_R(W_j)
       <=a_j+epsilon_j+C b^(sigma/2)D_j^(1-sigma/2).     (NUP11)

The two receiving terms may use different fixed radii; replacing both
by their maximum suffices. The negative-curvature integral is taken
over all marks and is bounded by the displayed radial integral.

For clarity, use a fixed compact source/center localization and a
height stopping level first, include the last full Gaussian center
increment, then freeze. At mesh step `ell`, first make the free flight
with the active velocity. At the post-flight fiber let u be any
minimizer before the fresh Gaussian increment `xi`, of covariance
`2h I`. Define the convex center potential

    phi(c)=[b|c|^2-D_j(t,x,c)]/(2b),

and its nonnegative gap

    R_ell=phi(c+xi)-phi(c)-u dot xi.

The exact center identity is

    D_j(t,x,c+xi)-D_j(t,x,c)
       =-2b(u-c) dot xi+b|xi|^2-2b R_ell.              (NUP12)

The free-flight Taylor formula, NUP11, and conditional expectation of
NUP12 give, on this same selected scheme,

    E D_stop
      +(lambda/2)E sum_alive h P_R(U_j)
      +(lambda/alpha_j)E sum_alive h E_R(W_j)
      +2b E sum_alive R_ell
       <=D_initial+int_0^T(a_j+epsilon_j+2bd)dt
           +C b^(sigma/2)int_0^T(E D_stopped)^(1-sigma/2)dt
           +o_mesh(1).                               (NUP13)

For fixed classical field and localization the mesh error tends to
zero. The stopped reference height is nonnegative. Jensen and the
same Bihari argument as NSE give a finite bound `C_(b,T)` for the
right-hand side, uniform in the native index, receiving radii, and
height cutoff in the prescribed order. This also bounds the
probability of reaching the height cutoff H by `C_(b,T)/H`, up to
vanishing mesh overshoots. The velocity displacement follows from
`b|v-c|^2<=D`, as in NSE; source/center localization is handled by
the same maximal second-moment bound.

In particular the favorable common-profile work retained together is

    E int E_R(W_j)(t,X_t,v) mu_t(dv)dt <= C_(b,T)alpha_j,
    E int P_R(U_j)(t,X_t,v) mu_t(dv)dt <= C_(b,T),
    limsup_mesh E sum R_ell <= C_(b,T)/(2b).             (NUP14)

The first two statements are first obtained at the mesh level and
then at the fixed-native-field selected limit; finite receiving
annuli and nonnegative work measures are retained in any subsequent
native passage. The last is NBG's exact conditional fresh-increment
work. None is an assertion about an arbitrary convexified flow.
No singular center Hessian is evaluated at a limiting path.

## 6. Receiving purity and the two-winner obstruction

There is a useful elementary strengthening of what the first two
terms pay together. On fixed compact source/receiver sets, and below
a fixed height H, NUP8 assigns each active source the color

    I_j=1_(W_j(t,x,v)>1/2),
    |W_j(t,x,v)-I_j|<=C_(comp,H)alpha_j.

For `w=W_j(t,x,u)` and `a=W_j(t,x,v)`, the exact identity

    Phi(w)+(w-a)^2=(1-2a)w+a^2                         (NUP15)

and the compact overshoot bounds imply

    |w-I_j| <= C[alpha_j U_j(t,x,u)+(w-a)^2+alpha_j].    (NUP16)

For example when `I_j=0`, `a=O(alpha_j)` and the right side of
NUP15 is `w+O(alpha_j)`; the case `I_j=1` is the same computation
after replacing W by `1-W`. The bounded compact barrier and the
`O(alpha_j)` overshoot account for the stated harmless error.

For `|v|<=V`, integrate over a common receiving ball `B_S`. Positivity
and even pairing give

    int_(B_S)U_j(t,x,u)du
       <= (S+V)^(d+sigma) P_(S+V)(U_j;t,x,v)
            +2|B_S|D_j.

Similarly the square term in NUP16 is at most
`(S+V)^(d+sigma)E_(S+V)(W_j)`. Thus NUP13 gives an `O(alpha_j)`
ordinary-time receiver classification error under this actual
common-profile scheme, with the **current selected color** `I_j(t)`.
This current color has not been identified with the initial color.

There is also a pointwise price for two opposite active candidates at
one exact spatial fiber. Suppose `|v_i|<=V`,
`W(v_0)<=epsilon`, `W(v_1)>=1-epsilon`, and `epsilon<=1/4`.
For every receiving u,

    [W(u)-W(v_0)]^2+[W(u)-W(v_1)]^2
       >= [W(v_1)-W(v_0)]^2/2 >= 1/8.

Consequently

    E_(S+V)(W;t,x,v_0)+E_(S+V)(W;t,x,v_1)
       >= |B_S|/[8(S+V)^(d+sigma)].                    (NUP17)

More generally, for a probability measure mu on velocities in B_V,

    int E_(S+V)(W;t,x,v)mu(dv)
       >= |B_S|(S+V)^(-d-sigma) Var_mu(W).              (NUP18)

If mu gives masses p and `1-p` to two color clusters separated in W
value by at least `1-2epsilon`, the variance is at least
`p(1-p)(1-2epsilon)^2`. These are pointwise receiving identities; the
same original source row supplies their energy coefficient in NUP11.

## 7. Exact remaining obligation

NUP gives one native potential at both anchors, and on its own scheme
both the full-source color-energy debit and the fresh Gaussian
Bregman work are retained. This is additional structure beyond two
unrelated monotone graphs with displacement bounds.

It does not yet prove label retention. A proximal winner can switch
between separated velocity branches at a center shock. NUP17 says
that two opposite branches cannot both have a small same-fiber
receiving energy, but it does not charge a singular switching trace
by the ordinary-time energy budget. NBG bounds a positive center work
measure; it does not make that work absolutely continuous with
respect to the receiving-energy time measure.

Likewise, NUP18 does not by itself imply purity after an arbitrary
weak time/occupation limit. Pure finite-index colors can oscillate
rapidly in time and produce a mixed weak limit. Passing the nonlinear
quantity `p(1-p)` requires an additional compactness or trace argument.

The next concrete question is therefore whether the original
off-contact source inequality, together with NUP13, can control color
changes on the actual common-profile center-switching population.
Any proof must retain physical free flight and the conditional fresh
Gaussian step; substituting arbitrary adapted convex slices or
declaring a limiting singular product is not justified here.
