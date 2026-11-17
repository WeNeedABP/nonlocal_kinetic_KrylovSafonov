# Independent audit of the interval-risk native interfaces

Date: 2026-11-17 UTC. Auditor: `/root`.
Verdict: **NO_GAP_FOUND in the four exact auxiliary statements below.**
These are face, stopping, scalar-ledger and coarse-experiment statements;
none supplies the outstanding tail mixed current.

| Candidate | Exact proof blob |
|---|---|
| ZGR28 v1, weighted interval zero-gray identity | `1ac090b95d678a648471b4ceec9014a8aed818aa` |
| LHC28 v1, degree-one large fixed coarse horizon | `0b8fd498fd8458e503a34f96b17d8a9e6a24310c` |
| TCB28 v1, timed clock-compatible fold correction | `2ec49a40bc72a85aa9a84865c764afa0f9173765` |
| BLC28 v1, box-only interval risk and capped fold | `719feb83e363a7c1cfd8ea3d7a8793c931f2bb98` |

All four current proof files were read in full. The audit also uses the
already checked PKC v2, RHI v1, and DFB v2 hypotheses as declared in them.

## 1. ZGR: true zero deletion and the fixed-weight faces

Every normalized interval loss vanishes on the common interval
`[delta,1-delta]`. A receiver there contributes exactly zero to EVERY
linear loss coordinate, before taking any infimum or power. Its true
deletion therefore changes the functional by zero, even at a time atom
or a zero risk. The fixed external reference is unchanged. This is an
identity of values, not an infinite derivative times zero.

The same conclusion applies to deterministic OUTPUT padding. It would
fail for a positive per-particle loss padding or for the degree-one
actual-parent factor if that parent were also removed; the note keeps
these distinctions explicit. Physical arrival and native label changes
are not erased by the zero subsequent sink.

Each candidate loss is delta-inverse Lipschitz in the label. Infima
preserve the same bound on differences, and the power inequality
`|x^p-y^p|<=|x-y|^p`, followed by Holder against the probability
reference, gives the stated endpoint fidelity bound. For a bit, direct
minimization gives `min(P0,P1)`. At the fine face all good labels fit
one allowed interval, so only actual bad posterior mass remains; its
integral is the actual bad event probability. No conditional Gaussian
tail assumption is used. The source formula retains both the positive
receiving convex remainder and the shifted active-loss gradient.

## 2. LHC: the large fixed coarse experiment

The kinetic chart signal is `(x+Tv,v)`, not `(x,v)`. Rescaling the
Gramian by its exact position and velocity powers sends this signal
to a vector of size `O(R0 H^(-1/sigma))`, uniformly on the fixed
positive amplitude band and on T in `[H,2H]`. Integrating the L1 norm
of the gradient of a standard Gaussian proves the translated-Gaussian
TV estimate. Conditioning on the entire latent state before integrating
proves the joint experiment estimate uniformly for every measurable
label attached to that state.

For a bounded vector chi, subtracting the independent Gaussian
experiment gives `int P|E[chi|Y]-E chi|=O(H^(-1/sigma))`. A Lipschitz
potential, or a fixed concave modulus followed by Jensen, gives the
stated degree-one posterior-potential estimate. This uses no label
derivative and no phase density. For a bounded Bayes loss, the
minimum expected loss is Lipschitz in the joint experiment by choosing
the same decision rule in both experiments; this also permits the
compact continuum of interval decisions.

The degree-one restriction matters. A fixed external reference with
sublinear degree generally retains Gaussian-volume factors after
standardization. The proof also correctly requires a uniform modulus
for the potential, not just boundedness. A threshold discontinuity at
a tied prior would invalidate that extension.

Initial normalized raw losses are uniformly bounded because the
initial phase support is fixed compact and its raw overshoot is
O(alpha), whereas delta and eta have the declared alpha log L scale.
The enlarged decision range does not change the bit risk. Taking H
large and FIXED before alpha makes its constants legitimate; the
statement does not control a different H-dependent prefactor in an
unwritten auxiliary current.

