# Audit of the finite phase level-set complexity power gap

## CANDIDATE_VERSION

Complete `phase_complexity_gap.md`, PCG1–PCG3 and its limitation,
Git blob `384d3c77360d67ce8d4062a5c64f49fd36bc5e56`.
The frozen source was verified before review and not edited.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate written review by `/root/profile_reviewer`, 2026-10-24.
The reviewer read the complete corollary and independently reconstructed
the superlevel comparison and its quantitative conclusion. The reviewer
had just read and audited both complete dependencies FHG and PVG,
including the actual contact processes and empirical discrepancy proof.
The author supplied the proposed midpoint-superlevel mechanism before
review. This is an inherited-context written LLM check, not a blinded
review, formal verification, or external expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

Checked: d=1, fixed ellipticity and `0<sigma<2`, globally bounded real
classical periodic profiles with the stated global essential extremal
sandwich, frequencies above a fixed positive lower bound, and a fixed
finite bound N on the number of open arcs in every phase superlevel
set of the receiving average g, for every x in the specified interval.

The conclusion is `osc_(q,K)(U)^2<=C_(K,N,omega_min)e`, with the
structural parameters implicit. Constants are independent of frequency,
temporal derivatives, pulse sharpness, and oscillation threshold.
The hypothesis concerns the velocity average g, not individual
velocity sections of U. It does not follow from the full target's
hypotheses. No unbounded-complexity, higher-dimensional, or full-target
conclusion is asserted.

## VERDICT

**NO_GAP_FOUND** in the complete frozen PCG1–PCG3 scope.

## ISSUES

No material issue found. The final reference to a separate spatial
complexity result is contextual and is not a premise of PCG. This
audit does not supply an additional review of that separate result.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. The sampling parameters can be fixed independently of oscillation

Set `d=1/(32N)`. PVG's explicit Fejer discrepancy estimate first
chooses M and n, then the inverse-speed accuracy eta and slow scale S,
using only d, the lower frequency bound, and fixed structural data.
The finite support construction consequently fixes its horizon,
comparison rectangle, speed bounds, and positive success probability
p_0 independently of the profile's oscillation nu. Chebyshev gives
the claimed `|I|/8` discrepancy bad-set bound for every successful
path. Independent upper and lower contact processes have joint
success probability at least p_0 squared. Removing their two bad
sets leaves at least `3|I|/4`, hence the asserted `|I|/2` good set.
The profile-specific small collision cutoff is selected last.

### 2. Open arcs, boundary atoms, and star discrepancy

Write the signed cumulative function as
`F(theta)=mu([0,theta])-theta/(2pi)`. Its absolute value and
its one-sided limits are at most D(mu). For a nonwrapping open arc
`(a,b)`, its discrepancy is `F(b-)-F(a)`, with the origin convention
handled by the same formula. Thus its absolute value is at most
`2D(mu)`. A wrapping arc is handled by its complementary closed
nonwrapping arc. An arc equal to the circle minus one point is also
covered: the atom at that point is a jump of F, of size at most
`2D(mu)`. Empty and whole-circle sets have zero discrepancy.

Adding over disjoint open arcs proves
`|mu(A)-Haar(A)|<=2N D(mu)` including empirical atoms lying at
superlevel boundaries. This is a deterministic uniform inequality
over all such arc sets; no independence between A and the empirical
measure is needed. On the good set, comparison through Haar gives

`|mu_+(A)-mu_-(A)|<=4Nd=1/8`.

### 3. The contact midpoint forces squared empirical error

Let `Delta=c_+-c_-`. FHG2 gives
`Delta>=nu-C_K e`. If `e>=c_K nu`, then `nu<=2` immediately
gives `nu^2<=C_K e`. In the remaining case select c_K sufficiently
small that `Delta>=nu/2>0`, and take the deterministic midpoint
`c=(c_++c_-)/2`.

For `A_x={g(.,x)>c}`, an upper sample outside A_x differs from
c_+ by at least Delta/2, including equality at the boundary. A
lower sample inside A_x differs from c_- by more than Delta/2.
Markov's inequality for their squared errors therefore gives

`mu_+(A_x)>=1-4E_+/Delta^2`,
`mu_-(A_x)<=4E_-/Delta^2`.

Subtracting and using the deterministic discrepancy comparison yields

`1-4(E_++E_-)/Delta^2<=1/8`,

so `E_++E_->=7 Delta^2/32` at every point of the good set.
This estimate needs neither a temporal modulus nor a phase-variation
bound.

### 4. The random good-set integration uses unconditional energy bounds

The good set can depend on both paths, but its measure lower bound
holds pathwise on their joint success. Integrating the previous
inequality and taking expectation gives a lower bound
`c Delta^2 |I| p_0^2`.

For the other side, enlarge the good set to I and drop the other
path's success indicator. Each empirical squared error is an average
over finitely many designated crossings. Full lower ellipticity
controls the discrepancy between U and g by Gamma on the bounded
receiving region; the FHG2 maximal martingale bound controls the
discrepancy between U and its contact value. Coarea costs the fixed
speed upper bound and the designated intervals are disjoint. Thus
the remaining two unconditional expectations are bounded by `Ce`.
There is no conditioning of a jump compensator on success.

This proves `Delta^2<=Ce` and hence the asserted oscillation bound.
For zero defect apply the same argument with arbitrary positive
error parameters. All sampling and support constants remain fixed
as those parameters decrease.

### 5. Examples and exact limitations

A nonconstant real trigonometric polynomial of degree at most N has
at most 2N zeros, counted with multiplicity, at a nonidentical level.
Each proper positive arc consumes the corresponding boundary
multiplicity, including even-multiplicity tangencies that split
positive arcs. It therefore has at most N superlevel components.
Identically equal levels give the empty set, and levels outside the
range give empty or whole-circle sets. Thus the stated inclusion of
the fixed-degree high-frequency theorem is valid.

For a smooth real g bounded by one, the one-dimensional level-set
formula also gives phase variation at most 4N, since almost every
level has at most 2N boundary points and the value range has length
at most two. This observation is not used for the power estimate.
The power comes from the superlevel discrepancy comparison with
d independent of nu, not from a quantitative upgrade of PVG's
variation theorem. Velocity averaging can increase level-set
complexity, and the source correctly imposes its hypothesis on g
itself instead of inferring it from individual velocity profiles.

## SOURCE_AND_HYPOTHESIS_CHECKS

| Dependency | Frozen Git blob | Use |
|---|---|---|
| `finite_harmonic_gap.md` | `c87e9c45d3ef9e5573bce4729663128de0555998` | FHG2 scalar realization, compact contacts, stopped energy and Doob estimates |
| `phase_variation_gap.md` | `a3aca0c6f27527f6ffbf214f97790c5e0dbaf263` | PVG3–PVG5 finite slow controls, Fourier averages and discrepancy |

Both complete dependencies were read and reconstructed in the
reviewer's immediately preceding audits. Their review artifacts are
`finite_harmonic_gap_audit.md`, blob
`d7a80ce0f4f4d1ae72a6d3fe0c33d171188718c5`, and
`phase_variation_gap_audit.md`, blob
`13be3deab007afcb7ff3da45a8554fbfa2fa5056`.
No new external theorem or unchecked full-target interface is used.
