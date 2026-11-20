# Independent audit of the receiver-differentiable positive flux gauge

Date: 20 November 2026. Reviewer: `/root/native_challenge`.

Reviewed the complete RFD34 source
`notes/root_receiver_differentiable_positive_flux_gauge.md`, exact blob
**23960b06970d64b9cfc76a75f115405c27a212d2**. The complete inherited
PMP source **acee395e411e60a62718f520ee30ed6fba4bf6bd** and PMG source
**28ecbbb53a0fecdf012b5ba90d9ef59907bf3587** were read. The positive
PMG gauge was also independently reconstructed in PMF34,
`challenge_posterior_mean_positive_riesz_flux.md`, exact
**9118ee3414d7ab4a1ebade973c811acc6a8279bc**. This review checks the
new receiver derivatives and current, in addition to that shared
operator identity.

**Verdict: NO_GAP_FOUND for the stated full-row auxiliary theorem
when d+sigma>2.** Its C1 and logarithmic gradient modulus do not
remove the retained fractional-mass kinetic transport mismatch.

## 1. Positive potential and fixed-q derivatives

The conditional Gaussian covariance argument proves the two-sided
Jacobian bounds even for a merely measurable even row. Strong
monotonicity and the bound at the origin give the global inverse,
and evenness makes that inverse odd. Gaussian differentiation gives
the displayed bounds on derivatives of log h without differentiating
the row itself. Inverse-map differentiation gives D xi bounded and
D2 xi bounded by C q^(-1/2). Differentiating h J^2/det J after the
inverse change gives the two B_q derivative bounds in RFD7.

The two chain-rule displays RFD8 contain all terms: the Hessian
of xi multiplies D R with cost q^(-1/2), while derivatives of B cost
q^(-1/2) and q^(-1). The missing pointwise all-q Hessian bound is
correctly NOT claimed.

## 2. Independent resolvent estimates and integrations

For q<=r^2, replace (q+ell)^(-1-a) by ell^(-1-a), bound Gaussian
derivatives by ell^(-j/2) times a wider Gaussian, and substitute
ell=r^2 u. This proves RFD9 with exponent -d-2a-j.

For q>=r^2, splitting ell at r^2 and q gives respectively
`q^(-1-a)r^(2-d)`, `q^(-1-a)[1+log(q/r^2)]`, and
`q^(-a-1/2)` for dimensions above, equal to, and below two.
For the gradient the exact Gaussian factor is r/ell. Its Green
integral is bounded by C r^(1-d), including d=1. The two Hessian
factors 1/ell and r^2/ell^2 yield C r^(-d). Multiplying by
q^(-1-a) proves RFD11 independently of the undifferentiated Green
integral's dimension restrictions.

At small q, the first derivative bound is integrable with factors
1/r and q^(-1/2). The second derivative is bounded by
C r^(-d-2a)q^(-1), because each 1/r or 1/r^2 term can be bounded
by the corresponding power of q. At large q each of the three terms
in RFD8 integrates to the stated power of r. In d=2 the logarithm
is integrable; in d=1 the largest undifferentiated term contributes
q^(-a-1) to the first derivative and q^(-a-3/2) to the second,
which are both integrable for a>0. The full positive potential
still requires a>1/2 in d=1, exactly as stated.

These checks prove all of RFD12. They also give locally uniform
dominating functions on annuli, so differentiation under the q
integral yields an actual continuous derivative, not merely a
distributional gradient bound.

## 3. Gradient modulus and exact receiving current

For |h|<=r/4, the line segment lies in a comparable annulus.
Integrating the two first-derivative bounds over q<|h|^2 costs
C |h| r^(-d-2a). The small-q Hessian integrated from |h|^2 to
r^2 costs the same quantity times log(r/|h|). The large-q Hessian
costs no logarithm. This is exactly RFD14. No pointwise second
derivative of the rough full-row potential follows or is used.

The matrix is even, so b=div N is odd. On a sphere of radius r,
the constant-gradient part of the integration-by-parts boundary
vanishes by evenness, while the remaining part is bounded by
`r^(2-d-sigma) r^(d-1) r = r^(2-sigma)`. It tends to zero.
Hence RFD16 has the correct negative sign. Distributionally the
adjoint equation has PLUS div of `(1/2)b*mu`, checking the corrected
current sign in RFD17.

When sigma<1, the current kernel is locally integrable. Integrating
its radial decreasing majorant over any receiving ball gives
C R^(1-sigma), uniformly over the departure point. This proves
RFD18 with only finite mass, no velocity moment and no spatial
density. Joint measurability follows from Gaussian convolution and
the unique uniformly monotone inverse.

## 4. Precise scope and provenance

PMP5 already proves the positive full Riesz factorization in this
same dimensional range. RFD's additional claim is the explicit
receiver-side derivative control of its PMG gauge; the note gives
the correct prior attribution. Source dependence remains arbitrary
and measurable. The equation still differentiates the original
measure in time and transport, while the elliptic matrix multiplies
its Riesz potential. Neither receiver C1 regularity nor the signed
current identity licenses replacing one of those measures by the
other or importing a local kinetic Hölder theorem without the
full transport commutator.
