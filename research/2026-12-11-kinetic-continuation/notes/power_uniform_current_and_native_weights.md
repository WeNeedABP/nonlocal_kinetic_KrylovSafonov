# A penalty-uniform physical estimate and a native weight test

11 December 2026, entropy worker. **PUC39**, auxiliary lemma.
**NWT39**, current identities and conditional route diagnostic.
This note retains the variational objects and all physical conventions
of FRT39 (finite_receiver_transfer.md) and the whitened Gaussian
scores of NRT39 (natural_scale_finite_receiver_transfer.md).
There is no regularity conclusion from this note.

## 1. Uniformity in k at the expense of the gap exponent

In both FRT39 (1) and (2) a further lower bound is

    -C Lambda (sqrt(p) kappa)^sigma U^(sigma/2) Z^(1-sigma/2).  (P1)

This gives the natural scale for all k>=1 when Z/U has a positive
lower bound. It can be used together with NRT39 by taking the
better of the two bounds. The amplitude version still pays exactly
the stated k-fold native energy.

To verify this, write g_i=R_i^p. The lower Gaussian ratio for A_i
and upper ratio (N9) for P in NRT39 directly imply, for every u,

    g_i(y+Gamma^(1/2)u)
       >=g_i(y)[1+p u.(m_i-m_P)-C p r^2(1+D)].

Here r=|u|. Integrating inside the old Gaussian then over the
original tagged priors costs <=C_n p r^2 U in the remainder since
int P(1+D)<=C_n U. The squared linear coefficient has integrated
norm <=C_n p U, by NRT39 (N8), conditional Jensen, g_i<=1, and
g_i log(1/R_i)<=1/(ep).

For the scalar J in FRT39 use its (6) and Jensen on the entire
probability K(y-z)chi_i/a_i at each sender, with
chi_i=b_i^m R_i^(p-1), a_i=b_i^m B_i. This gives

    J(log B_i')-J(log B_i)
      >=p t0^2 int K(y-z)chi_i[1-exp(-epsilon X)]/epsilon dy,

where X=u.xi-r^2/2, epsilon=p/(2-p). For r<=1/sqrt(p),
the Taylor remainder inside the bracket after division by epsilon
is bounded by C r^2(1+p|xi|^2)exp(sqrt(p)|xi|). As in FRT39 (4)
the integral of chi_i exp(p|xi|^2/4) against dB is <=C_n U.
Thus the integrated remainder is <=C_n p r^2 U. The integrated
squared slope divided by k is <=C_n p U by Cauchy--Schwarz,
using a_i<=2k and int chi_i |xi|^2dB<=C_n U/p.

Applying the FRT39 receiving minimization and then pairing proves
an integrated negative-part bound C_n Lambda p r^2 U at those
marks. The universal large-mark bound C_n Lambda Z also holds
at every radius. Since Z<=U, the minimum of the two bounds,
with a changed constant, is valid at all radii. Polar integration
proves (P1).

## 2. Scalar completion at nonnegative heights

The following calculation applies at a fixed smooth stage with a
common original law and full receiving heights F_i>=0 satisfying
A_q F_i<=C. Put D_i=F_i+C(T-t), so A_q D_i<=0, keeping every
receiving value. For a positive decreasing convex function a(D),
take tagged carrier weights a(D_i) on that same physical law.
The Moreau gap derivative at an insertion is h_i. At the level of
the usual differentiable chain rule the part arising from a
material change of D_i is a'(D_i) h_i A_q D_i>=0. The remaining
exact physical mark is

    a(D_i') h_i' - a(D_i) h_i - a'(D_i) h_i (D_i'-D_i).       (P2)

This is just the product chain rule with the linear height change
removed. It does not change the native source constraints.
One may work on fixed symmetric annuli before any integration.

For a(D)=exp(-B D), B>0, dividing (P2) by a(D_i) gives

    t h_i' - h_i - h_i log t >= h_i log(h_i'/h_i),
    t=exp[-B(D_i'-D_i)].

The minimum over t>0 is at h_i/h_i'. For a(D)=(epsilon+D)^(-m)
with epsilon,m>0 the corresponding calculation gives

    t^(-m)h_i'-h_i+m h_i(t-1)
       >=(m+1) h_i [(h_i'/h_i)^(1/(m+1))-1],
    t=(epsilon+D_i')/(epsilon+D_i).

Equality in the relaxed comparison occurs at t=(h_i'/h_i)^(1/(m+1)).
Both formulas assume positive insertion gaps, as for two positive
tags. In contrast, a powered cutoff a(D)=(A-D)_+^m, m>1, at a
sender with D_i<A gives only

    (P2)/a(D_i) >= (m-1)h_i[1-(h_i/h_i')^(1/(m-1))].

For D_i'<A minimize t^m h_i'-h_i-m h_i(t-1) over all t>=0.
For D_i'>=A the lower bound follows by evaluation at t=0.
The adverse factor here is not bounded uniformly as h_i' decreases.

The exponential choice could exploit a fast endpoint from a
logarithmic height separation. Its log-influence mark comparison
does not justify stable integrability at infinity: a quadratic
logarithmic drop has divergent integral against a stable tail
of order below two. The reciprocal power gives a bounded negative
large-mark comparison, but a merely logarithmic height separation
at the fine end then gives only inverse logarithmic suppression.
The powered cutoff has its own adverse ratio above. None of these
scalar tests supplies a complete physical plus covariance clock.
A further comparison would have to use actual receiving-field
information, a different observer, or a separate history estimate.
