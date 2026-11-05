# The clock information retained by a random-reset spatial minorant

Date: 2026-10-25. Author: /root/solution_overlap.
Status: exact auxiliary probability identity, author checked. No structural
clock-observability estimate is proved.

## RCIc1. A precise interface for the saved RRG minorant

The saved reset_regeneration_probe.md (RRG1--2) proves, in its explicit
one-dimensional finite-cutoff scope, a common phase-state minorant at a first
reset after its physical time has been forgotten. This does not imply the
joint clock-state overlap used by ESO. The following identity measures exactly
what a near-extremal solution must retain in the forgotten clock.

Let L be an initial binary label with equal probabilities. For each label use
a specified actual law and a bounded observation time Theta<=T. A typical
choice is the first added reset time, capped by T and the comparison exit.
Let Y be the observed phase state, together with any common reset/exit flag
needed to distinguish the observation convention. It does not contain Theta
or L. Keep full exit records as required by the actual Dynkin interface.

Write mu_i for the probability law of Y conditional on L=i, and let

    kappa = ||mu_0 wedge mu_1|| in [0,1].

Suppose F=F(Theta,Y) takes values in [0,1], and set

    d = E|F-L|^2.

For a high/low solution comparison F is the single bounded solution evaluated
at the physical time t_0-Theta and the phase state Y. Its near-extremal error
d is bounded by ESO, FRE, or the new capped-reset linear estimate CLR.

Then

    E Var(F | Y) >= (sqrt(kappa)/2 - sqrt(d))_+^2.   (RCIc1.1)

In particular a positive state-only minorant and vanishing near-extremal
error force nonzero temporal variance at the same observed phase state.
This is a necessary clock term, not a lower bound for joint clock-state
overlap.

## RCIc2. Proof and the exact posterior decomposition

Let beta(Y)=E[L|Y]. The Bayes squared loss after forgetting the clock is

    V_Y = E Var(L|Y) = E beta(1-beta).

With the equal-mixture convention,

    kappa = 2 E min(beta,1-beta),     V_Y >= kappa/4. (RCIc2.1)

Let P_Y be orthogonal conditional projection in L2. The triangle inequality
for I-P_Y gives

    sqrt(V_Y)
      = ||(I-P_Y)L||_2
      <= ||(I-P_Y)F||_2 + ||(I-P_Y)(L-F)||_2
      <= sqrt(E Var(F|Y)) + sqrt(d).

Rearrangement proves RCIc1.1. This argument uses arbitrary probability
measures and no conditional spatial or temporal density.

There is also an exact clock-posterior formulation. Put
gamma(Theta,Y)=E[L|Theta,Y]. Conditional variance decomposition yields

    E Var(L|Y)
      = E Var(L|Theta,Y) + E Var(gamma|Y).          (RCIc2.2)

The first term is at most d, since the conditional expectation minimizes
mean square loss among functions of (Theta,Y). Therefore

    E Var(gamma|Y) >= kappa/4-d.                   (RCIc2.3)

The terminal-prediction martingale in DFR and the forward label posterior
must not be confused with this observation-time posterior. RCIc2.2 is simply
a disintegration identity for the specified observation.

## RCIc3. The exact clock coupling that would have to be controlled

Disintegrate the equal-mixture law as
law(Theta,Y)=pi(dy) alpha_y(dt). Draw Theta' conditionally independently from
alpha_Y, on an enlarged probability space. Then

    E Var(F|Y)
       = 1/2 integral pi(dy) alpha_y(dt) alpha_y(ds)
                         |F(t,y)-F(s,y)|^2.       (RCIc3.1)

Thus an admissible way to use a state-only minorant would be a structural
upper bound on this specific conditional temporal oscillation. Independence
of the original Poisson clock before observing Y does not make alpha_y the
unconditional exponential law: the landing state depends on the clock.

If a particular F has a temporal modulus omega on the observation region,
the right side is at most

    1/2 E omega(|Theta-Theta'|)^2.                 (RCIc3.2)

If its entire temporal oscillation at each fixed y is at most omega_T,
then conditional variance is at most omega_T^2/4. Combining with RCIc1.1,

    d >= (sqrt(kappa)-omega_T)_+^2 / 4.            (RCIc3.3)

This recovers the clock-free usefulness of a stationary comparison
(omega_T=0), and identifies the precise additional input for a slowly
time-varying one. No temporal modulus for the unrestricted target is supplied
by this lemma.

## RCIc4. Application to actual added resets and scope

Assume a specified pair of stopped reset laws has a common state-only
observation minorant of mass kappa_*>0. If CLR is used with bounded likelihood
B=(1+A)C and starts within epsilon of opposite extrema, its bounded stopped
endpoint estimate gives d<=B(epsilon+eta T). Hence

    E Var(f(t_0-Theta,Y) | Y)
       >= (sqrt(kappa_*)/2
                       - sqrt(B(epsilon+eta T)))_+^2.  (RCIc4.1)

All original residual jumps remain in these laws and in the conditioning.
The RRG minorant may be inserted only when its actual-law, spatial-crossing,
velocity, horizon, and observation hypotheses have been fitted to the
comparison region. Its global finite-cutoff proof is not silently asserted
to supply a local full-class stopped minorant here.

Equation RCIc4.1 makes the missing physical-time information explicit. It does
not pay it. Neither unconditional clock densities, weak convergence of
positions, nor source-weighted velocity reset energy alone bounds the
conditional temporal expression RCIc3.1. A proof of such a bound, or of direct
joint clock-state overlap, remains necessary for this route to resolve the
target.

