# Independent audit of the forecast-lattice maximal-tag obstruction

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Exact source read completely:
`../notes/communication_forecast_lattice_maximal_tag_obstruction.md`,
Git blob `0d68f23e71d09568e0a30f89983cb84fe6677f78`.
The literal FLR construction and its variance extension were also read;
the latter was separately reviewed by this reviewer in audit
`53b39ba28837176495624dfc19d51382dc80d770`.

**Verdict: NO_GAP_FOUND in the stated unstopped finite-hybrid theorem.**
The coupling has exactly the two prescribed marginal path laws, and the
maximal common-field conclusion follows. No general-contact communication
or source-stopped positive mass is supplied by this audit.

## 1. The second-reset synchronization is exact

For d=L/2, the two forecasts at reset one differ by L. If f is the
fractional part of the first forecast divided by L, the second rounding
threshold is f+1/2 modulo one. For f<1/2 the two rounded points differ
by L/2 outside an interval of randomizer length 1/2, and by 3L/2 inside
it. For f>=1/2 the same two differences occur with the good interval
again having length 1/2. For d=-L/2 the two outcomes are -L/2,-3L/2,
with the same probabilities. Thus M4 holds conditionally on every past.

On its first outcome, the position difference is d and the reset formula
gives zero velocity difference. Subsequent synchronous forecasts differ by
d. Since d/L-1/2 is an integer for either sign, their fractional rounding
coordinates coincide exactly. The translation relation M5 is therefore
preserved until a nonsynchronous noise input. This uses the actual lattice
rule, not merely unbiasedness or a quadratic-variation estimate.

## 2. The conditional channel transformation preserves both marginals

The selected positive stable channel is a finite independent Poisson
component of the Levy driver. On A it has one point in the specified union
of mesh cells, with the correct independent mark and uniform conditional
time. Its probability is kappa exp(-kappa)|I_N|. Since these cells lie
strictly after the first two resets for large N, the synchronization event
and the sign d on A depend only on J_rest and U_0,U_1.

Condition now on the ENTIRE J_rest path and the ENTIRE uniform sequence.
On A, whether the rotation is performed and its displacement d/w are
deterministic functions of these conditioned objects and the selected mark.
For each mark and mesh cell, rotation modulo that cell is a bijection
preserving uniform Lebesgue time. It leaves the cell, mark and count event
A invariant. Outside A the transformation is the identity.

Consequently the transformed Poisson component has its original law under
every such conditioning. It is independent of the rest driver and reset
uniforms, exactly as required for the second hybrid's marginal construction.
The first hybrid is unchanged. The argument does not assert coadaptedness;
indeed the dependence of the rotation on the full conditioned objects is
legitimate precisely because only marginal path-law preservation is used.

The possible deterministic compensation associated with removing an
uncompensated finite positive channel is included in J_rest, so the complete
driver remains the same centered symmetric stable process. No hidden drift
or altered jump compensator enters either marginal.

## 3. Coalescence and its uniform probability

On the no-wrap event, both selected times are in the same deterministic
mesh cell. No reset occurs between them. All other noise increments are
synchronous, so their potentially infinite activity cancels exactly in
the path difference. After the later selected jump,

    Delta V=0,
    Delta X=d-w(S^1-S)=0.

This identity persists until the next reset and supplies a nonempty open
common-phase interval inside I. Both signs of d give the same cancellation.
The no-wrap probability conditional on the mark and cell is
1-|d|/(w Delta), at least 1-r/(2W). Combining its lower bound 1/2 with
the conditional synchronization probability 1/2 and |I_N|>=1/4 gives
the displayed c_*=kappa exp(-kappa)/16.

No union over all mesh cells and no ordinary-time tube estimate is used.
The interval length can tend to zero; only the probability of SOME common
phase episode stays bounded below.

## 4. The common-field conclusion and stopping boundary

At any common phase and the same actual time, the values of one field
g_N coincide. If the target constants are separated by more than 2delta,
both maximal errors cannot stay below delta. The union bound under the
verified coupling proves M1. The scalar inequality

    |b-gamma_0|^2+|b-gamma_1|^2
       >=|gamma_0-gamma_1|^2/2

proves M2 after taking the path suprema and expectation. Continuity of the
field gives ordinary measurable suprema on cadlag paths; the open episode
also contains a rational observation time.

The source explicitly restricts its claim to the unstopped laws. A stopped
application must subtract the true probability that either marginal exits
before coalescence. No such survival lower bound is derived here. The
exact lattice equivariance in Section 1 is also essential: replacing it
by small velocity quadratic variation or approximate phase closeness
would leave the synchronization and time-shift argument unproved.

The theorem therefore genuinely separates maximal native-field retention
from FLR/FLV's ordinary-time purity. It does not by itself prove that the
full native package of RSC/VCR must communicate for arbitrary contact sets.
