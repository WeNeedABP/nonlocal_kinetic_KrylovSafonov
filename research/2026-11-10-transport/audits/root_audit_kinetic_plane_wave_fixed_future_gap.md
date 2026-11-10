# Independent audit: fixed-future kinetic plane-wave synchronization gap

Date: 2026-11-10 UTC. Auditor: /root.
Source: KPG version 2,
notes/kinetic_plane_wave_row_gap_and_synchronous_coupling_obstruction.md,
exact blob ddf49e612a04347725bb6840f98a1f8d1d51e68b.
Status: CHECKED in the limited diagnostic scope below. This is not a
counterexample to the authoritative problem or to general controlled coupling.

## Exact original equation and fixed time interval

I reconstructed the plane-wave calculation. With
eta_N=N(1+T_*-t), T(Nx+eta_N v)=0. Since
A_N'=kappa |eta_N|^sigma A_N and
L_1 cos(eta_N v)=-kappa |eta_N|^sigma cos(eta_N v),
the native backward equation TW_N+L_1 W_N=0 holds at every phase
point throughout [0,T_*]. The diagonal alpha_N=exp(-2 C_* N^sigma)
gives A_N(T_*)=alpha_N^(3/2)/N^2, exactly, and this is its maximum.
There is a fixed coupling interval [t_0,T] and a strictly positive
future buffer T_*-T. The example does not rely on a shrinking terminal
layer.

Full stable integration gives A_W+|TW| <= C A_max N^sigma
and bracket <= C A_max^2 N^sigma. These are the stated
o(alpha_N) and o(alpha_N^2). Bounds for the pointwise field and all
receiver bit errors follow directly from 0<W_N<=3A_max.
The compact-classical version retains the exact field on twice the
original box and incurs only a full velocity-tail error tending to
zero for each fixed N. The prescribed classical-first limit is kept.

## Selector gap

On the two boxes, the phase is within 2 epsilon_0 of 0 or pi,
uniformly throughout [t_0,T]. For |w|<=1/[N(1+T_*)],
2(1-cos(eta_N w))/(eta_N w)^2 >=11/12. Also
A_N eta_N^2/alpha_N^2>=1 on that fixed interval.
The selector arguments therefore have opposite signs and absolute
values at least 1/4. Since psi(1/4)=1/sqrt(17), their row gap is
at least 4/sqrt(17). Two allowed perturbations of magnitude at most
1/4 can reduce it by at most 1/2, leaving a strictly positive
structural gap gamma. These are one common folded row evaluated at
two states, not two independently assigned bit-dependent rows.
The two center positions are pi/N apart and their velocities agree.

## The coupling conclusion actually proved

In a common filtration with the stated marginal compensators, the
diagonal joint jump measure is dominated by either marginal. For the
component-1 annulus r<|w|<=r_N, its non-diagonal mass is therefore at
least gamma times the annular stable mass while both states remain
in their boxes. For each positive r this is a finite-rate counting
argument, and its lower bound diverges as r decreases.

I checked the killed no-event survival step: the hazard before the
first box exit is at least c_r; exit adds killing and cannot increase
survival. Thus P(no non-diagonal event up to h, tau_loc>h)<=exp(-c_r h).
Right continuity gives tau_loc>0 almost surely at the interior
starting points. Letting r decrease and then using a countable set
of positive h proves that no positive initial constant-difference
flight leg exists. The argument retains the unmatched infinite
small-jump activity. It does not condition it away. No lower bound
uniform in N for tau_loc is needed or asserted.

## Limits

The field has only one near-zero bit and lacks the required two-anchor
oscillation. The conclusion is specific to coadapted couplings with the
specified compensators and to a continuous, in particular constant,
velocity-difference leg. It does not rule out a coupling retaining the
unmatched jumps, equality at a single random time, anticipative
couplings with different common-filtration compensators, or a proof
using the missing two-anchor information.

The source is CHECKED with these restrictions. The synchronization
condition cannot be inferred from cheap native work, nearby phase
states and the exact original equation alone, even with the fixed
future buffer. No target resolution is claimed.
