# Independent audit of endpoint bundle and uniform-defect scope

Date: 2026-11-17 UTC. Auditor: `/root/receiving_exit`.
Candidate: **EBD28 v2**, `notes/material_endpoint_bundle_and_uniform_taylor_defect.md`,
Git blob `425147c733c55feb5a38f357770b60d8e8755560`.
Verdict: **NO_GAP_FOUND in the stated auxiliary counterexample,
external-theorem criterion, coupling deduction, and count limitation.**

Version 1, blob `27683c98772567feca190e2eb6f1380aab3e4019`, had an
ambiguous sentence combining the random-u endpoint absolute
continuity with a fixed-u deterministic-direction coupling. The
candidate author repaired it after this audit identified the scope
distinction. Version 2 preserves the original geometric example,
states the distinction, and adds a narrow-age-jitter construction
that has all the stronger properties in one coupling. The following
verdict is against version 2.

## 1. The line plus positive Gaussian measure

The measure m in EBD1 is finite. Its two components are mutually
singular on the line L. Restriction to L and strong locality of the
decomposability bundle therefore give the horizontal tangent line
at line-almost every source point; adding a positive ambient density
does not change that value on the singular component.

For the line component, at fixed age a>0 the transformation
(t,u) -> (t+a,au) has determinant a. Hence its endpoint density is
1/a on the stated image of [0,1] times [1,2]. Integrating in age
gives EBD3. The allowed ages for a fixed X>0 lie in [X/2,X], so the
integral of da/a is at most log 2. Its support lies in
[0,1+h] times [0,2h]. This checks both finiteness and the bounded
unnormalized occupation density. The variable speed stays between
sqrt(2) and sqrt(5), so length occupation is also absolutely
continuous. The positive Gaussian part of m makes every ambient
Lebesgue absolutely continuous finite measure absolutely continuous
with respect to m.

The associated curve currents have finite mass bounded by the
source mass times h sqrt(5). Their boundary mass is at most twice
the source mass. This is a genuine normal-current construction.
Its source points on L nevertheless have outgoing directions
(1,u) outside the horizontal bundle. Thus the asserted endpoint
direction inference is refuted at exactly the auxiliary scope
claimed, without a stochastic or kinetic-target claim.

## 2. Primary theorem checks

The author PDF of Alberti--Marchese, DOI
10.1007/s00039-016-0354-y, was opened independently. Definition 2.6,
Proposition 2.9, and Theorems 5.5 and 5.10 use averaged curve length
and the mass density of normal currents. They do not assert that
an arbitrary boundary/source endpoint direction lies in the bundle.
The locality and rectifiable tangent statements used in Section 1
have the required scope.

The primary HTML of Arroyo-Rabasa--Aussedat--Bouchitte,
arXiv:2609.29401v1, was opened independently. Its equations 4.1--4.7
and Theorem 4.1 state precisely the supremum over C1 functions with
Lipschitz constant at most one and the limit twice the L1 norm of
the normal component. Section 5 identifies the corresponding tangent
bundle with the decomposability bundle. EBD4 retains its finiteness
and L1 vector-field hypotheses. This is an external theorem used
with attribution; the audit does not relabel it an independently
proved result.

Primary URLs checked:

- https://pagine.dm.unipi.it/alberti/ricerca/2013-15/alberti%2Bmarchese-LipschitzDifferentiability.pdf
- https://arxiv.org/html/2609.29401v1

## 3. Coupling deduction and the version-2 repair

For any admissible f, subtracting the two defect expressions leaves
only

    h^(-1) integral [f(y)-f(z+h sigma(z))] dPi_h.

Its absolute value is bounded by epsilon_h by the Lipschitz
inequality. The first marginal is exactly mu, so all source terms
cancel literally. Taking suprema in both directions proves EBD6.
The external limit then gives EBD7. There is no need to assume a
derivative of a transition kernel, endpoint regularity, or uniform
control of derivatives of f beyond its Lipschitz constant.

The repair correctly notes that the fixed-u deterministic-age
endpoint from L is a translated line, so that particular endpoint
is not absolutely continuous with respect to m. Randomizing u
gives the absolute continuity of Section 1, but cannot simultaneously
satisfy EBD5 for one prescribed fixed sigma=(1,u_0).

The added age jitter resolves both requirements in one coupling.
With A_h uniform on [h,h+h^2], (t,A_h) maps to
(t+A_h,u A_h) with determinant u>0. The endpoint density from L
is exactly 1/(u h^2) on its parallelogram. Translation mixtures of
the Gaussian source remain absolutely continuous. Moreover

    h^(-1) E|A_h-h| |sigma| m(R^2)
       = (h/2)|sigma| m(R^2),

which is bounded by the displayed EBD5 error and tends to zero.
Thus one now has a fixed deterministic vector field, exact source
m, absolutely continuous endpoints, finite normal curve currents,
and the required first-order coupling error. The normal component
on L has magnitude u and the line mass is one, so the limiting
defect is exactly 2u. The endpoint densities concentrate on shrinking
strips and are not uniformly integrable. This last fact is consistent
with, and does not refute, MAT28's stronger marginal controls.

The explicit EBD8 test can be made C1 and 1-Lipschitz without
changing its values at 0 and h or its derivative at 0: replace the
cusp only on a smaller interval around h^2 by a quadratic matching
the two affine pieces. For small h that interval misses 0 and h.
The line contribution is then literally 2-2h. This is a sequence
of tests depending on h, as required; no fixed smooth-test failure
is asserted.

## 4. SNC and the count-scale limitation

The inherited SNC file was read in full at blob
`863d8fbc9ef67d17ea20fec401d84488979db066`. Its explicit bounded
acceleration, finite-rate Gaussian reset construction, return time,
source/occupation equivalence and positive resting mass support
the claims used by EBD28. The note correctly excludes SNC from
the original zero-drift full-stable class. The resting velocity atom
would contradict the native projection anti-concentration input.

For a centered score of fixed nonzero variance under the selected
Poisson annulus, the sum over mean count c has variance proportional
to c. Dividing by c gives the stated universal L2 upper bound
of order c^(-1/2). Conditional expectation is an L2 contraction.
Using only this bound to obtain an o(r) score would require
c r^2 -> infinity. But h comparable to c r^sigma tending to zero
implies c r^2=(c r^sigma)r^(2-sigma) ->0 for 0<sigma<2.
This algebra is correct.

The qualification is essential and correctly retained: failure of
this GENERIC upper-bound method does not establish a lower bound
on the actual endpoint conditional score. An extra structural
cancellation could still improve it. Likewise, an unscaled Borel
trace from MAT28 cannot be divided by r without a new rate or a
new uniform-test estimate.

## 5. Exact conclusion

No further repair is requested. The endpoint/source inference is
false under the auxiliary hypotheses demonstrated here, including
the strengthened fixed-sigma jitter variant. The required native
repair remains a quantitative, scale-dependent uniform Taylor
defect estimate or an appropriate mass-norm approximation of source
directions by ordinary tangent currents. EBD28 neither proves nor
refutes that extra estimate for the actual full even stable law,
and it does not settle the authoritative Holder problem.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
