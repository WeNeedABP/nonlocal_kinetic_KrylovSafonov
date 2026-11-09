# Independent audit of genuine sources on the pointwise folded family

Date: 2026-11-09 UTC. Auditor: `/root/paired_trace`.
Candidate: notes/pointwise_folded_row_genuine_source_preservation.md.
Frozen candidate: 673f720a5ed36f6f03816bd46e9f9504ac385afc.
Disposition: **NO_GAP_FOUND in the stated actual-source/common-family
extension, with the near-bit scope of the small native estimates made
explicit below.** Mathematical audit, not formal verification.

I read the complete FSA candidate and reconstructed its law change,
curvature margin, all-birth consistency, terminal strong Markov property
and native estimates. The complete FPR, FHC and inherited FHS sources
were read for the immediately preceding independent audits
7b5937872c29589b921b3048a48f503e08561798 and
116dafab437054a3d4366bc572db1bbf78948b74. CSP's projective extension
and AHB's native range and moment arguments were also read in full.
I did not author this candidate.

## 1. The folded/raw curvature margin is sufficient

On the old FPR law, raw curvature is bounded by (4/lambda)dK.
The concavity clock is

    dC^d=dK-de+s(U_-)dB,

so 0<=dC^d<=(1+C_0)dK. The old row lower bound is lambda/2;
after even pairing this gives the coefficient lambda/4 in front
of R_pair. Therefore

    int |delta^2 H|nu dt
       <=[4/lambda+4(1+C_0)/lambda]dK
       =C_H dK.

All constants in FSA3--7 follow. In particular h<=delta nu gives
|L_hH|dt<=delta C_H dK/2<=dK/2 and
|L_hU|dt<=2delta dK/lambda. This is the appropriate folded-field
margin; it does not reuse an immutable-tag margin without checking
the new construction. The continuous local-time component is kept
in C^d and has the favorable sign.

The chosen delta is also <=lambda/2, so h is a legitimate
subchannel of the old pointwise row. For several channels the
bound must hold for their SUM, as expressly required.

## 2. The likelihood is genuinely a phase functional

On a strict prefix, set r=h/(q_epsilon nu). It is nonnegative and
bounded, and its compensated jump integral has deterministic
quadratic-clock upper bound

    int r^2 q_epsilon nu <=(2delta/lambda)int f.

This makes its stochastic exponential a true positive L2
martingale from every birth. Its Doléans product is exactly
FSA8: product(1+r) times exp(-int f). The nonnegative jump sum
sum r is finite almost surely on a strict prefix because its
expected value is the finite integral of f. Thus the product
requires no illicit finite-activity assumption about the full
velocity path.

Since q_epsilon is the explicit common pointwise row, every factor
is a Borel function of the time, pre-jump phase and actual jump.
No hidden control variable is being read. The jump sum and its
product are measurable path functionals; the deterministic integral
is also measurable. Their factorization at a stopping time assigns
the stopping jump to the prefix. This is exactly the multiplicative
property needed for a Markov change of measure.

Conditional thinning provides an independent cross-check. Integrating
2^N over the independent source flags gives product(1+r). Under the
changed law those flags have intensity 2h; an independent one-half
thinning extracts the added h channel. Thus the new full row is
q_epsilon nu+h, without an extra or omitted copy of the source.
Evenness preserves the drift convention at every stable order.
No first absolute moment of its large jumps is assumed.

## 3. Strong Markov property on strict prefixes and at the endpoint

For stops bounded away from L, conditional Bayes and the mean-one
future density reduce the conditional phase future to the old common
birth kernel weighted by its OWN future multiplicative functional.
The old strong Markov property therefore identifies the new birth
kernel. This applies from every initial phase; the initial tag is
irrelevant once that phase is specified.

