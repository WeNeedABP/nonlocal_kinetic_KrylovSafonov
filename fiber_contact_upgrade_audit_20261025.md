# Whole review of the bounded-transport fiber contact estimate

Date: 2026-10-25. Reviewer: `/root/phase_capture_audit`.

CANDIDATE_VERSION: `fiber_contact_upgrade_20261025.md`, inspected blob
`4082553df2d24a8f364a9d041cf0308f36b2fc66`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate spawned reviewer, continuing
from other auxiliary reviews. Procedure, exact target and summary-first
retrieval were completed earlier in this session. I read the full FCU packet,
checked its source hash, and independently reconstructed its annular argument
and essential-norm repair. No earlier FCU verdict was supplied. I notified
the author and parent of the application-level penalty qualification below.
This is written LLM scrutiny, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Complete FCU1--FCU2 and the correctly scoped
FCU3 application. The source is the target's arbitrary bounded h(t,x,v),
not a projected-source assumption. The conclusion concerns a specified
upper or lower contact with a controlled transport derivative and fixed
receiving ball, in the explicit local C1(t,x)/C2(v) classical domain.
It is not a uniform estimate for arbitrary velocity fibers, nor a way to
replace the contact-fiber hypothesis by a path-integrated deficit budget.

VERDICT: **NO_GAP_FOUND in FCU1--FCU2.** The FCU3 application retains the
additive C a penalty error from FCU1.2; the qualification below is necessary
when interpreting its informal description as a vanishing-deficit claim.

ISSUES: In FCU3, bounded transport derivative and D tending to zero yield
a vanishing bound directly from FCU1.2 if a=0, or if a also tends to zero.
For a fixed nonzero penalty, the displayed conclusion of this proof retains
C a. The packet's main formula already includes this term, so no estimate
in FCU1--FCU2 needs repair. Its application sentence should say 'with a=0,
or retaining the additive C a error' to avoid claiming more than that formula.

## Contact geometry and the good annulus

Fix the receiving geometry strictly within the classical velocity region,
with a compact margin as specified. At an upper contact, the t,x derivatives
of f equal those of phi, hence Tf(z_*)=b. Its velocity derivative is
p=a grad P(v_*). The assumed comparison throughout the receiving ball and
Taylor's theorem for P imply

    A(w):=f(v_*+w)-f(v_*)-p dot w <= C_P a |w|^2,
       |w|<r_0.

There is no differentiation of the kernel. At the contact A also has the
usual O(|w|^2) local behavior, because the linear derivatives match, so its
integral is absolutely convergent near zero for sigma<2.

If delta=(f(z_*)-g_*)_+ is zero, or is bounded by a chosen fixed multiple
of a or epsilon, the respective first two terms of FCU1.2 already control
it. In the remaining case let r=(A_d epsilon/delta)^(1/d). Choose A_d so

    |B_1|(2^d-1)A_d >= 4.

The bad receiving set f>g_*+delta/2 has measure at most 2epsilon/delta,
while the annulus r<|w|<2r has measure
|B_1|(2^d-1)A_d epsilon/delta. At least half the annulus is therefore good.
Making the trivial-case threshold delta>C epsilon sufficiently large,
depending on r_0 and A_d, ensures r<r_0/4. Thus every receiver used is
inside the contact-comparison ball.

On the good part, f(v_*+w)-f(v_*)<=-delta/2. Also |w|<r_0/2, so
|p dot w|<=a||grad P|| r_0/2. The other trivial-case threshold may be
chosen at least delta>2a||grad P||r_0, ensuring |p dot w|<=delta/4.
It follows that A(w)<=-delta/4 there. The fixed derivative bounds of P
and the fixed radius are precisely the dependencies allowed for these
thresholds.

## Negative collision cost and the nonlinear exponent

For any even admissible coefficient k, the linear term p dot w integrates
to zero on each symmetric truncated ball. Thus the local collision operator
is the integral of A(w) against k(w)|w|^(-d-sigma)dw. Bound its good-annulus
part with k>=lambda, and all other positive parts with k<=Lambda and
the quadratic upper estimate. This gives

    L_(k,|w|<r_0) f
      <= C Lambda a r_0^(2-sigma)
           - (lambda delta/4) integral_good |w|^(-d-sigma)dw.

