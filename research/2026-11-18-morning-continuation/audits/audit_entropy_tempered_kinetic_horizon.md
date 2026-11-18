# Independent review of the tempered kinetic horizon

Reviewed 18 November 2026. TKH29 v1 has source blob
**de834fc8372a05a0fb96099c6ce5b2cd486bbc49**. The backward horizon
identity, small-shift comparison and PBS29 current (6) were checked
on existing original forward laws at strictly positive observation
widths. The fine endpoint uses the certified support decoder on the
declared native strip. [Source](../notes/native_tempered_kinetic_horizon.md)

## Backward generator and kinetic scaling

In free coordinates \(Z=(X-tV,V)\), the compensator has its original
stable density and the mark is injected by \(L_tw=(-tw,w)\). Both
physical and reference truncation corrections on symmetric finite
annuli vanish. For fixed terminal time \(T\), splitting the independent
reference increments at an intermediate time gives
\(\partial_t K_{t,T}=-L_{L_t,m_t}K_{t,T}\) on smooth bounded tests.
Convolving the forward equation, the deterministic mark commutes
with convolution and leaves the observed conditional physical rate
minus \(m_t\). Its lower bound is \(\lambda-c>0\). The conditional
rate difference at a given increment is unchanged by this subtraction.
A killed balance acquires its actual receiving measure convolved
at that same time.

Apply the shear \((z_x,z_v)\mapsto(z_x+t z_v,z_v)\), then inverse
kinetic dilation of width \(h=T-t\). Substituting
\(s=t+hu,\ w_{\rm phys}=h^{1/\sigma}w\) turns each mark into
\((-uw,w)\). The factors \(ds=h\,du\) and the stable prefactor
\(h^{-1}\) cancel, and the tempering becomes
\(\exp[-|w|/(1-u)^{1/\sigma}]\). The standardized kernel is fixed.
For a sufficiently small real \(a>0\) its Lévy integral for each
directional exponential moment is finite: a quadratic integrand
at zero and the exponential tail bound suffice. Summing over the
finitely many sign vectors, after reducing \(a\), gives a norm
exponential moment.

## Packet promotion as a pointwise estimate

On the two separated timestamp intervals, the dyadic packet measures
are jointly dominated by the reference intensity. At \(|w|\le1\),
split where \(2^j|w|\) first exceeds one and sum the increasing
geometric series before that split and the exponentially decreasing
series after it. This costs \(C\varepsilon |w|^{-d-\sigma}\).
At larger radii the strict gap between the packet decay rate and
the worst cutoff on the two time intervals absorbs the polynomial
prefactor. The positive remainder is an independent convolution.
The total packet second moment is finite since
\(\sum_j 2^{-j(2-\sigma)}<\infty\). Almost every count array has a
finite sum of conditional second moments, so adding finite packets
to an array is compatible with its conditionally centered infinite
sum.

Given a first common occupied level \(j\), distinguish one independent
mark from each time interval at that level. Conditional on their
respective timestamps, the linear map from their two velocities to
phase is invertible, with inverse uniformly bounded by timestamp
separation. The two packet densities have scale \(2^{-j}\). The
image has log translation bound \(C2^j|\delta|\); it persists after
convolution with the other increments and averaging in the timestamps.
Now fix all counts except those at level \(j-1\). In each empty bin
of that level insert one mark. The ratio of the new count pattern's
probability to the old pattern's is its Poisson mean in each inserted
bin, and is at least \(c2^{j\sigma}\) for all large \(j\). Each new
density is the old conditional density convolved with at most two
independent marks. With fixed positive probability the added phase
shift is at most \(C2^{-j}\), so the new density is at least a fixed
constant times the old one at every output. An occupied pair has at
most three preimages for this operation. Integrate these finite-bin
comparisons over the other counts. This proves (4) for the
unnormalized contributions and avoids conditioning on a positive
probability for any particular infinite count array.

Iteration now gives \(\sum_j 2^{nj} f_j(z)\le C_n K(z)\) for every
fixed integer \(n\): after a fixed starting index, the successive
product decays as \(C^m2^{-\sigma m(m+1)/2}\). For \(n=1\) this gives
the claimed weak gradient bound. Positive mollification and uniform
local log comparison extend the normalized density from Lebesgue
points to a strictly positive continuous representative obeying (5).
A physical \(L_t\) increment is pure velocity in the chart at time
\(t\), yielding the required normalized mark size
\(h^{-1/\sigma}|w|\).

## Fixed-floor regularity for the physical first variation

