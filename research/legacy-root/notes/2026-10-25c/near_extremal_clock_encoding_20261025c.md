# Actual short-time clock encoding survives small near-extremal energy

Date: 2026-10-25. Author: /root/solution_overlap.
Status: exact auxiliary example, author checked. This is not a counterexample
to the target's interior estimate or to a structural renewal-overlap theorem.

## NCE1. Full original noise and an exact classical solution

Take d=1, sigma=2s=1, and the constant full Cauchy kernel

    K(v,v+w)=1/(pi w^2).

Fix v_*=1/4. For 0<delta<1/8 put k_delta=4pi/delta and define, on the entire
target strip (including all exterior velocities),

    f_delta(t,x,v)
       = [1+exp(-k_delta t^2/2) cos(k_delta(x-tv))]/2. (NCE1.1)

This is bounded between 0 and 1 and is smooth. The Cauchy generator acts on
a velocity Fourier mode of frequency xi as multiplication by -|xi|. Therefore

    L f_delta
       = -(k_delta t/2) exp(-k_delta t^2/2)
                                      cos(k_delta(x-tv)),

and the transport derivative has exactly the same value: transport cancels
the derivative of the phase x-tv, leaving only the amplitude derivative.
Thus f_delta is an exact classical solution with source identically zero.
All original small and large Cauchy jumps are present.

## NCE2. A fixed phase point carries opposite values at nearby clocks

Put x_delta=delta/4. At the same phase point z_delta=(x_delta,v_*),

    f_delta(delta,z_delta) = (1+exp(-2pi delta))/2 >= 1-pi delta,

    f_delta(2delta,z_delta) = (1-exp(-8pi delta))/2 <= 4pi delta. (NCE2.1)

Hence its temporal oscillation over the interval [delta,2delta] tends to 1,
although the two values lie within O(delta) of opposite extrema and the
source is zero.

For the original backward comparison law from either displayed point, stop
before physical time zero and before any fixed comparison exit. ESO's exact
near-extremal energy bound gives, over these horizons of length at most
2delta,

    E integral Gamma f_delta dr <= C delta.       (NCE2.2)

For any fixed capped finite-reset parameters A,J,C, CLR or the bounded
likelihood comparison gives the same O(delta) bound, with its structural
multiplicative constant, for the original carré-du-champ along the modified
paths. The endpoint gaps are also O(delta). Thus small actual path energy
and bounded-density near-extremum preservation alone do not force a small
temporal oscillation at a phase point held fixed.

## NCE3. The exact one-sided propagation term

From the later low point at physical time 2delta, the actual backward path
has deterministic transport toward x_delta-delta v_*=0 during a delay delta.
At physical time delta the value near phase (0,v_*) is low, since its cosine
phase is -pi. This is compatible with low-value martingale preservation.
The high value in NCE2 is at the different position x_delta.

Consequently the increment term in RCE4,

    E[F(r,Z_r)-F(r,z)],

can have order one even when the source contribution is zero and the
near-extremal energy tends to zero. Replacing actual continuation by holding
z fixed would lose precisely this transport effect.

## NCE4. Scope and why this does not refute the target

The two observation times approach the initial boundary t=0. They are not
in the requested fixed interior interval (1/2,1). At any fixed positive
interior time, the factor exp(-k_delta t^2/2) suppresses this family.

Also a bounded-rate reset observed over a horizon O(delta) has success
probability at most O(J delta). It cannot supply RRG/RCE's fixed positive
common renewal mass while delta tends to zero. Thus this example does not
refute the proposed two-stage clock-entropy bound under structural common-mass
and interior-history hypotheses. It refutes only a direct inference from
small near-extremal path energy to fixed-phase temporal flatness without
paying transport, observation mass, and time geometry.

