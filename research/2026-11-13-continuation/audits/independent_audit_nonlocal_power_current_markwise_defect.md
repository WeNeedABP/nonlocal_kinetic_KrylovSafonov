# Independent audit: nonlocal power current and markwise convex defect

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
CANDIDATE_VERSION: NPD v1, notes/nonlocal_power_current_and_markwise_convex_defect.md,
exact Git blob cbd662110034bd91d4b046d6038b16ba055731ea.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent written reconstruction of the
complete source, with a fresh local Git hash comparison. This is not formal
verification and does not certify its proposed future telescope.
VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

## 1. Scope checked and not checked

Checked the scalar pair inequality, all powers and constants, convexity,
actual transformed kinetic forward equation, future-copy sign, density
weights, finite-annulus integration by parts, full-mark interpretation,
power chain rule, and the separate markwise compound-Poisson de Bruijn
identity.

Not checked or supplied: a common-channel bound on the diagonal defect,
a physical-time derivative of a coefficient label, spatial occupation
uniform integrability, or any implication completing the target estimate.
The note explicitly leaves these obligations open. Its use of the
Hao--Zhang source is contextual; NPD1--13 are reconstructed directly
here and do not depend on importing that source's local theorem.

## 2. Scalar Hessian and the genuinely small factor

Along an affine segment in (p,q), put a=q/p and u=pdot/p.
Then addot=-2u adot. Direct differentiation of p^gamma a^2 yields

    p^gamma [2 adot^2+4(gamma-1)a adot u
                          +gamma(gamma-1)a^2u^2].

Completing its square gives exactly NPD3:

    p^gamma [2(2-gamma)adot^2/gamma
           +gamma(gamma-1)(a u+2adot/gamma)^2].

Both coefficients are nonnegative for 1<gamma<2. The derivative of
the segment ratio is adot=p p'(a'-a)/p_t^2. Integration of this
Hessian is exactly the symmetric Bregman defect, since the segment
velocity Y'-Y is constant.

Exchange endpoints so p'>=p. The positive part of the physical pair
term is zero unless (a'-theta)p'<(a-theta)p. In that case the precise
consequences are

    p'/p<(a-theta)/(a'-theta)<=R,
    (lambda-theta)(p'-p)<p(a-a').