For a general stop rho<L, the events {rho<=L-1/n} exhaust the
event of interest. Applying the prefix identity to the corresponding
localized stops proves the same statement there. This is not a
limit requiring continuity of the transition kernel in its initial
state or time. It is consistency of the conditional identities
on increasing measurable events.

The new bounded stable row gives finitely many physical jumps
larger than one and an L2-bounded small-jump martingale up to L.
The latter converges; the former is a finite actual sum, even when
its first absolute moment is infinite. Symmetry leaves no truncation
drift. Hence V has a finite left limit and X has its kinetic integral
limit. Defining the terminal phase by those limits creates no jump.

The terminal phase is a Borel function of the strict-prefix path.
One may implement the Borel family uniformly over births by
rescaling each remaining interval to [0,1), taking its countable
prefix kernels, and then applying the measurable left-limit map.
The map can have any default value outside its full-probability
domain. At s=L the absorbing Dirac kernel is specified separately.
This verifies the Borel birth-family assertion without selecting
unrelated terminal extensions at different births.

Open-interval path cylinders determine the whole strict-prefix
path. Composing with its terminal-limit map therefore extends
the conditional future identity to terminal observations and
then bounded Borel functions by monotone class. At rho=L the
absorbing continuation is immediate. This proves the claimed
strong Markov family on the closed strip without a terminal
old-law likelihood or its uniform integrability.

Finally the dt-density compensator gives no nonzero jump at a
predictable stopping graph. The constructed terminal endpoint
also has no jump. With the cadlag phase paths, normality and the
Borel strong Markov family, this gives the claimed Hunt property.

## 4. Native clocks are paid on the changed law

On an equivalent strict prefix the old K and B are retained path
clocks. The jump product rule adds L_hH and L_hU to their drifts,
while continuous martingale covariations with the likelihood vanish.
Thus

    K^h=K-int L_hH dt,
    B^h=B+int L_hU dt.

The inequalities checked in Section 1 give exactly

    dK^h>=dK/2,
    dK^h>=(lambda/8)int|delta^2U|nu dt,
    |dB^h|<=2(C_0+2delta/lambda)dK^h.

The new stable upper bound supplies the range estimate directly.
Optional sampling and the continuous-compensator square calculation
then give uniform prefix L1/L2 bounds for K^h. Clipping, its BV
term and the full continuous-plus-jump bracket are controlled on
this SAME new law. In particular the actual added source's jump
energy is included; no old fidelity is multiplied by an infinite
source rate.

The O(D_alpha+e) bounds in FSA13--14 apply to the ORIGINAL NEAR-BIT
TAGGED INITIAL MIXTURE, as in FPR13 and FPR18. At an arbitrary
all-birth phase, the family and margin identities still exist,
but the initial folded height need not be small; only the finite
locally uniform budget is then asserted. This distinction is
necessary and is the inherited native scope of those formulas.

Increasing-clock monotone convergence and the spare range moments
pass the budgets to L. Raw BV has a finite terminal limit because
it is dominated by K^h. The actual phase limit evaluates the same
continuous fixed-alpha field at that endpoint. A terminal density
relative to the old law is neither needed nor used.

## 5. Measurable diagonal families and the remaining limitation

For varying L, using ONE old fixed-strip FPR family and jointly
measurable deterministic h^L makes the prefix phase functionals
jointly Borel. Countable prefix consistency and the same terminal
map supply a measurable diagonal family. The proof does not
identify the physical populations for different L; it only supplies
the stated measurable family and each member's common continuation.

The source may have an infinite terminal counting clock because
its stable amplitude, rather than its rate, is bounded. This is
compatible with the actual terminal phase limit. Dependence on an
unretained hidden history would invalidate the phase-functional
argument; the deterministic-source assumption prevents that issue.

The result legitimately strengthens the earlier warning that source
addition can destroy an unproved Markov property: here the exact
pointwise base row and multiplicative phase functional supply the
missing proof. No uniform Feller modulus, transition density,
spatial overlap, or signed-current bound follows from it alone.
