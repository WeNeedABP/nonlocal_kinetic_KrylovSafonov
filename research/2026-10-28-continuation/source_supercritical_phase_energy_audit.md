# Independent audit of supercritical actual phase energy

Date: 2026-10-28. Reviewer: `/root/l1_countertest`.
Source: `source_supercritical_phase_energy.md`, Git blob
`949229a264af502508ae6230ff7a87a02d079adf`.
Verdict: **NO_GAP_FOUND** in SPE1--SPE6 and their stated one-dimensional,
`1<sigma<2`, time-erased occupation scope.

The reviewer read the complete source and reconstructed the argument
from the actual semimartingale characteristics. MFC1 was also inspected,
but its velocity-zero occupation consequence can be derived internally
from SPE3 as recorded below. No free-path projection theorem, Markov
property, initial first moment, or fixed-time phase density is used.

## 1. Conditional maximal increment estimate

After a stopping time S, split at R=h^(1/sigma). The compensated jumps
of size at most R have conditional quadratic variation bounded by
C Lambda h R^(2-sigma); conditional Doob and Cauchy--Schwarz therefore
give an expected maximal size bounded by C sqrt(h R^(2-sigma)). The
jumps larger than R have expected total absolute size bounded by
C Lambda h R^(1-sigma), which is finite precisely because sigma>1.
The symmetric annular integrals vanish for every truncation radius, so
the decomposition introduces no drift. Both bounds are C h^(1/sigma).

The argument concerns V_(S+u)-V_S, whose initial value is zero. It does
not require E|V_S|<infinity. Stopping at T and extending constantly
only replaces the compensator by zero after T, preserving these upper
bounds. Conditional versions follow by multiplying by arbitrary
nonnegative bounded F_S-measurable tests; square integrability of the
small-jump martingale and integrability of the large-jump sum follow
from the same deterministic compensator bounds.

## 2. Convex velocity occupation on a stopping interval

For eta_r(v)=sqrt((v-a)^2+r^2), convexity makes every symmetric second
difference nonnegative. At |v-a|<=r, the annulus 4r<=|w|<=8r gives

    eta_r(v+w)+eta_r(v-w)-2eta_r(v)
        >= 2|w|-2 sqrt(2)r.

Including the factor one half in the symmetric generator changes only
the constant. Its stable annular integral is bounded below by
c r^(1-sigma). This proves SPE3.2 uniformly in the predictable control.

All terms in the stopped jump formula can be justified directly. The
global symmetric difference is bounded above by

    C min(|w|^2/r, |w|),

using ||eta_r''||_infinity<=1/r and the 1-Lipschitz bound. Hence

    0 <= L_t eta_r(v) <= C Lambda r^(1-sigma)

globally, including for unbounded v. The compensated small-jump term
is square integrable after the usual finite stopping localization;
the large-jump term is integrable. The endpoint DIFFERENCE is bounded
by |V_D-V_S|, so the conditional increment estimate licenses removal
of localization without an initial moment. Optional sampling therefore
gives exactly the nonnegative occupation bound in SPE3.1 for arbitrary
S<=D<=min(S+h,T).

The distinction between V_t and V_(t-) has no effect under dt. This
uses countability of the jump times of each cadlag path, not a density
of any velocity marginal.

## 3. Positive-band excursion count

The first entrance into the closed inner band [c,C], followed by the
first exit from the open outer band (c/2,2C), gives stopping times for
the usual completed right-continuous filtration. At a finite entrance,
right continuity and the closed target give V_S in [c,C]. Any outer
exit requires an increment of size at least c/2. Thus an h_0 with
C_0 h_0^(1/sigma)<=c/4 gives conditional probability at least one half
that the excursion lasts h_0. In particular the conditional mean of
its length clipped at h_0 is at least h_0/2.

The intervals [S_n,min(E_n,S_n+h_0)] for S_n<=T have disjoint interiors
and all lie in [0,T+h_0]. Summing their lengths and using Tonelli proves
E N_T<=2(T+h_0)/h_0. Freezing at T is used only in this count; a final
active excursion then lasts forever and contributes its full clipped
length. No lower jump bound after T is needed or asserted. The positive
gap between the inner and outer boundaries prevents an instantaneous
exit/reentry ambiguity. Endpoints have zero time occupation.

## 4. Spatial windows and legitimate stopping intervals

On each active excursion before T, V stays in (c/2,2C), so X is
strictly increasing and X_t-X_s >= (c/2)(t-s). The construction in SPE5
can be made explicit. On {S_n<=T}, first take the upward hitting time
of x_0-r after S_n, clipped at E_n and T. If X_(S_n)>x_0+r, take the
empty interval at S_n. If the clipped entrance did not reach the
window before termination, take the empty interval at that clipped
entrance. Otherwise stop at the upward hit of x_0+r, E_n, or T.

These choices are stopping times: the first case is F_(S_n)-measurable,
and termination versus a genuine entrance is determined at the clipped
entrance time. Continuity handles equality at either boundary. For the
nonempty interval [A_n,D_n], its duration is at most 4r/c, including
when it terminates at E_n or T. Its occupation contains every visit to
the phase square during that excursion, up to time-null endpoints.

On {S_n>T} take A_n=D_n=T. The event {S_n<=T} is measurable at the
resulting entrance time, so the conditional SPE3 bound may be multiplied
by its indicator. Integrating gives exactly the factor P(S_n<=T) in
SPE5. Summing this factor is legitimate by the finite expected excursion
count. The resulting exponent is

    (sigma-1)+1/sigma = alpha.

Reflection (X,V)->(-X,-V) gives the negative-band statement without
changing the actual even stable bounds.

## 5. Energy and null-set consequences

The uniform ball bound for nu=m_[c,C] and its finite total mass imply
the displayed layer-cake energy estimate for every s<alpha. A diagonal
atom would already contradict the ball bound, so no omitted diagonal
term occurs. Compact phase-box restrictions preserve the bound.

There is also an internal proof that the missing velocity-zero set has
zero m-mass: apply SPE3 with S=0, D=T, a=0 and h=T to obtain

    m{|v|<=r} <= C r^(sigma-1) T^(1/sigma) -> 0.

Thus the cited MFC1 consequence is valid but not necessary here. Countably
many positive and negative closed velocity bands, intersected with
compact spatial boxes, carry all of m. They have finite s-energy for
any prescribed 1<s<alpha. For a Borel set of dimension below alpha,
choose s strictly between its dimension and alpha (and above one);
each piece assigns it zero mass. In particular every set of dimension
at most one is null because alpha-1=(sigma-1)^2/sigma>0.

## 6. Scope checked

The proof supplies dimension and energy of EXPECTED TIME-ERASED phase
occupation. It neither gives these properties for every fixed-time
marginal nor makes actual random kinetic curves into straight free
paths. The source correctly leaves the FRE crossing-map transfer and
the unrestricted label/Holder problem unresolved. The sigma>1 condition
is substantive in both the large-jump first-moment argument and the
strict excess alpha>1. No conclusion for sigma<=1 is licensed by this
audit.
