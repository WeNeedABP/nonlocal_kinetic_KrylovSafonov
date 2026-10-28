# Independent audit of the projective pair-coupling boundary

Date: 2026-10-28. Auditor: /root/entropy_compatibility.
Source: `coupling_pair_projective_boundary.md`, Git blob
`e44129e25eb5090f01357bd26a98f51eb68977d6`.
Verdict: **NO GAP in the exact algebraic reduction and its stated scope.**
No positive profile, continuous inequality, numerical certificate, or
process-level coupling limit is established by this audit.

## Tail matching and compactification

Writing p=1+sigma, the correction
`b sign(z)|z|^{alpha-p}` contributes
`b sign(W)Y |W|^{alpha-p}` to F in both reflected physical charts.
Hence it gives exactly the stated C1 Y derivative. Its transport term is
`beta z [alpha phi-z phi']=b|z|^{alpha-sigma}`. Matching coefficients
at the two ratio ends are necessary for continuity; matching the first
corrections with opposite signs is sufficient for the displayed C1
prescription when the differentiated remainders obey the stated bounds.

For theta=z/(1+|z|^p)^{1/p},

    theta'=(1+|z|^p)^(-1-1/p),
    1-z S'/S=(1+|z|^{2p})^{-1}.

Substitution in the normalized transport derivative gives precisely b0
and b1. Since p=1+sigma, b1 tends to -1/p at both glued ends, while b0
tends to zero. The angular expansion and periodic equality of f and f'
give b=-f'(1)/p. The functions S and theta are C2 at z=0 because p>1;
the reflected glued expression has the stated C1-in-Y, C2-in-W regularity
off the physical origin. The normalized jump and selected-pair formulas
follow by w=S(z) eta and division by S(z)^{alpha-sigma}; their denominators
and powers agree with PCS.

## Boundary operator and small-alpha limit

Evenness cancels the factor 1/2 in the centered residual increment against
the two signs of the integration variable. Therefore the residual coefficient
is exactly c P_(sigma,alpha), without an extra factor two. The fixed ratio
target tends to physical velocity difference zero; the selected destinations
are (0,0) and (0,2W), giving the term
`(lambda 2^sigma/sigma)c(2^alpha-2)`.
Combining this with b=-d/p proves PPB3.1.

For t away from 1, the derivative at alpha=0 of the untruncated numerator
is `log|1-t^2|`. Its positive part is supported in t>sqrt(2). For 0<t<1,
concavity makes the numerator nonpositive for every 0<alpha<1. Near t=1,
the positive part divided by alpha is uniformly bounded by the positive
contribution from (1+t)^alpha-1; the negative logarithmic term need not be
dominated separately. For t large, alpha<=sigma/2 gives the integrable
majorant `C t^{-1-sigma/2}(1+log t)`. Dominated convergence therefore proves
the stated P/alpha limit. Since `2^alpha-2 -> -1`, a constant angular
profile has strictly negative safe boundary expression for every fixed
finite contrast once alpha is small enough. This is only a boundary fact.

The translated-profile correction is
`alpha L sign(z)|z|^{alpha-1}`, whose transport contribution is positive
`(alpha L/p)|z|^alpha` at both ends. It has the wrong power for C1 gluing
and dominates the O(|z|^{alpha-sigma}) jump terms. The stated rejection
of that profile is valid.

## Logarithmic limit and numerical scope

At each finite z, differentiating `S(z)^alpha exp(alpha psi(theta))`
at alpha=0 gives H=log S+psi(theta). The bounded-target selected difference
has the term H(u0)-H(z)=-log|z|+O(1), while its second destination only adds
a bounded logarithmic difference at the glued boundary. Thus the logarithmic
selected generator tends to minus infinity there, consistently with the
noncommutation of the alpha and tail limits.

A fixed-factor decrease of `(S(u0)/S(z))^alpha` requires
`log|z|` of order 1/alpha. Since `1-|theta|` is of order |z|^{-p}, the
corresponding angular width is of order exp(-C p/alpha). Assigning boundary
killing to an entire finite cell can therefore introduce a spurious
favorable margin. The note correctly labels all finite-grid observations
as exploratory and leaves the interior inequality, uniform positive-alpha
remainder bound, and singular-rate process construction unpaid.
