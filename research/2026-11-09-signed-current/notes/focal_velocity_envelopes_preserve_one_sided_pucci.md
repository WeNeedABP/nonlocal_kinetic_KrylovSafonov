# Focal velocity envelopes retain a nonkinetic Pucci inequality

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: FVE.
Status: **written auxiliary interface; independent audit requested**.

This uses a single classical profile and its pointwise kinetic equation.
It is not an assertion about arbitrary projected terminal laws. The two
velocity envelopes need not approximate one another, and no resolution
of the kinetic target is inferred.

## 1. Statement with the full receiving tail

Fix `0<sigma<2`, `0<lambda<=Lambda`, and a time `L`. Let `U` be a
bounded continuous function on a time strip times the full phase space,
classical where its equation is used, satisfying

    (partial_t+v.grad_x)U - L_q U = f,
    L_q U(t,x,v)=1/2 int delta_w^2 U(t,x,v) q(t,x,v,w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,
    q(t,x,v,w)=q(t,x,v,-w),  lambda<=q<=Lambda.        (FVE1)

The pointwise equation may instead be available only on a specified
open region. In that case every conclusion below is restricted to
contacts whose minimizing or maximizing source state is in that region.
All velocity receivers are retained at that same physical spatial point.

Choose `0<p<=p0<min(1,sigma)` and

    phi_p(v)=(1+|v|^2)^(p/2)-1,
    tau=L-t>0,
    F_L(t,a,v)=U(t,a-tau v,v).

For `epsilon>0` define

    g^-(t,a)=inf_v [F_L(t,a,v)+epsilon phi_p(v)],
    g^+(t,a)=sup_v [F_L(t,a,v)-epsilon phi_p(v)].       (FVE2)

The extrema are attained. On compact `(t,a)` sets their winning
velocities lie in one finite ball depending only on `osc U`, `epsilon`
and `p`, since `phi_p` is coercive. Consequently the envelopes are
continuous when `U` is continuous. They are bounded between the global
infimum and supremum of `U`, because `phi_p>=0` and the competitor
`v=0` is allowed.

Write `M^-` and `M^+` for the ordinary nonkinetic extremal operators
with the same increment-even coefficient interval `[lambda,Lambda]`
and reference measure `nu`. If `|f|<=F0` at all relevant source
contacts, then in the viscosity sense

    partial_t g^- - tau^sigma M^- g^- >= -F0-C epsilon p,
    partial_t g^+ - tau^sigma M^+ g^+ <=  F0+C epsilon p. (FVE3)

Here `C` depends only on `d,sigma,lambda,Lambda,p0`. In particular
the error contains no derivative or continuity modulus of `q`.
The coefficient `tau^sigma` is exact. It degenerates at the focal
time; it is not replaced by a positive constant there.

## 2. The coercive penalty has a uniformly small full-tail action

The Hessian of `phi_p` is bounded in norm by `C p`, uniformly in `v`
and `0<p<=p0`. Thus for `|w|<=1`,

    |delta_w^2 phi_p(v)| <= C p |w|^2.

Let `r(v)=(1+|v|^2)^(1/2)`. The triangle inequality gives
`|r(v+w)-r(v)|<=|w|`. Concavity of `r^p`, together with `r>=1`, gives

    |phi_p(v+w)-phi_p(v)| <= (1+|w|)^p-1
                  <=p log(1+|w|)(1+|w|)^p0.          (FVE4)

The final bound is the mean-value theorem in the exponent. Integrating
the small and large mark bounds therefore proves

    sup_v int |delta_w^2 phi_p(v)|nu(dw) <= C p,
    sup_v |L_q phi_p(v)| <= C p.                    (FVE5)

The constant is uniform for `p<=p0<sigma`. The unbounded penalty itself
is admissible in this increment calculation because its growth exponent
is strictly below `sigma`; no large mark or overshoot is discarded.

## 3. One exact contact calculation

Consider a lower test `psi(t,a)` for `g^-` at `(t0,a0)`, and choose
a minimizing `v0` in FVE2. Put `tau0=L-t0` and
`x0=a0-tau0 v0`. Near this source state,

    U(t,x,v) >= psi(t,x+(L-t)v)-epsilon phi_p(v),

with equality at `(t0,x0,v0)`. Therefore

    (partial_t+v0.grad_x)U(t0,x0,v0)=partial_t psi(t0,a0).
                                                               (FVE6)

For EVERY receiving mark, the definition of the infimum gives

    U(t0,x0,v0+w)+epsilon phi_p(v0+w)
           >=g^-(t0,a0+tau0 w),

and the analogous inequality for `-w`. Hence

    delta_w^2 U(t0,x0,v0)
       >=delta_(tau0 w)^2 g^-(t0,a0)
                             -epsilon delta_w^2 phi_p(v0).     (FVE7)

For a viscosity test, use `psi` in a small ball around `a0` and the
actual `g^-` outside it. The same comparison holds for this patched
test: locally it follows from the touching inequality, and outside
from the global definition of the envelope. This is the standard
nonlocal test convention, explicitly retaining the exterior values.

The change of mark `h=tau0 w` is positive scalar multiplication. It
preserves increment evenness and changes the reference measure by
the factor `tau0^sigma`. Thus, for the patched test `g^-_psi`,

    L_q U(t0,x0,v0)
      >=tau0^sigma L_(q0) g^-_psi(a0)-C epsilon p
      >=tau0^sigma M^- g^-_psi(a0)-C epsilon p,
    q0(h)=q(t0,x0,v0,h/tau0).                       (FVE8)

Combining FVE1, FVE6 and FVE8 proves the first inequality in FVE3.
The second follows by the upper-contact calculation, or by applying
the first to `-U` and using `M^-(-g)=-M^+g`.

This proves a pointwise test inequality even if `q` has no trace at
other velocities, no regularity in `(t,x,v)`, and no projected Markov
closure. The original source coefficient is merely frozen at the
actual contact. If the available equation originally held only almost
everywhere, one must first justify its pointwise Pucci sandwich at
these classical contacts, as CPB does; an arbitrary representative
of an almost-everywhere row is not silently evaluated there.

## 4. What comparison is still missing

At the focal time, the formal limits of these envelopes are the
penalized velocity infimum and supremum at fixed physical position.
At positive `tau`, the same envelope moves the physical position by
`-tau v`. Native velocity-source fidelity is at fixed physical `x`.
It does not by itself compare the two focal envelopes, and it does
not bound the value of `U` at their new winning states.

Even a smooth field that is exactly independent of velocity exhibits
the geometric mismatch. In dimension one, let `U(t,x,v)=chi(x)` with
`chi(-a)=0`, `chi(a)=1`, `0<=chi<=1`, for a fixed `a>0`. At `a0=0`
and every fixed `tau>0`, using `v=a/tau` in the infimum and
`v=-a/tau` in the supremum gives

    g^-(t,0)<=epsilon phi_p(a/tau),
    1-g^+(t,0)<=epsilon phi_p(a/tau).                (FVE9)

Both complementary low envelopes may therefore be arbitrarily small.
This test has zero velocity curvature, but its full transport source
is `v chi'(x)` and is not uniformly small. It diagnoses only the
failure of a velocity-purity-only comparison; it is not a native
small-source counterexample to a possible use of FVE3.

The missing input is a quantitative estimate relating the focal
envelope winners to the original common near-binary classical field,
using the actual transport equation or its native budget. CPB pays
`|TU|` only on original actual pre-exit occupations. FVE2 evaluates
new spatial/velocity winners, so no change-of-law or off-prior payment
has been made here. The contact-region restriction in Section 1 also
cannot be removed merely because the penalty is coercive: the winning
velocity bound depends on `epsilon,p` and may exceed a local equation
region.

## Inspected inherited scope

The NPC lemma,
`research/legacy-root/notes/2026-10-27a/near_extremal_parabolic_contact_projected_separation_20261027a.md`,
blob `de5434dcea9a21f5884e8b07aa4c7bdfd4507dc3`, pays projected separation
at actual near-extremal pair contacts with fixed-radius, uniformly
small velocity jets and a lower time-jet bound. It does not provide
those jets at an arbitrary focal-envelope winner.

TAB (`terminal_affine_barrier.md`, blob
`6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9`) and TNS
(`terminal_nonlinear_spatial_barrier.md`, blob
`650a4bfa6d327f2176700ad209886a2999d30afc`) control slabs or regular
spatial level-set tubes under actual laws. They do not control arbitrary
winner sets or remove FVE9. Their conclusions are not needed to prove
FVE3.

The velocity-only contact countertest VCA, blob
`851f90dde9e46e2445e625e5118e1fe98ebcd57b`, excludes a projected maximum
estimate from its specified contact information alone. FVE3 is only
the displayed one-sided equation, so it does not assert such an
estimate. The exact kinetic target remains unresolved.
