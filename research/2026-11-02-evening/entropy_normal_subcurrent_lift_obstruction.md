# Acyclic positive subcurrents need not have normal inherited lifts

Date: 2026-11-02. Author: /root/entropy_dissipation.
Status: written auxiliary counterexample, awaiting independent review.
This refutes a proposed general lifting shortcut. It is not a kinetic
law and does not refute the target Holder estimate.

## NSL1. The proposed implication

The FPE entropy threshold current is, under the whole ordinary graph,
a nonnegative scalar multiple of the old physical threshold current.
For a bounded entropy truncation one might try to lift this multiplier
through a previously constructed normal lift of the old current.
The following example shows that positive time orientation, acyclicity,
absence of cancellation in the projected current mass, and normality
of the physical subcurrent do not justify that inherited lift.

## NSL2. Two crossing causal curves

Set t0=1/2 and define a Lipschitz function on [0,1] by

    phi(t)=0                                      if t<=t0,
    phi(t)=(t-t0)^2 sin(1/(t-t0))                  if t>t0.

It is Lipschitz because its derivative away from t0 equals
2(t-t0) sin(1/(t-t0))-cos(1/(t-t0)), which is bounded, and its
derivative at t0 is zero. Let gamma_+(t)=(t,phi(t)) and
gamma_-(t)=(t,-phi(t)), both oriented by increasing t. Denote their
integration currents by T_+ and T_-, and put T=T_++T_-.
These are finite normal one-currents. Their boundaries are only their
endpoint Dirac measures. T is acyclic because its time component is
strictly positive on each nonzero curve segment.

Define a Borel multiplier b on the support of T by

    b(t,x)=1/2       on t<=t0, x=0,
    b(t,x)=1         on t>t0, x>0,
    b(t,x)=0         on t>t0, x<0.

Assign any value at the countable positive-time crossings, where the
one-dimensional current mass is zero. Extend b arbitrarily off the
support, retaining 0<=b<=1. Then

    b T = T_gamma,
    gamma(t)=(t,0)       for t<=t0,
    gamma(t)=(t,|phi(t)|) for t>t0.

Indeed the two coincident old branches have total multiplicity two
before t0 and multiplier 1/2; afterwards precisely the upper branch
is retained. The upper envelope is Lipschitz. Thus bT is a finite
normal, positive, acyclic subcurrent of T, with only endpoint boundary.

## NSL3. A normal old lift and the failed inherited subcurrent

In R^3 with coordinates (t,x,y), let pi(t,x,y)=(t,x) and lift the
two old curves to

    tilde_gamma_+(t)=(t,phi(t),1),
    tilde_gamma_-(t)=(t,-phi(t),-1).

Their sum tilde_T is finite, normal and acyclic, and
pi_# tilde_T=T. The projection has no cancellation in current mass:
each lifted branch is projected isometrically, and where projected
branches coincide for t<=t0 their orientations agree. The projection
is 1-Lipschitz. In particular the obstruction is not oppositely
oriented old currents canceling under projection.

The naive inherited lift is

    tilde_S=(b composed with pi) tilde_T.

It has finite mass bounded by the mass of tilde_T and projects to bT.
But on the y=1 branch its multiplier for t>t0 is
1_{sin(1/(t-t0))>0}; on y=-1 it is its complement. These multipliers
jump by absolute size one at every t_n=t0+1/(n pi) lying below 1.
The two boundary atoms at a crossing occur at distinct lifted points
(t_n,0,1) and (t_n,0,-1), so cannot cancel upstairs. Infinitely many
such points lie in a compact neighborhood of the interior time t0.

For a direct distributional proof, restrict a test form to a small
neighborhood of the y=1 branch that excludes y=-1. On every finite
union of disjoint intervals around t_n, Stieltjes integration by parts
identifies one Dirac boundary of magnitude one per crossing. A test
function of sup norm at most one can prescribe the alternating signs
at any finite set of these crossings using disjoint smooth bumps.
Hence the boundary distribution has variation at least N on a fixed
compact set for every N. It is not a Radon measure. Thus tilde_S is
not locally normal.

## NSL4. Consequence and precise missing premise

At each physical crossing the positive and negative multiplier
boundary contributions cancel, giving the single normal upper-envelope
path. The chosen old lift separates these cancellation pairs into
different fibers. Acyclicity does not prevent this boundary
cancellation: all paths keep increasing time.

This example does not exclude a different normal lift of bT, or a
special lift compatible with the actual entropy traces. It proves
only that the old normal lift and the physical normal-subcurrent
property do not by themselves supply one. A valid theorem must pay
the multiplier trace mismatch across identified fibers, establish an
appropriate decomposition compatibility, or construct a new lift
with its boundary controlled. Those are additional conditions, not
consequences of positivity or acyclicity alone.

Dependencies: elementary Lipschitz integration-current calculus only.
The observation motivating the test is FPE7--8 in
../2026-11-02-window/current_full_phase_reverse_entropy_balance.md;
the counterexample does not use the truth of any earlier research
claim.
