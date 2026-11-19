# Independent audit of SXF32: a source-preserving nearby spatial freeze

Date: 2026-11-19 UTC. Auditor: `/root/alternative`.
Verdict: **NO_GAP_FOUND** in the stated pointwise estimate and the
specified stopped finite-interlacing law. This is not a formal proof
certificate, a generic change-of-law estimate, or a target resolution.

Frozen source:
`../notes/receiving_source_preserving_spatial_freeze.md`, blob
`52c3503d3eecd72e8671396618aa92694e887f23`.

The complete source was read, not merely its summary. I also reread
the complete UGL32 and FSR32 sources at blobs
`5c721217102b734b832735f360707121a55f0c78` and
`e902634da45d332d37d2bb5cf6a71edfc9b4d89a`. The complete NDF source,
`research/2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md`,
blob `0f184cb691962419934f90accfa723bed27e1a36`, was fetched at the fixed
repository base and read in full. UGL's nonnegative continuous R_i,
pointwise original source inequality, compact-contact and growth
assumptions are inherited inputs; they must remain in an application.

## 1. Scalar margin and original receiving costs

For f_s(B)=B/sqrt(B^2+s^2), the first scalar comparison follows from
the 1-Lipschitz absolute value and |f_s|<=1. Its remainder at B is
at most s. The inequality 2|A-B|<=s+|A-B|^2/s gives the stated
2s+|A-B|^2/s upper bound. Multiplication by Lambda/2 gives SXF4
with the displayed constants.

The extremal row is lambda/2 when A_w>=0 and Lambda+lambda/2 when
A_w<0. For every original k_i in [lambda,Lambda], its product
difference is therefore at most -(lambda/2)|A_w|. The full contact
identity delta_w^2 h_i=A_w+G_w+G_-w, with nonnegative gaps, yields
SXF6 at the actual original sender, without using a source equation
at the spatially frozen point.

After the paired factor 1/2, the negative terms initially contain
-(lambda/4)A_U and -(lambda/2)int(G_w+G_-w)nu. Since
A_(h_i)<=A_U+int(G_w+G_-w)nu, these dominate the two reserves in
SXF7. The retained gap margin is sufficient for the later full gap
budget. Neither a source--receiver row symmetry nor a receiving
coefficient substitution is used.

## 2. Inner-mark calculation

The metric square-root estimate gives the frozen center height H_1.
At a low center, the absolute paired increment is bounded by
4sqrt(H A_Q)|w|+2A_Q|w|^2, and the analogous frozen-center bound
uses H_1. This gives one |w| bound for A_w-B_w.

Applying the pure-spatial square-root estimate separately at the two
receivers and twice at the sender gives

    |A_w-B_w|<=8sqrt(DH)r+4sqrt(D A_Q)r|w|+4D r^2.

For r,|w|<=1 this supplies the other bound by C_* r. The proposed
maximum defining C_* therefore proves SXF8. Radial integration then
gives exactly

    int_0^r u^(1-kappa-sigma)du
       +r^2 int_r^1 u^(-1-kappa-sigma)du
       <=[1/(2-kappa-sigma)+1/(kappa+sigma)]
                                      r^(2-kappa-sigma).

Both source integrability kappa>sigma and positive freezing power
kappa<2-sigma are retained. Their interval exists exactly for sigma<1.
No full unweighted Hellinger hypothesis is inserted.

## 3. Full outer tail and absorption

Writing d=sqrt(D)r, the pointwise estimate
|U(z+shift)-U(z)|^2<=8d^2 U(z)+2d^4 follows by squaring the
square-root bound. Weighted Cauchy--Schwarz for the coefficients
(1,1,-2) has total absolute weight four. It gives precisely the
factor 32 in SXF10, including its constant term.

The received-height sum plus twice the source height equals
delta_w^2 U+4U. Nonnegativity and U<=H yield its outer integral
bound by A_U^(>1)+4H N_out. This proves SXF11 without a quadratic
bound at large w and without a native-stage growth constant.

Multiplying its curvature term by Lambda/(4epsilon) produces
8Lambda D r^2 A_U^(>1)/epsilon. SXF12 makes this at most
(lambda/16)A_U^(>1), leaving the full lambda/16 envelope reserve
in SXF14. The regularizer integral and all three terms of E_fr are
consistent with the paired normalization. Original receiving values,
including arbitrarily large velocities, remain literal.

## 4. The actual law is explicit and the source passage is legal

The upper core in SXF15 has a fixed additive symmetric truncated-
stable law. Its outer proposal rate is finite, with bounded Borel
acceptance probability depending only on time and velocity. Finite
interlacing therefore constructs a conservative consistent strong
Markov velocity family, and position is its actual integral. A
time-dependent deterministic frozen path xbar is harmless: it enters
the row only as a prescribed time parameter, and no derivative of
xbar is taken in the source calculation.

The maximum core increment of the row is Lambda. Semiconcavity gives
delta_w^2 U<=2A_Q|w|^2, so the paired source increase is at most
Lambda A_Q int_(|w|<=rho)|w|^2nu, exactly E_core. Negative paired
curvature only improves this one-sided estimate.

For the inner-annulus passage, the O(r_small^(2-sigma)) omission is
the ORIGINAL smooth contact field's small-mark integral. It is not
an absolute second-derivative estimate on the envelope. The latter
can have corners. Keeping nonnegative fixed-annulus curvature and
contact costs, then taking Fatou and the monotone annular limit, is
the same legal passage as UGL32. Subcritical receiving growth and
the spare stable moment give class-D uniform integrability before
the honest exit is taken.

The local source-law identification with the specified full core
family does not require uniqueness for an arbitrary rough-row
martingale problem. Here uniqueness follows from the additive core
and a bounded total-rate jump perturbation: the successive outer
jump construction, equivalently its bounded-perturbation expansion,
fixes the transition family. A locally stopped solution can be
continued from its literal exit by that family, giving the same
stopped law. A slowing clock during the source construction therefore
does not change the law before the declared safe-region exit.
This justifies applying the conditional source supermartingale to
the explicit family and proves the stopped statement SXF17.

NDF applies to the full position-independent finite-interlacing family,
including its common continuation. Its conclusion is spatial Fourier
decay and a spatial marginal density; it is not a phase-density or
arbitrary killed-law conclusion. SXF32 keeps these distinctions.

## 5. Scope that remains unresolved

The resulting source certificate belongs to the nearby frozen row
with the stated upper core. It is not transported from the unchanged
union law. The safe spatial radius, metric constants, height stop,
regularizer and core radius remain in its error. Applying NDF to a
full family does not erase losses at the local safe-region exit.
Pasting several spatial blocks needs a separate exact history and
communication estimate. The note correctly makes no claim that its
common receiving mass beats the fixed-metric retention error, and
does not extend its inner-mark calculation to sigma>=1.