At p=1 the PKC kernel calculation is still valid, with Euler degree
one and a finite structural clock. No rare-risk derivative is present.
Every already paid positive-alpha-power error survives multiplication
by a fixed power of L. The remaining cross current does not follow
from that fact. Finally, joint convexity of interval distance in
`(f,a)` gives exactly `-Delta a E[q xi]` after compensation. For a
constant row the true active-decision first-order condition or its
boundary KKT inequality has the favorable sign. The variable-row
weighted condition is distinct and remains unpaid.

## 3. TCB: exact product rule, including actual kills

DFB v2's added `D(H-t)` is nonnegative throughout the fixed strip,
has zero velocity generator, and contributes material derivative -D.
With D chosen from the complete absolute generator bound it makes the
barrier's drift nonpositive, including the classical outer cutoff.
It preserves the positive range floor and O_H(alpha) expectation.

Killing the actual positive height gives a negative height measure at
the TRUE receiver. Subtracting that height from the risk gives the
favorable positive receiving term in TCB6. This sign requires the
global range barrier, which is available even for actual overshoots.
No normalized alive expectation is used.

For `a_T=A(T-t)^gamma`, the derivative is exactly
`a_T'=-gamma a_T/(T-t)`. Expanding `d(E-a_T h/delta)` gives
`-gamma(E-a_T h/delta)/(T-t)` plus the declared native reserves and
errors. Its integrating factor multiplies a_T to the constant A.
Thus the new error has no fine-floor amplification, even if gamma>=1.
The correction is allowed to be signed; the product-rule inequality
does not need positivity of the corrected energy.

Its coarse cost is O_H(A/log L), and its fine value is at most the
uncorrected risk because the subtracted height is nonnegative.
The unweighted reserve is genuinely proportional to `(T-t)^gamma`;
one may not use it as a uniform pointwise reserve near the fine face.
No claim that it already absorbs the cross term is made.

## 4. BLC: box-only law and the cap support

RHI's fine geometry concerns the SAME current raw field, not separation
of survivors classified by the initial bit. Thus removing the optional
own-gray kill is legitimate. The bit remains in the actual law and is
used for coarse fidelity and inherited estimates; direct flips keep
both their true raw value and that unchanged bit. The only actual
sink in BLC1 is the true box exit, whose fixed-alpha error vanishes by
the existing moment/cutoff bound. No opposite receiver has been
replaced by a threshold.

At a central active-loss sender, both the loss and its material label
derivative are zero. Its frozen Gaussian and covariance terms vanish,
and its complete arriving loss is nonnegative. Keeping that complete
arrival avoids inventing a negative central commutator. At the hinges
the convex arrival/Tanaka term or the declared smooth limit is needed.

Every active tail satisfies H<=delta+eta. For g strictly larger than
that quantity, the cap `min(H,g)` therefore agrees with H at every
potentially adverse sender. The cap is increasing and concave; its
jump remainder is nonpositive in the generator. Adding the same timed
barrier gives `Z>=alpha`, `Z<=g+B`, and mean at most the original
positive corrected fold's O_H(alpha) mean. The exact supported
curvature and fold-remainder reserves follow with indicator `H<g`.
The cap has not lost any active tail. The scalar TCB kill signs and
product rule remain valid for this positive cap height.

The optional first middle-entry stop also has zero loss because its
actual receiving value lies in the declared closed middle interval.
A direct jump over that interval is not an entry and remains alive.
The candidate correctly prefers box-only stopping unless an additional
purpose for the middle stop is specified.

## 5. Research boundary after these checks

These results remove an unnecessary receiving obligation and give
legitimate additional native reserves. They do not prove a pointwise
or integrated estimate for the odd tail-label/Gaussian commutator.
The active-decision, temporal and coefficient terms must still be
combined on one actual law. The exact Holder target stays UNRESOLVED.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
