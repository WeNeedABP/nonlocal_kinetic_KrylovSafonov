# Independent audit of the reciprocal ground reconstruction

Date: 2026-11-17 UTC. Auditor: /root/audit_pressure.
Candidate: RGL27 v2,
`notes/root_reciprocal_ground_change_for_actual_natural_laws.md`,
Git blob `b3b40494fff2b22ac458bd0d1bffb3608d5ab0ff`.

**Verdict: NO_GAP_FOUND at the stated product-start and finite-horizon
scope.** The direct natural moment proof, reciprocal true martingale,
original even row, and NRS product-Palm to NML/NFT interfaces all check.
This is written mathematical review, not formal verification or a
martingale-problem uniqueness theorem.

Version 1, e1fc2dd881ab5f31eda6ac8d970655afa76ab49e, was read completely.
I requested the explicit reminder that a Palm application must retain
the fresh eta velocity mixed. Version 2 makes that interface precise
and preserves version 1. The Lyapunov and measure-change argument is
unchanged; no separate mathematical defect in that argument was found.

## 1. Full-tail Lyapunov bound established under the natural law

Let m=D+sigma. Pairing small marks under ORIGINAL even q gives a sum
of the centered second difference of F_p and products of first ground
and F_p differences. Uniform unit-neighborhood relative derivative
bounds make it O(F_p(v)|w|^2), so the paired small-mark generator is
bounded by C_p F_p(v). No absolute first-difference integral is asserted.

The large-mark departure part is bounded by the full natural rate.
For receivers |v'|<=2|v|+2, F_p(v')<=C_p F_p(v), so the SAME rate
bound also pays that receiver part. For the remote receivers the
precise radial exponent is

    <v>^(D+sigma) int_(|v'|>2|v|+2)
                     <v'>^(p-2D-2sigma)dv'
       <=C_p <v>^(p-sigma).

It is finite exactly for p<D+2sigma. This is the needed correction
to any tempting estimate by int g(v')F_p(v')dv', which would diverge
in much of the required range. The displayed bound is directly under
the given natural row and does not use an already-existing original
law or an inverse change of measure.

## 2. Stopping, concave truncation, and actual overshoots

Smooth bounded increasing concave truncations can be chosen, for
example by smoothing monotone concave approximations to N y/(N+y).
Concavity gives the jump-chain inequality

    L_Q chi(F_p)<=chi'(F_p)L_Q F_p<=C_p chi(F_p),

with the canonical ordinary drift satisfying the usual chain rule.
Their bounded C2 velocity tests are legitimate for the natural
semimartingale after localization. For a stopped path, its active
pre-stop nonnegative expectation is at most its full stopped
expectation. Gronwall therefore bounds the latter uniformly, and
monotone convergence retains the complete exit overshoot.

The same proof works with any additional bounded localization stopping
time. Thus the moment estimate needed below is uniform not only at
deterministic endpoints and first velocity exits but also along the
further localizations of the reciprocal martingale. Arbitrary position
or incoming history requires no spatial moment in this velocity-only
calculation. The initial eta moment has precisely the stated range.

## 3. Reciprocal martingale and both initial laws

The full conjugation identity is exactly

    L_Q(1/g)=-(L_qg/g)(1/g).

Its paired integrals are justified by the just-proved p=m Lyapunov
range. Multiplying by exp(int H) gives a positive local martingale.
Its random initial density has expectation one because

    eta(v) a/g(v)=r(v).

Choose m<p<D+2sigma. The stopped moment bound controls the
p/m-th moment of the density, uniformly over the localizations,
and p/m>1. This gives uniform integrability and hence a TRUE
martingale, including the receivers at exit jumps. There is no
circular invocation of NML to establish this initial measure change.

The note distinguishes M_t, which changes the initial receiver from
eta to r, from M_t/M_0, which preserves the eta initial law. Since
1/M_0 is bounded, the latter also causes no integrability issue.
The incoming spatial/color/history law stays unchanged only because
the receiver at this birth is independent with the literal eta law.

## 4. Compensator and canonical drift after tilting

At a jump the density ratio is g(v)/g(v+w), which turns Q nu into
the complete original q nu. For a fixed symmetric truncation radius,
the drift correction is int_small w(q-Q)nu. That integral is
absolutely convergent near zero since q-Q=O(|w|), and adding it to
the original natural paired drift leaves PV int_small w q nu=0.
No continuous velocity martingale appears; the position drift remains V.

The same identification can be seen directly by the product formula:
in the drift of M_t F(X_t,V_t), the reciprocal harmonic potential
cancels its own finite-variation exponential and the jump cross term
changes Q to q. This verifies that the compensator calculation is
about the given actual law and its same predictable history kernel.
No uniqueness or new Markov selection is used.

Strict positivity and finiteness of M_H yield mutual absolute
continuity on the finite horizon. The inverse density at time t is
therefore exactly g(V_t)exp(-int_0^t H)/a, as claimed.

## 5. NML/NFT and actual Palm births

The reconstructed original law has the precise receiver r and an
actual predictable even stable-comparable row. The original maximal
estimate uses only those facts. Applying the inverse bounded ground
density at its actual velocity exit gives the extra R^(-D-sigma)
factor, recovering the sharp natural path tail and every moment below
D+2sigma. The actual flagged count, when present, retains its own
Poisson moments under the natural law; count/path independence is
not assumed in Holder's inequality.

The inverse density is also exactly the terminal ground and bounded
potential required by NFT. Applying NFT to mixtures of product births
retains the fixed positive age buffer and the actual incoming measure.

For NRS, conditioning on reset time, incoming position/color, and
possibly incoming history is allowed, while the fresh eta receiver
must still be integrated. Conditioning additionally on its realized
new velocity would produce a point-mass initial receiver and is
explicitly excluded in v2. With that convention the optional Palm
continuations are the actual natural laws to which the theorem applies.
The Borel spatial graph is already a zero path-occupation event and
passes through the EQUIVALENT finite-horizon laws directly.

## 6. Inputs and scope

The entire RGL v1 and v2 delta were read, along with the complete
NRS v1 and NML v2 sources in this run. NFT v1 was authored by this
reviewer; the present audit independently checks the NEW inverse-law
premise which permits its use after NRS, not a second independent
audit of NFT itself. NRS has a separate written independent audit.

This closes the product-born weak-law representation issue. It does
not sum the full spatial frequency shell, transfer arbitrary future
selection, establish spatial overlap, or settle the classical target.