The good set has measure at least a fixed dimensional multiple of r^d,
and every point in it has |w|<=2r. Its negative contribution is therefore
at least c lambda delta r^(-sigma). Substituting r gives

    L_(k,|w|<r_0) f
      <= C a - c delta^(1+sigma/d) epsilon^(-sigma/d).

This argument uses a single receiving increment on the good set. It does
not assume that its reflected increment is also good. Symmetry is used
only for the vanished linear integral; the possible positive mirror cost
is already included in the global quadratic positive bound. The inequality
is uniform over every allowed even k, so it also bounds the truncated
upper extremal operator, which is their supremum.

At a pointwise valid source base, the outside-r_0 tail is at most C M,
using bounded receiving values and the finite separated tail integral.
Since Tf=b and |h|<=H,

    b <= C(M+a)+H
             - c delta^((d+sigma)/d)epsilon^(-sigma/d).

Hence

    delta <= C epsilon^(sigma/(d+sigma))
                    (M+H+a+|b|)^(d/(d+sigma)).

Adding the alternatives delta<=C a and delta<=C epsilon proves exactly
the displayed FCU1.2. Both exponents and all parameter dependencies match
the statement. The reference g_* may be any real number; nothing in the
argument silently identifies it with a mean or assumes a separate bound
on it. If epsilon=0, continuity forces f=g_* throughout the receiving
ball, including its center, and delta=0 directly.

## Essential norms at an arbitrary contact point

The preceding pointwise source argument is not needed at exceptional bases.
Interior continuity gives the pointwise M bound for all classical receiving
values. For almost every (t,x), Fubini gives the same essential bound for
almost every exterior receiver. The far tail of the original equation is
therefore at most C M at almost every full base point. The equation and
the essential bound for h imply

    Tf <= M^+_(|w|<r_0) f +C M+H

almost everywhere on a fixed comparison neighborhood. This step is valid
for a general source h(t,x,v).

Both sides of this coefficient-free inequality are continuous there.
For the truncated extremal operator, compact C2 bounds dominate the small
increment singularity by C|w|^2; the remaining annulus has finite measure
and uses joint continuity and boundedness of receiving values inside the
classical region. The transport derivative is continuous in the prescribed
classical domain. A continuous inequality holding almost everywhere thus
holds at the selected contact point. The uniform extremal bound just proved
applies there and yields the same final inequality. No continuity of exterior
values or of the original coefficient is being asserted, and no stochastic
occupation theorem is needed.

For a lower contact, apply this argument to -f, -phi, reference -g_*, and
penalty -P with the same nonnegative coefficient a. The derivative bounds
for P are unchanged in magnitude; the kernel remains the same even kernel,
and the source changes sign without changing H. This gives the claimed
lower-contact version.

## Application, scaling and remaining obligation

For w=1-f>=0, reference zero and a suitable upper contact, epsilon may be
taken to be the indicated fiber integral D. The exact output is

    w(z_*) <= C a+C D
                +C D^(sigma/(d+sigma))
                       (M_w+H+a+|b|)^(d/(d+sigma)).

Thus any use must retain the contact penalty and transport derivative.
For zero penalty and bounded remaining quantities this is a power modulus
in the contact-fiber deficit. A velocity bump of height eta^sigma and width
eta has L1 size of order eta^(d+sigma) and stable source of order one,
confirming the displayed nonlinear exponent as a scaling benchmark.

A path-integral budget supplies neither a small fiber integral at a selected
later contact nor a bound on that contact's transport derivative. An isolated
path crossing also has zero time measure. The candidate correctly leaves
the trace/contact-selection step open; the penalty qualification above must
be kept in its informal application description as well.

All mathematical inputs are elementary Taylor estimates, Markov's inequality,
stable-kernel integration and continuity; no external source theorem is
load-bearing. The uniform velocity/fiber estimate and the unrestricted
kinetic Holder target remain unresolved.

## Author scope confirmation

After this audit was written, the author confirmed that FCU3 must retain the
additive C a error exactly as FCU1.2 states and elected to keep the frozen
source unchanged. The reviewed hash therefore remains
4082553df2d24a8f364a9d041cf0308f36b2fc66. The application scope in this audit
is the author's confirmed interpretation; no stronger vanishing-deficit
claim is included.
