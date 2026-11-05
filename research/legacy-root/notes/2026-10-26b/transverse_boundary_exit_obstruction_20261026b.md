# The generic outflow obstruction persists in a narrowing transverse tube

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: auxiliary extension, self-reconstructed; separate audit requested.

This strengthens the geometry of BEO
`boundary_exit_uniform_integrability_obstruction_20261026b.md`, frozen
`0fd0fd2514a5b94ac9bf6fca83529fe8536c0f0e`. It concerns generic receiver
exit measures. It does not construct near-extremal original source
solutions, nor refute the full target or a solution-specific comparison.

## TBO1. Fixed transversality and fixed bounded inflow

Use the same IM2 finite-shell family and microperiod construction as
BEO1--2, now with the fixed receiver intervals

    J=(19/32,11/16),       J0=(5/8,21/32),

and one fixed smooth probability density H0 compactly supported in J0.
Let a(v) be fixed smooth and bounded between positive constants, equal
to v on a neighborhood of the closure of J. The original kernel is
again `K_N(v,v+w)=a(v)k_(N,epsilon_N)(v,w)` and has one fixed stable
ellipticity tuple independent of N and epsilon_N.

Choose one fixed L>0 small enough that the original base process Z,
started from H0, remains in J throughout [0,L] with probability at least
7/8; the same even-kernel maximal estimate as BEO2.3 supplies this choice.
Consider the deterministic moving tube with high left boundary and low
right boundary

    a0(r)=0,       b0(r)=L-r/2,       0<=r<2L.

Its relative source velocity is exactly 1/2, within LCO's transverse
interval [13/32,19/32], and its boundary velocities are 0 and 1/2.
Inject through b0 with the fixed bounded intensity

    beta(r,u)=1_(0<r<L) H0(u).

The incoming relative speed is at least 5/8-1/2=1/8. Its incoming
phase density is therefore uniformly bounded. During the injection
window the tube width is between L/2 and L, precisely a positive
transverse shell of the form l<Y<2l, with l=L/2.

## TBO2. Exact exit clock and concentration uniform in launch time

For a launch at r, use a fresh copy of the base velocity process Z
started from H0 and its physical clock

    B(s)=integral_0^s 1/a(Z_q)dq.

Before velocity exit from J, its displacement from its launch point is
exactly s, by BEO3.2. Its initial distance from the high boundary is

    s_r=L-r/2 in [L/2,L].

Therefore, on paths staying in J until s_r, the receiver hits the high
boundary with velocity Z_(s_r), at physical elapsed time

    t_exit=r+B(s_r).

It cannot return to the low moving boundary: while alive its inward
relative speed is U-1/2>=3/32>0. Its high exit occurs before collapse,
since

    t_exit<=r+(32/19)(L-r/2)
           =(32/19)L+(3/19)r<=35L/19<2L.           (TBO2.1)

Choose epsilon_N<=1/N so small that
`2 exp[-gamma (L/2)epsilon_N^(-sigma)]<=1/16`, and choose N large
enough that `36/(m0^2 N)<=1/16`. The BEO phase mixing estimate is now
uniform at EVERY deterministic base time s in [L/2,L]. With

    A_N={u in J: u/epsilon_N mod2pi in E_N},

the same period count gives |A_N|<=C/N, and for every launch r in (0,L),

    P(Z stays in J on [0,s_r], Z_(s_r) in A_N)>=3/4. (TBO2.2)

This uses mixing at the deterministic clock s_r, not at an uncontrolled
phase-selected stopping time. It is why the static high boundary and
the exact multiplier a(v)=v are useful.

Let N_N be the high spatial exit measure of all injected receivers.
Integrating (TBO2.2) over launch time gives

    N_N([0,35L/19] times A_N)>=3L/4,
    Leb([0,35L/19] times A_N)<=C L/N ->0.           (TBO2.3)

Thus no uniform absolute-continuity modulus, and in particular no
pointwise density domination, can bound this family of outgoing
measures by ordinary time-velocity Lebesgue measure. The observation
window, tube width, inflow, transversality and ellipticity tuple are all
fixed while N varies. No assertion about a density for each individual
joint exit law is needed for this measure-level obstruction.

## Scope

The boundaries have exactly the constant transverse velocities used in
the scalar crossing geometry, and the receiver uses an actual admissible
original kernel with literal kinetic transport. The counterexample is
still to a GENERIC receiver comparison on prescribed boundary records.
It does not show that these deterministic records are positive-probability
original source trajectories, produce opposite near-extremal source
colors, or invalidate an estimate exploiting that additional information.
Those distinctions are essential. The unrestricted Holder target and
the original solution-specific signed comparison remain unresolved.
