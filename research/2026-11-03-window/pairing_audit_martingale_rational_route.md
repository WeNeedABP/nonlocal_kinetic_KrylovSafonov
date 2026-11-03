# Independent audit: martingale rational-route entrance and true cones

Date: 2026-11-03. Reviewer: /root/intrinsic_pairing.

CANDIDATE_VERSION:
communication_martingale_rational_route_countermodel.md,
f5b03a34520a5aad7f8f5f201627dc3c0d89bca4.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Read the complete candidate and reconstructed its randomized rounding,
two-step coalescence, infinite entrance, route filtration and source
pasting. The underlying rational-line/Cantor geometry is the reviewer's
TFC construction; the new martingale entrance is the other agent's work.
This receipt is independent for that new entrance and its consequences,
not an independent authorship claim for TFC.

VERDICT: NO_GAP_FOUND in the explicitly non-stable diagnostic scope.

## 1. The shared-uniform rounding estimate is exact

For \(R_e(z,U)=e(\lfloor z/e\rfloor+
1_{\{U\le z/e-\lfloor z/e\rfloor\}})\), averaging in a uniform \(U\)
gives \(E R_e(z,U)=z\), with error at most \(e\).
For a fixed \(U\), this is a nondecreasing map of \(z\).
If \(|z-z'|<e\), the two rounded values can differ only on uniform
threshold intervals of total length \(|z-z'|/e\), including the case
where a grid boundary lies between them. For larger separations the
trivial probability bound one applies. This proves MRT4 without a
continuity assumption on the rounding map.

The actual time gaps satisfy the uniform dyadic comparisons in MRT1.
In particular, multiplying a velocity error \(d_N=e_N/\Delta_N\)
by either neighboring time gap costs only a fixed multiple of \(e_N\).

## 2. Two common coarse positions erase both state discrepancies

At index \(N\), the \(N\) and \(N+1\) finite entrances have position
difference \(O(e_N)\) and velocity difference \(O(d_N)\). Their next
predicted positions therefore differ by \(O(e_N)\), so the first
common coarse rounding fails with probability at most
\(Ce_N/e_{N-1}\).

If the positions \(p_{N-1}\) agree, the incoming velocities at that
point need not agree: their difference is the preceding \(p_N\)
difference divided by \(\Delta_{N-1}\). After the following flight,
the next predicted positions still differ by only \(O(e_N)\).
The fresh second shared uniform fails with probability at most
\(Ce_N/e_{N-2}\).

Once \(p_{N-1}\) AND \(p_{N-2}\) agree, the velocity \(q_{N-2}\),
which is their difference quotient, agrees exactly. All coarser
states then agree by the deterministic common-coin recursion.
This is why one matching position would not have sufficed.

For the displayed grids,
\[
 e_N/e_{N-1}=2^{-2N-1},
\]
and the second ratio is smaller. The failure probabilities are
summable, uniformly in the source triple \((s,y,v)\).
Borel--Cantelli thus gives eventual equality at each fixed index.
A countable intersection handles all indices simultaneously.
The coordinatewise limit is Borel on its Borel convergence set;
the uniform parameterwise probability-one assertion permits random
source data by conditional integration.

## 3. The entrance has exact kinetic position and right velocity

The recursive jump increments satisfy
\(|q_k-q_{k+1}|\le d_k\). Since
\(\sum_{j\ge k}d_j\le C\varepsilon2^{-k^2-k}\),
the stabilized velocity obeys \(q_k\to v\) and has finite total
variation. The finite position identity is
\[
 p_n^{[N]}=p_N^{[N]}
           +\sum_{j=n}^{N-1}\Delta_jq_j^{[N]}.
\]
Its seed converges to \(y\) as \(N\to\infty\).
The deterministic velocity bound supplies domination of the sum,
so passage to the stabilized limit gives
\[
 p_n=y+\sum_{j=n}^\infty\Delta_jq_j.
\]
Consequently interpolation has exactly
\(Y_t=y+\int_s^tV_r\,dr\), not merely an approximately prescribed
initial position. The dyadic relation between \(t_n-s\) and \(2^{-n}\)
also yields the claimed \(O(\varepsilon u)\) velocity and
\(O(\varepsilon u^2)\) position errors near birth.
Every positive-age segment still has rational slope and intercept.

## 4. No hidden anticipation enters the martingale

The state \(p_{k+1},q_{k+1}\) is a function of the finer coins
\((U_j)_{j\ge k+1}\). The next coin \(U_k\) is independent of that
sigma-field and is revealed at the actual vertex \(t_{k+1}\).
The exact stabilized recursion gives
\[
 E(q_k\mid U_j,\ j\ge k+1)=q_{k+1}.
\]
Between two strictly positive route ages there are only finitely
many vertices, so iterating this identity proves the martingale
property there. Letting the earlier age decrease to zero is lawful
by the deterministic bound and the right limit \(V_s=v\).

The right-continuous germ at the birth is contained in the tail
sigma-field of the independent coin array; conditional on the
source triple, that tail is trivial. Revealing only the coins
available by each physical time therefore preserves the original
birth conditioning. Revealing the entire array at birth would
destroy this argument, and the candidate explicitly avoids doing so.

This is a full martingale statement at intermediate histories,
stronger than merely centered birth-to-terminal means.
Finite variation causes no contradiction: nonconstant pure-jump
martingales can have finite variation when their jumps are centered.

## 5. Repeated source pasting and geometric scope

The distinguished rate-\(\lambda\) Poisson source and its marks remain
independent of all unrevealed routing arrays. Stopping an old route at
the next source is a genuine stopping operation; the even source jump
has conditional mean zero and initializes a new independent route at
its actual POSTvelocity. Finite-horizon localization followed by the
Poisson supremum moment bound justifies pasting all segments.

Adding the independent Cantor offset changes no velocity filtration
or conditional jump mean. Its null difference set still separates the
rational-line carriers for distinct slopes outside a deterministic
null time set. Thus the whole occupation graph, uniform spatial
Frostman bound, equal marked births, genuine stopped cone currents
and singular descendant occupations follow exactly as in TFC.

The remaining failures are substantial and correctly stated:
routing corrections occur at rational predictable time atoms, their
centered two-point laws are generally asymmetric, and they have no
stable lower floor. The actual complete jump compensator is therefore
not absolutely continuous in physical time and is not an admissible
increment-even stable row. This is not a counterexample to the
authoritative regularity problem.

MOST_FRAGILE_STEP_RECONSTRUCTED:
The infinite entrance is obtained by eventual exact coalescence of
adjacent finite entrances, not by an unspecified weak-limit selection.
The same construction preserves the one-new-coin conditional mean at
every vertex and leaves only a trivial tail germ at birth.

SUPPORTING_VERSIONS:
- TFC, pairing_two_cone_fertility_geometric_countermodel.md,
  955105c3edf959b24dbea591bf27056f69a9e8e4.
- Its separate geometry audit,
  communication_audit_two_cone_geometric_model.md,
  2a15c80053298657aca42274b2f396c09c588598.

ISSUES:
No material gap found. The example rules out adding the bare
martingale property as the missing ingredient in a purely geometric
two-cone argument. It leaves the original absolutely continuous,
increment-even, full stable jump characteristics as essential unpaid
input.
