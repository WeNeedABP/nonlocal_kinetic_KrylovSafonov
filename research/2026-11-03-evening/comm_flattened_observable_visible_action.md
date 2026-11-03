# Finite action for a flattened observable, and the untransferred occupation

Date: 3 November 2026. Author: `/root/communication`.
Status: exact pointwise auxiliary lemma and exact local drift obstruction;
independent reconstruction requested. Abbreviation: FVA.

The point of this note is to remove the tiny-amplitude invisible modes
behind PFO from an observable row replacement. It does not transfer the
original law's energy budget to the replaced law, and does not prove the
target Hölder estimate.

## FVA1. A plateau makes the visible correction finite

Write sigma=2s and nu(dw)=|w|^(-d-sigma)dw. Let u be a bounded classical
profile with 0<=u<=1 and let k(z,w) be even in w with bounds
lambda<=k<=Lambda. Here z=(t,x,v). Fix 0<epsilon<1/4 and a smooth
function phi:[0,1]->[0,1] such that

    phi=0 on [0,epsilon],     phi=1 on [1-epsilon,1].

Let a(t,w) be any even deterministic additive reference in the same
ellipticity interval. At a source in either strict color region

    u(z)<=epsilon/2,      or      u(z)>=1-epsilon/2,        (FVA1)

put g(z)=phi(u(z)) and define the even set

    S_z={w: g(t,x,v+w)!=g(z) or g(t,x,v-w)!=g(z)}.         (FVA2)

Define the replaced row at such a source by

    k_vis(z,w)=a(t,w)+(k(z,w)-a(t,w)) 1_(S_z)(w).          (FVA3)

It is even, jointly measurable in the input sigma-algebra, Borel for
Borel input, and retains the SAME ellipticity interval. Since both
increments of g vanish outside S_z, direct full integration gives

    L_(k_vis)g=L_k g,       L_(k_vis)(g^2)=L_k(g^2),
    Gamma_(k_vis)g=Gamma_k g.                             (FVA4)

The same assertion holds for any finite list of functions of u that
are constant on the two displayed plateaus, using the union of their
visible sets. Neither an infinite list nor a semigroup identity is
being inferred.

Whenever w belongs to S_z, at least one of the two increments of u has
magnitude at least epsilon/2. Mark reflection preserves nu and k is
even, so

    nu(S_z)<=2 nu{|u(t,x,v+w)-u(z)|>=epsilon/2}
           <=8 Gamma_k u(z)/(lambda epsilon^2).           (FVA5)

Consequently the reference discrepancy satisfies the exact pointwise
bound

    b_vis(z):=integral |k_vis-a|^2 dnu
       <=8(Lambda-lambda)^2 Gamma_k u(z)
                                  /(lambda epsilon^2).   (FVA6)

The right side is finite for the supplied classical bounded profile.
Continuity of u in v and the positive plateau margin also imply that
S_z misses some positive source-dependent neighborhood of w=0.
No uniform cutoff or cutoff regularity is asserted.

This lemma makes the action proportional to the ORIGINAL profile
energy at the SAME source. In PFO's tiny oscillatory regions the
flattened observable is completely constant, S_z is empty, and this
observable requires exactly zero correction.

## FVA2. Exact original-law consequence, with its measure identified

Suppose an actual original law has generator T+L_k, and u is backward
harmonic for this law until a genuine stopping time tau. If its source
values remain in the union of the two regions (FVA1) before tau, then
the usual bounded-martingale energy identity gives

    E_original integral_0^tau b_vis(Z_r) dr
      <=8(Lambda-lambda)^2/(lambda epsilon^2)
             E_original integral_0^tau Gamma_k u(Z_r) dr. (FVA7)

For example, for a deterministic incoming state the last energy integral equals
E_original[u(Z_tau)^2]-u(Z_0)^2 when the standard stopped identity
applies. The same inequality holds with any independently established
original-law energy estimate. It is only an expectation under the
ORIGINAL law. If there is a bounded forcing, its ordinary stopped
martingale correction must be included separately; no zero-forcing
identity is silently extended to that situation.

## FVA3. Why (FVA7) is not a likelihood comparison

There are three rows here: the original row k, the visible row k_vis,
and the additive reference a. Their discrepancy is as follows.

* k_vis-a is supported on S_z and has the controlled action (FVA6).
* k_vis-k is supported on the COMPLEMENT of S_z. It can change every
  sufficiently small mark and can have infinite quadratic action.
* The energy in (FVA7) was computed with original occupation. The same
  source function Gamma_k u under k_vis occupation has not been bounded.

Thus a likelihood criterion comparing k_vis to a requires the k_vis-law
path action, which (FVA7) does not supply. A likelihood criterion comparing
k to k_vis instead pays the complementary discrepancy, which (FVA6) does
not bound. Preserving g,g^2 at each state is insufficient to identify
their laws: the new hidden phase trajectory changes future values of
their state-dependent generator responses. Such identification would
need a separate closed generator on the observable or an occupation
argument. No such closure is assumed here.

Even the sign of the generator of the flattened observable is worth
keeping explicit. In the lower plateau all receiving g values are
nonnegative and g=0, so L_k g>=0. In the upper plateau g=1 and all
receiving values are at most one, so L_k g<=0. The transport and time
derivatives of g vanish within a plateau. The identities in (FVA4)
therefore preserve these one-sided drifts, rather than making g a
martingale.

## FVA4. Visible corrections cannot always preserve a one-sided drift of u

The following exact local test rules out the additional inference that
changing only visible marks automatically keeps the ORIGINAL u a
supermartingale in the lower color region. Fix distinct positive
constants kappa,a0, dimension one, a frequency omega, and

    A_sigma=integral (1-cos w)|w|^(-1-sigma)dw.

For t<=T put

    u(t,x,v)=b+A exp[kappa A_sigma omega^sigma(t-T)]cos(omega v),
    b=epsilon/4,             0<A<epsilon/8.               (FVA8)

This is a smooth bounded exact backward solution

    (partial_t+v partial_x+L_kappa)u=0.

Its entire receiving profile lies inside the lower plateau, so g=0
and S_z is empty at every source. The only visible-row replacement is
k_vis=a0. Yet its backward drift on u is

    (partial_t+v partial_x+L_a0)u
       =(kappa-a0) A_sigma omega^sigma
            A exp[kappa A_sigma omega^sigma(t-T)]cos(omega v). (FVA9)

For a0!=kappa this takes both signs. In particular the lower-color
supermartingale inequality fails at some velocities. Reversing u
around one gives the corresponding upper-color test.

This is an exact local obstruction to keeping the one-sided drift of u
using ONLY the visible correction. It does not say that a one-sided
drift of u is necessary, that the flattened color itself leaves its
plateau in this example, or that an approximate drift budget cannot be
useful. Indeed the example remains entirely in one color. It pinpoints
the missing inference without claiming a normalized two-anchor
counterexample.

The direct next question is whether a different bounded color potential
admits an actual stopped occupation estimate under its replacement law,
or a signed original-law comparison that avoids transferring occupation.
Exact preservation of u,u^2 would restore their martingale identity but
would also restore the pointwise-to-path obstruction in PFO.

## Sources

All displayed claims are proved by the full increment integrals above.
The contrast with exact response preservation refers to
`comm_profile_exact_finite_action_row_replacement.md` (PFRR) and
`comm_pointwise_finite_action_infinite_path_obstruction.md` (PFO).
No external theorem is load-bearing beyond the explicitly assumed
stopped martingale identity for an already supplied actual law.
