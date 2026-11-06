# Parent audit: actual-source boundary outflow concentration

Date: 2026-10-26. Reviewer: /root.

CANDIDATE_VERSION: actual_source_boundary_exit_obstruction_20261026b.md,
Git blob f174f168ae52278ae1f48de5f60e3e823b0aa140.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate parent reconstruction of the complete
ASB proof. The parent had discussed the boundary-injection route with the authors
but did not derive this concentrating construction. The complete BEO proof,
the existing separate BEO audit, and the load-bearing IM1 process construction,
Fourier characterization, two-scale limit and IM2 moments were read. This is
mathematical LLM scrutiny, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: ASB1--6 and the actual-source/common-mark measure
comparison. The invariant concentration input is checked in its finite-list
scope. No solution with opposite near-extremal colors, irregular backward
solution, or failure of the target Holder estimate is established.

VERDICT: NO_GAP_FOUND.
ISSUES: No unresolved gap found in the stated auxiliary conclusion.

## Kernel and actual pair

The IM finite shells are disjoint, so their cosine perturbations preserve one
fixed strict ellipticity pair. The smallest shell radius is positive for each
finite list. The additive small-jump and finite proposal construction is actual,
not a formal stationary measure. Its uniform circle reset gives mixing for
every initial phase law. The Fourier two-scale limit holds with the old list
fixed and forces the new conditional microscopic invariant law; the accumulated
moment errors and Chebyshev estimates give exactly the cited IM2 sets.

Multiplication by the fixed smooth positive a, equal to v on J, is realized by
the stated bounded time change. It preserves increment evenness and the fixed
tuple (lambda0/8,Lambda0). Period rescaling leaves that tuple unchanged while
accelerating the circle clock by epsilon^(-sigma).

The common channel qH* is below one eighth of each full kernel inside the
stopped source domain. In the explicit residual construction, division by a
followed by the even additive density a0 nu-p and the nonnegative finite
remainder p-qH*/a gives precisely the divided residual. Time change restores
the physical residual. Interlacing the independent physical rate-q common
clock restores EACH marginal's original full generator. The residual alone
need not be even; the proof never uses a false separate zero-drift assertion.

The original full marginal maximal bounds are therefore applicable in the
joint filtration. Their constants do not depend on the finite shell rates or
microperiod. On G the source paths remain inside the stopped domain and no
common event can occur, because its equal velocities would violate the two
disjoint velocity tubes. Consequently tau=T on G, and P(G)>=1/2 is legitimate.

## Random hit time and the launch-time change of variables

This is the most fragile new step. Fix a complete source record in G and a
base receiver path staying inside J through 2L. The receiver's displacement
is exactly its base-clock duration: a(Z)=Z. Thus its distance to the left
boundary is D(r,s)=X0(r)-s-X1(r+B(s)).

The stated slope intervals follow from the actual source velocity bounds and
Z>=19/32:
D_r lies in [-17/32,-15/32] and D_s in [-39/38,-37/38].
These statements can be read as Lipschitz difference quotients, so no
differentiability of the jump paths is required. All source times used are
at most (468/185)L<3L; extending that claim to all s<=2L would have been
invalid, and the candidate explicitly avoids doing so.

The root S_r is unique, lies between 437L/780 and 38L/37, and is therefore
inside (L/2,2L). Comparing two roots directly gives inverse Lipschitz
constant at most (39/38)/(15/32)=208/95<3. The receiver stays strictly
inside the right boundary until the left hit because the derivative of its
distance from the right boundary is at least 5/38. Thus the selected root
really is the first spatial exit, before the source stop or velocity exit.

For a fixed base path, the bi-Lipschitz change of variables bounds the
launch-time integral of bad exit phases by three times the deterministic
base-time integral on (L/2,2L). Fubini then permits the uniform deterministic
time mixing estimate. No mixing estimate is applied at a phase-dependent
stopping time. Sharing a base path across this integration is only a
coupling representation of the integral of individual receiver laws.

## Exact mass comparison and logical scope

On G every inflow gate is open for r in (0,4L/5). The survival error is at
most 1/8 and the bad-phase contribution at most (9/2)L eta_N. For
eta_N<=1/45 the concentrated high-exit mass conditional on that record is
at least qL/2. Averaging over the ORIGINAL G of probability at least 1/2
gives nu_N(A_N)>=qL/4.

For the SAME full-record original common-mark measure, the mass of the
velocity set is at most 3qL |A_N|/|B*|, which tends to zero. Its total mass
stays between (3/2)qL and 3qL. All fixed constants, the tube scale, inflow
bound, time interval and ellipticity tuple are independent of N. Hence
normalizing cannot remove the failure of uniform absolute continuity.

The construction retains the literal target transport, actual source
record, physical clock, fresh receiver law and exit overshoots. It blocks
a generic UI, Lp (p>1), or bounded-density transfer to this original
reference measure. It provides no opposite solution colors. A signed,
solution-specific comparison using the original PDE energy remains open;
the unrestricted Holder target is not refuted.
