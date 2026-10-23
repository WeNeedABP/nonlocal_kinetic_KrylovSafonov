# Audit of the positive-collision potential probe

CANDIDATE_VERSION: positive_collision_probe.md, frozen Git blob
5325936207e8076a3e83dd7ae3488714d8192cc5.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written review by
/root/conditional_bridge_audit/kakeya_source_check, requested by root.
The reviewer did not author this candidate. The reviewer previously
worked on other project checks, read SUMMARY first for this task,
reread the exact target/current checkpoint, and had already read the
complete research procedure. This is a separate model-worker calculation
check, not blinded expert review or formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: PC1–PC4 only, in one velocity dimension
and 1<sigma<2. Checked the potential identity and comparison constants,
local integrability, Radon–Nikodym reduction, Riesz/Bessel commutators,
strip-only diagnostic, and convex production. PC5 is outside this
assigned audit. No projected occupation theorem, process-existence
theorem, or full-target Holder conclusion is established here.

VERDICT: **NO_GAP_FOUND in PC1–PC4 within their stated scopes.**

ISSUES: No material error found. PC2's “bounded source” concerns a uniform
structural bound from the available data, not boundedness for one fixed
smooth test. PC4's “suitable growth” requires the production integral to
exist, or an explicitly allowed nonnegative extended value. The candidate
expressly avoids an unqualified Dynkin assertion.

## Most fragile steps reconstructed

### PC1: full adjoint collision and constants

For phi in C_c^infinity(R),

\[
 \Delta_w^2\phi(u)=
 \int_{-|w|}^{|w|}(|w|-|r|)\phi''(u+r)\,dr.
\]

Multiply by K(u,w)/2 and integrate against mu. Substitution v=u+r gives
the claimed distributional identity. This never exchanges base and
destination velocities, so it requires no detailed balance.

The scalar integral is

\[
 \int_a^\infty(r-a)r^{-1-\sigma}dr
 =a^{1-\sigma}\left(\frac1{\sigma-1}-\frac1\sigma\right)
 =\frac{a^{1-\sigma}}{\sigma(\sigma-1)}.
\]

The factor two from both increment signs cancels the generator's
one-half. This gives exactly PC1.3. At a=0 the potential can be infinite.

Because 1-sigma lies in (-1,0), integrating |v-u|^(1-sigma) over a
fixed compact velocity interval is bounded uniformly in u. Integrate
against the finite mu to obtain local integrability and absolute
integrability for Fubini against compactly supported phi''. Atoms of
mu therefore do not invalidate the distributional identity.

For a kinetic measure, disintegrate velocity relative to projected
(t,x) measure. The same bound constructs locally finite N and g even
when that projection is singular. These measures are sigma-finite in
velocity; global velocity integrability is not needed. The two-sided
comparison gives N=a*g by Radon–Nikodym with the stated bounds.
Off the support of g, assign a any admissible value.

With beta=2-sigma, the Riesz kernel is
kappa_beta*|v|^(1-sigma), so the coefficient bounds divide those in
PC1.3 by kappa_beta, exactly as written. Positivity of kappa_beta
follows from the positive heat-kernel representation of the multiplier
|eta|^(-beta), valid for 0<beta<1.

### PC2: commutator signs and order

With Fourier convention exp(-i(x*xi+v*eta)), transport is
partial_t-xi*partial_eta. For m(eta)=|eta|^(-beta),

\[
 (\partial_t-\xi\partial_\eta)(m\widehat\mu)
 =m\widehat{T\mu}-\xi m'\widehat\mu,\qquad
 m'/m=-\beta/\eta
\]

away from eta=0. Since N=a*g,

\[
 m(-\eta^2)\widehat N
 =-|\eta|^{2-\beta}\widehat{ag}
 =-|\eta|^\sigma\widehat{ag}.
\]

Both sign and coefficient in PC2.1 are correct. The candidate correctly
reserves the low-frequency interpretation to the original commutator;
it does not multiply arbitrary distributions by 1/eta.

For the Bessel multiplier, m_B'/m_B=-beta*eta/(1+eta^2), giving the
positive commutator sign in PC2.2. At eta of order r^(-1) and xi of
order r^(-1-sigma), both Riesz multipliers have order r^(-sigma).
Thus this rewriting provides no lower-order source gain.

Convolution in velocity sends v*mu to the displayed convolution of
u*mu, giving the flux identity when the stated first moment exists.
The Bessel kernel is positive by its heat-kernel mixture. For
mu=delta_(u0), the flux/density ratio is identically u0. This verifies
the diagnostic; it is not a claim that this prior solves the diffusion.

### PC3: exact scope of the strip counterexample

For mu_t=delta_(u0*t)(dx)delta_(u0)(dv), distributional differentiation
gives partial_t mu=-u0*partial_x mu and
v*partial_x mu=u0*partial_x mu. Hence Tmu=0. The proposed
N=m(dt,dx)dv has zero second velocity derivative and mass 2R*m on
[-R,R]. Its projected occupation lies on a spacetime line.

This N fails the full PC1.3 comparison: the actual comparison potential
is unbounded near u0 and tends to zero at infinity, whereas N's
velocity density is constant. The example therefore refutes only
the weaker strip conditions, as explicitly claimed.

### PC4: convex production and limitations

For y=u-a,

\[
 |y+w|+|y-w|-2|y|=2(|w|-|y|)_+.
\]

The generator's one-half cancels this two; integrating over the two
increment signs produces the factor 2 in PC4.1. At y=0, the
small-increment integral includes integral_0^1 r^(-sigma)dr and
diverges. The large-increment integral is finite because sigma>1.

For smooth convex phi, phi'' is nonnegative. The potential-production
identity follows from the triangular identity and Tonelli, subject to
the stated finiteness/growth qualification. It supplies no justified
transport differentiation for a merely measurable center a(t,x).
The candidate leaves that obligation open and asserts no unauthorized
moving-center or singular-measure limiting step.

## Source and hypothesis checks

The claims follow from the displayed integrals and Fourier calculations;
no delicate external theorem application is required. The kernel
positivity facts follow from positive heat-kernel mixtures. The
constructive scope uses d=1, 1<sigma<2, finite positive velocity measures
or their kinetic disintegrations, the stated even stable kernel, and
PC2's explicit regularity qualification. These auxiliary conclusions
do not resolve the original full-class problem.

Observed working clock during audit: 2026-10-23T14:59:28Z.