No independent density-ratio assumption has entered. Concavity of
r^(gamma-1) bounds its increment by
(gamma-1)p^(gamma-2)(p'-p). The other negative increment has magnitude
at most p(a-a'). Their product is therefore bounded by

    gamma(gamma-1)p^gamma(a-a')^2/(lambda-theta).

On the affine segment p_t>=p and p p'/p_t^2>=p/p'>1/R, so the first
nonnegative Hessian square alone gives

    D_gamma >= 2(2-gamma)p^gamma(a-a')^2/(gamma R^2).

Combining the two inequalities gives the displayed C_gamma exactly.
For fixed theta<lambda and structural bounds, C_gamma stays finite
as gamma decreases to one. The positive part therefore retains
the gamma-1 factor. The proof handles p=p' separately and never
divides by a zero coefficient difference.

## 3. Actual kinetic transformation and the copy sign

For the ACTUAL even-row process with dX_s=V_s ds,
Z_s=(X_s-sV_s,V_s) has a jump L_s w=(-s w,w). Between jumps the
kinetic drifts cancel in this transformation. The corresponding
smooth-test martingale identity, localized if necessary, therefore
has generator

    (1/2) int delta^2_(L_s w) phi k_s(w) nu(dw).

Conditioning k_s(w) on the actual current phase gives the coefficient
measure Q_(s,w). It is between lambda mu_s and Lambda mu_s as a measure.
This remains true for predictable history-dependent rows; no
Markov uniqueness or coefficient time derivative is required.
Using pre-jump phase in the compensator causes no discrepancy in
the ds-almost-everywhere marginal identity.

The future-copy characteristic exponent is negative theta times
the integral from s to t of (1-cos(xi dot L_r w)).
Differentiating its LOWER endpoint gives positive theta times
(1-cos), whereas the Fourier symbol of delta^2/2 is negative
(1-cos). Thus partial_s K=-(theta/2)int delta^2 K nu, with the
minus sign in the source. Adding this derivative to the physical
forward derivative gives precisely Q_w-theta P in NPD9.

The same independent convolution acts on the coefficient measure
and its marginal. Hence Q_w/P is the correct receiving conditional
coefficient and stays in [lambda,Lambda]. Replacing it by an
independent coefficient prior would be a different statement;
the note does not do so.

## 4. Integrability and the physical-power formula

The fixed strictly positive mollifier makes P(z)>0 everywhere and
bounds P uniformly. Its integrable bounded second derivatives
bound the L1 and L-infinity norms of every paired small-mark
increment by C|L_s w|^2. On compact physical time intervals this
is C|w|^2. The stable large-mark mass is finite and is controlled
by zeroth norms. Thus the distributional derivative in NPD9 is
an L1-valued integrable derivative; P is locally absolutely
continuous in L1 and uniformly bounded.

The power chain rule follows either by pointwise absolute
continuity and Fubini or by the corresponding bounded-derivative
Nemytskii argument. For each fixed mark,

    int A delta^2_h B = -int (A(z+h)-A(z))(B(z+h)-B(z)) dz.

With A=P^(gamma-1), B=Q_w-theta P, this gives NPD10 including
the factor gamma/2. Applying NPD2 pointwise and then retaining
only the positive pair part gives NPD11 with its factor 1/2.

One interpretation detail should remain explicit in reuse:
the full signed expression is obtained from the finite-annulus
identities by integrating its SIGNED spatial integral first.
This spatial integral is O(|w|^2) at small marks by its equivalent
paired-generator form. The note does not need or assert a
uniform absolute double-integrability bound for each signed
pointwise pair. If the full nonnegative defect is integrable,
the signed left side converges by domination of these spatial
integrals and the defect side by monotone convergence.
If it is infinite, the inequality has an extended nonnegative
right side and supplies no finite current control. This matches
the source's stated scope.

The argument uses neither a first stable velocity moment nor
strong continuity of unbounded kinetic free flight on C_b.
All source/exit/Doob-odd corrections are explicitly excluded
from the untransformed conservative equation and must be added
before applying it to those populations.

## 5. The auxiliary de Bruijn identity stays markwise

Freeze s,t,epsilon and the ONE coefficient label w. Both P and Q_w
are evolved by the SAME symmetric compound-Poisson semigroup.
The ratio remains in [lambda,Lambda]. The partial derivatives of
Phi_gamma on this cone are

    Phi_p=(gamma-2)a^2 p^(gamma-1),
    Phi_q=2a p^(gamma-1),

and are bounded on the uniformly bounded density range. Thus the
bounded finite generator and L1 chain rule justify differentiating
the potential. Symmetric integration by parts gives

    -V_w'(b)=(1/2) int
         [grad Phi(Y(z+h))-grad Phi(Y(z))] dot
                         [Y(z+h)-Y(z)] dz.

This is exactly NPD12, nonnegative by convexity, with no missing
density factor. Substitution into NPD11 gives NPD13.

Finally Phi(P,Q_w)=a_w^2 P^gamma<=Lambda^2 P^gamma.
This bounds one V_w, but the stable mark measure has infinite
mass. Integrating that bound over all marks would be invalid.
The author keeps the physical mark diagonal and explicitly
declines to replace the w-specific channel derivative by a
different common full-stable channel. That remaining issue is
not resolved by this audit.

## 6. Conclusion and next obligation

The scalar coefficient-energy reduction and its actual-row
power identity are mathematically consistent in their written
scope. No correction to the frozen source was required.
The remaining task is a genuine finite, common-channel
scale telescope for the integrated diagonal defect, retaining
physical time variation and any changing mark weights.
This audit proves neither that telescope nor the authoritative
Hölder estimate.
