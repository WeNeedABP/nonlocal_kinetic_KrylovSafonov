# Whole review of the density-adapted radius identities

Reviewer: `/root/uniform_switching`, 2026-10-25.
Verdict: **NO_GAP_FOUND** for ARE1--ARE4 of
`adaptive_radius_entropy_20261025.md`, frozen Git blob
`ff1cc34e380794283a78078e572388bae5c49ec0`.
This verdict concerns the exact auxiliary identities and the convexity
obstruction, not a density bound or the target estimate.

## Provenance and scope clarification

The reviewer supplied the mass-ray obstruction and ARE4's pair transport
formula during the collaborative derivation. This is therefore a whole
reconstruction with explicitly overlapping provenance, not an independent
origin of those ideas. The reviewer reconstructed ARE1's optimized-center
heat identity, the exact power coefficients, and all four sections from
the written source. GCE and CDE's relevant definitions were checked at
`26c53c81431ba9b09a13c18b4e917b8da093953d` and
`8f3bad2bbed49fe68ed4bad5b4ed115dac23068b` respectively.

The initially supplied candidate was
`9fa2ccf7a63180d10a200312993c53dfab7128fa`.
The reviewer requested only a scope clarification in ARE4: m>0 is needed
for b=j/m and r=m^(-theta), and a first moment with sufficient flux decay
is needed for the integrated identity. The repaired source states these
conditions, or alternatively a local identity on {m>0} with justified
cutoff removal. Its hash and repaired text were checked. No algebraic
correction was needed.

## ARE1 reconstruction

The composed maximum satisfies F_b=0 and
F_xb+F_bb b_x+F_rb r_x=0. With D=-F_bb this gives precisely the stated
b_x. Differentiating Z_x=F_x+F_r r_x and using that relation yields

    Z_xx=F_xx+D b_x^2+2F_xr r_x+F_rr r_x^2+F_r r_xx.

Also Z_a=F_a+F_r r_a, and H F=0 when b,r are held fixed. Thus
HZ=-D b_x^2/2-F_xr r_x-F_rr r_x^2/2+F_r Hr.
Since Hm=0, Hr=-r''(m)m_x^2/2. These give every term and sign in ARE1.1.
The Hessian of the perspective m eta(Z/m) contributes exactly
-m eta'' q_x^2/2; multiplying HZ by eta' proves ARE1.2. In particular the
mixed F_xr term is real and cannot be omitted by an envelope argument.
The radius derivatives r' and r'' are correct. The identities are asserted
on a unique nondegenerate branch, with the same supported-cutoff convention
as GCE, rather than through arbitrary multimodal maxima.

## ARE2 and ARE3 reconstruction

For the symmetric two-atom posterior in the quadratic part, maximization
gives b=0, q=1-c m^(2theta), and D=2m/r^2>0. Taking ell small ensures
this is the canonical high-core maximum. Differentiating m eta(q) twice
gives

    m^(-1)[-2theta(1+2theta)d eta'+4theta^2 d^2 eta''],

as stated. Substituting CDE's active entropy gives the exact exponents
A=1+2theta(1-epsilon)>1 and B=1+2theta>1. The negative curvature is of
order c^(1-epsilon), while the positive term is O(c), so the former strictly
dominates as c tends to zero. The displayed leading coefficient agrees
with this direct differentiation. At a fixed positive deficit, the
regularized derivatives converge, preserving strict negativity for small
kappa. Narrow symmetric smooth velocity bumps preserve the maximum and
the sign; indeed while their support stays quadratic, only their second
moment enters the same formula.

For a fixed posterior and spatially varying mass, Gaussian convolution
changes mass alone. Hence H Phi(m)=-Phi''(m)m_x^2/2. The concavity probe
therefore produces a positive heat defect. One may choose a bounded smooth
positive mass profile entirely within the concave regime, with decay making
the integrated flux vanish, so the statement about an increasing integrated
entropy is also justified; it is not inferred from an isolated point alone.

The general ray argument is correct: convexity and Phi(0)=0 force
Phi(m pi)/m to increase with m. A decreasing radial profile and the
shrinking radius make each fixed-center score decrease with m, and taking
the supremum over centers preserves that monotonicity. ARE2 supplies strict
decrease even on an arbitrarily coherent active branch. Thus this is an
obstruction to the proposed simple adaptive functional's convexity, not a
claim that every possible adaptive entropy is impossible.

## ARE4 reconstruction

For A=m^2J and the source's P, transport differentiates the composed
numerator as

    A_t=-b(A_x-A_r r_x)-2P+A_r r_t.

The mass equation and r=m^(-theta) give
r_t+b r_x=theta r b_x. Expanding the local conservative derivative
of A/m then gives

    partial_t(A/m)+partial_x(bA/m)
       =[2A+theta r A_r]b_x/m-2P/m,

which is ARE4.1. Thus all explicit spatial-radius gradients cancel, but
the adaptive compression term remains. Replacing psi with 1-zeta and
using int(v-b)f_x=m b_x cancels the pure mass term exactly. Finally
r J_r=E[-z psi'(z)] gives ARE4.2. Its expectations, factors of m, and
signs agree with the direct calculation. The repaired positivity and
flux assumptions suffice for the stated integration by parts.

No collision or killing bound is silently included in ARE4, and this
physical transport cancellation does not alter ARE1's auxiliary heat
Hessian. The source consistently retains both limitations.