For \(\sigma\ge1\), bounding a single first difference by \(C|w|\)
alone would not make the individual adjoint density generator
absolutely integrable. The following reconstruction establishes the
stronger fact required here. The chosen
\(\rho(w)\propto e^{-B\sqrt{1+|w|^2}}\) has
\(|D^\alpha\rho|\le C_\alpha\rho\) for every fixed order. The
two distinguished packets at level \(j\), after their bounded-inverse
linear map, therefore give
\(|D^\alpha f_j|\le C_\alpha 2^{|\alpha|j}f_j\) distributionally.
All other increments are positive convolutions. The preceding
promotion bound permits summation and gives
\(|D^\alpha K|\le C_\alpha K\), in particular \(K\in W^{2,1}\).
At any fixed floor on a bounded physical strip this gives the
corresponding uniform \(W^{2,1}\) estimate for \(K_{t,T}\).
For a single mark its centered kernel then has \(L^1\) norm bounded
by \(C\min(|w|^2,1)\) on that floor. Each original bounded marked
measure may be integrated against this estimate. The actual color
density has an \(L^1\) time derivative from all physical marks, plus
the finite true sink if present.

This supplies a direct chain rule, for example by Fubini in free
phase and bounded-gradient Brier regularization. The time atoms of
a sink give the exact difference of Brier values at the densities
before and after the removed measure. Continuous losses use their
actual gradient pairing. At a conservative positive floor the
color densities are positive, and the limiting gradients are bounded.
Equivalently one can first convolve the whole observer with a fixed
smooth free-coordinate approximate identity, apply the bounded-gradient
chain rule, then let its width tend to zero. The relative estimates
are uniform in that extra convolution, and Fatou has the favorable
sign for the retained nonnegative production. Applying PBS29 with
these justifications proves (6), with the complete physical row,
its positive \(\ell/2\) production and its \(CkR^2/(\ell h)\) loss.

## Decoder and scope

At \(h=e^{-\sigma z}\) a physical kinetic displacement exceeding
the certified \(e^{-\gamma z}\) threshold requires a standardized
velocity of size at least \(c e^{(1-\gamma)z}\) or a standardized
position of size at least \(c e^{(1+\sigma)(1-\gamma)z}\).
The norm exponential moment therefore gives the double-exponential
one-block error. Conditional on the retained original source, the
observation noises on separate blocks are independent. A majority
requiring \(l\) errors has the stated binomial bound even when the
retained physical source coordinates are correlated. For any fixed
\(k,l\) its starting scale can depend on \(k/l\). A starting scale
uniform in large \(k\) for a prescribed \(e^{-A k z}\) bound follows,
for example, with OTR's \(t_*=\lceil3k/4\rceil\), so \(l\)
is a fixed fraction of \(k\). The argument applies to the appropriate
ordinary-good supports in their fixed-\(\alpha\) separation range.
An actual failing jump's own receipt has its separate debit.

A further fixed free-coordinate displacement preserves the local
translation bound and the fixed-horizon generator identity by
convolution. On standardized unit balls, (5) and the exponential
moment give \(K(z)\le C e^{-c|z|}\). Kinetic dilation contributes
the stated determinant \(h^{-d(1+2/\sigma)}\). I also checked the
GTR29 envelope application at its exact source ea80aaf701aa8819c1ae91c52b792d6c55d5f1bc
and audit 8564a43e719df0e3eb2577da812b218ba77edaaf.
GTR's reference is a probability convolution of a fixed polynomial
density, so both signs of a translation by \(w\) cost at most
\(C(1+|w|)^L\) for its fixed exponent \(L\). Its original unit-ball
mass bound therefore survives adding the standardized-moment core on
a bounded physical strip. The core output density changes by a bounded
factor on the full image of a standardized unit ball by (5). This
image lies in a fixed phase ball and has volume comparable to the
kinetic determinant, proving the proposed pointwise upper bound.
A second convolution with the reference uses its subconvolution
bound. On the other side the good-plus-core measure has fixed positive
compact mass. Its broad convolution is at least a constant times the
reference, with the stated mixture weight. Time-dependent weights
add their own derivatives. The true intermediate receipts, endpoint
slopes and physical-time faces remain to be paid.

**Verdict:** **NO_GAP_FOUND** for the stated backward observer, its
fixed-floor physical entropy inequality, and its conditional support
decoder use points. The unrestricted classical Hölder target remains
open. PBS29 source 208b71a3c871059dfeadddb36c26dec525af736c and review
ca80879166b6ef1474bf3a34ba39da3a66b0ab80, plus NST29 v2
a0fbac212c45452d907074e56c23cd70ff49eb03 and OTR29 v1
28004b5d430372115f827be856dee0fe159d54aa, were read at the relevant
current and original-population use points.
