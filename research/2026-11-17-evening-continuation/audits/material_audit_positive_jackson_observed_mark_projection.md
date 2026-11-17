# Independent audit of the positive Jackson observed-mark projection

Date: 2026-11-17 UTC. Reviewer: `/root/material_time`.
Identifier: **AJOP28**, version 1.
Verdict: **NO_GAP_FOUND in the stated auxiliary approximation theorem.**
This is an independent written mathematical audit, not formal verification.
No unrestricted target resolution or common-current closure is certified.

The frozen source is
`../notes/root_positive_jackson_observed_mark_projection.md`, JOP28 v1,
blob `b3c4e22e051f5b4007fa0949dd7400471ae1ae3b`.
The review also checked the actual observed-source and maximal/selected
width portions of OGQ28 v2, blob
`145d6b46de510e0bc0c8dd5dad341936d9149aab`, and RPS28 v1's bounded
first variation and source schedule, blob
`2c59307f40489142159437438eb8b049ea892435`.

## 1. Positive finite-rank averaging kernels

The source's F_N is exactly the squared modulus of
`sum_(j=0)^N exp(i j theta)`, so its real Fourier expansion and degree
N are correct. On the circle,

    F_N<=C min(N^2,|theta|^(-2)),
    F_N>=c N^2 on |theta|<=c/N.

The normalizer of F_N^m is therefore comparable to N^(2m-1), and
the normalized second moment is O(N^(-2)). Positivity, evenness,
constant preservation, self-adjointness and finite Fourier degree
are all retained. Positivity here refers to preservation of
nonnegative functions; positive definiteness of every Fourier
eigenvalue is neither needed nor asserted.

On S^(d-1), the radial angular volume is proportional to
sin(t)^(d-2)dt. The corresponding normalizer is comparable to
N^(2m-d+1), and the angular second moment is again O(N^(-2)).
Rotational invariance makes the normalizer independent of the center.
The kernel is a polynomial of degree at most mN in theta.phi, so its
range has dimension O(N^(d-1)). The source's condition m>d+3 is more
than sufficient for both moment estimates. The d=1 even-row convention
correctly removes the angular step rather than using a nonexistent
continuous tangent sphere.

## 2. Radial uniformization and the reflecting endpoints

On a shell a<=u<=b<=2a, the coordinate

    theta(u)=pi [int_a^u t^(-1-sigma)dt]/m_shell

sends the normalized stable radial measure to uniform measure on
[0,pi]. Even extension across both endpoints, followed by even circle
convolution, defines a positive self-adjoint Markov operator on this
interval. Its range is the indicated finite cosine space. It does
not identify the two distinct physical shell endpoints.

The inverse satisfies

    u'=m_shell u^(1+sigma)/pi,
    u''=(1+sigma)(m_shell/pi)^2 u^(1+2sigma).

Since m_shell<=C a^(-sigma), both derivatives are O(a). A very short
final shell only decreases these estimates; no reciprocal shell
length is lost.

The Gaussian mark-kernel derivative estimates in JOP8 follow by
whitening and translation invariance. In particular the first mark
derivative vanishes at w=0, so its bound is
`C kappa min(kappa|w|,1)`. The chain rule therefore gives the source's
O((kappa a)^2) bounds on both radial derivatives of J_(u(theta)omega)p_C.

The even periodic extension is continuous, but its first derivative
can jump at theta=0 and theta=pi. Each jump is O((kappa a)^2) in L1(dy).
Thus its distributional second derivative is an L1(dy)-valued measure
with that total variation bound. The triangular-kernel identity gives

    int ||f(theta+h)+f(theta-h)-2f(theta)||_1 dtheta
       <= h^2 TV(f'').

Evenness and the second moment of K_N prove the integrated radial
N^(-2) estimate. A pointwise second-order estimate at a reflecting
endpoint would in general be false; the source expressly uses the
correct integrated statement.

## 3. Angular Taylor term and the full stable sum

Along a unit-speed spherical geodesic, the second derivative of
J_(u omega)p_C has two terms: its mark Hessian applied to u omega',
and its mark gradient applied to u omega''. Their L1 norms are at most

    C[kappa^2 u^2+kappa u min(kappa u,1)]
       <=C(kappa a)^2.

The zonal kernel averages the first geodesic derivative to zero over
opposite tangent directions. The angular second moment proves the
same N^(-2) estimate as the radial operator. The antipodal point,
where the tangent parametrization is nonunique, is a null set and
does not affect this argument. The two operators commute and are
L1 contractions, so their errors add. The independent constant bound
from ||J_w p_C||_1<=C then gives JOP13.

The dyadic sum is exactly controlled by splitting at a=N/kappa:

    sum a^(-sigma) min((kappa a/N)^2,1)
       <= C kappa^sigma N^(-sigma),

because 2-sigma>0 controls the smaller radii and sigma>0 controls the
larger ones. No logarithm occurs at sigma=1. One shortened final shell
does not change the bound. For the omitted small ball and large tail,
the choices in JOP6 give

    kappa^2 r^(2-sigma)
       =tau kappa^sigma (kappa/kappa_1)^(2-sigma),
    R^(-sigma)=tau kappa^sigma (kappa_0/kappa)^sigma.

Both factors in parentheses are at most one. The declared range is
understood as 0<kappa_0<=kappa<=kappa_1<infinity, as required by
JOP6 and the logarithm in JOP4; the zero map L is separately trivial.

## 4. Same-law cancellation, factorization, and source schedule

Self-adjointness moves S from the arbitrary bounded measurable row q
to the Gaussian mark kernel before taking any absolute value. This
identity is pointwise at the original latent sender, so it introduces
neither a receiving-row substitution nor a regularity assumption on q.
All stable receiving tails are included. Positivity of S and its
preservation of constants retain exactly [lambda,Lambda].

For the factorization, the radial cosine basis has pointwise square
sum O(N), and the complete spherical polynomial basis has constant
pointwise square sum equal to its dimension O(N^(d-1)). This proves
JOP16. L2 contraction on each NORMALIZED stable shell bounds the
coefficient vector by Lambda. The sender vector concatenates J such
vectors, while the mark vector has only one active shell. Their
supremum norm product is therefore O(Lambda sqrt((J+1)N^d)). The
outside coordinate represents lambda exactly. Signed Fourier or
spherical basis functions have not been presented as positive scalar
Markov channels.

With one feature family fixed across the whole observation family,
JOP18 follows by nonnegative integration of the pointwise L1 error.
The SGC logarithmic clock inherited from OGQ gives a factor Z, so
N=ceil(Z^r0) and tau=N^(-sigma) yield Z^(1-r0 sigma). RPS's bounded
first variation contributes epsilon_pad^(p/2-1). At
epsilon_pad=Z^(-u), the resulting exponent is

    1-r0 sigma+u(1-p/2),

which is strictly negative exactly under JOP21. The original padded
reference compensation and native live-label sources remain separate
terms. The maximum declared width Z is not silently replaced by a
selected much smaller width z.

## 5. Scope retained by the verdict

This proves a finite-rank approximation of the observed generator
on the unchanged actual law, with an explicit signed residual. It is
not pointwise row approximation, a classical-equation residual bound,
a fixed-rank theorem for the original infinite-mark row, or a new
actual law with the approximating row. No later rank-dependent
constant has been paid without being inserted into the schedule.
The current still requires genuine mark alignment, all auxiliary and
physical boundaries, exact source weights, and its live-label terms.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
