# Independent reconstruction of the nonzero-velocity contrast order

Date: 3 November 2026. Auditor: `/root/communication`.
Primary source: `counter_nonzero_velocity_sharp_contrast.md` (NVC),
frozen blob `63ac086a834e9ef6bb96c4631e2b3508a1860c76`.
Companion: `counter_center_contrast_asymptotic.md` (TCA), frozen blob
`237e05063e6e993137ac79c0603ad6ab432322ac`.
Verdict: **NO_GAP_FOUND in the written analytic claims of NVC and TCA,
within the stated radial-profile and dimensional scopes.**

The complete HCP family was independently audited in
`comm_audit_high_contrast_power_families.md`. This receipt does not
assert a fixed-contrast counterexample to the target, nor optimality
among profiles outside this template.

## 1. The sufficient logarithmic improvement

With b=p log(1/p), the proposed receiving annuli use
R=256/sqrt(b) and logarithmic half-width sqrt(b)/16. The exact two
receiving-radius errors from HCP are each at most 8/R. Their sum with
the selected-phase error is at most sqrt(b)/8. The receiving sine
therefore has magnitude at least 1-b/128 with the selected sign.

For L=log(1/p)>=2,

    log(R/3)=L/2-(log L)/2+log(256/3)>=L/3.

The receiving amplitude is at least (1+b/3)rho^p. Multiplying by
1-b/128 gives at least (1+b/4)rho^p for b<1. Retaining the complete
departure term gives curvature magnitude at least b rho^p/2 on the
selected sign annulus. The annular stable mass is comparable from
below to sqrt(b) b^(sigma/2)rho^(-sigma). Thus both curvature signs
have lower mass c b^((sigma+3)/2)rho^(p-sigma).

The fixed-after-p core selection, full exterior values, exact row
interpolation, and bounded forcing follow from the previously audited
HCP steps without a simultaneous p/r limit. This verifies NVC1's
sufficient contrast and the unchanged spatial exponent test.

## 2. Exact nonzero-velocity curvature

The function

    phi_p(u)=|u|^p[cos(log|u|)-p sin(log|u|)]

has phi_p(1)=1 and phi_p'(1)=0. The factor sin(theta_p), with
theta_p=arctan(1/p), converts it exactly to the profile at its radial
maximum. In dimension one the two mark directions cancel the one-half
in the symmetrized generator, giving precisely the P_*,N_* integrals
in NVC7; no missing factor of two appears.

At p=0 the full centered difference is strictly negative for every
finite y>0 away from y=1. For y<1 the larger receiving radius is in
(1,2), so it cannot be a nontrivial power of exp(2 pi). For y>1 two
such powers would have difference at least exp(2 pi)-1 rather than
two. Near y=0, the uniform negative second derivative supplies the
quadratic bound. Near y=1, the first receiving cosine has a fixed
deficit below one and the other receiving value is at most
sqrt(1+p^2). These arguments give the claimed absence of positive
curvature on every fixed bounded interval for sufficiently small p.

## 3. The escaping positive marks and their total mass

Expanding the complex power at y yields the exact second-order term

    B_p=(1+i p)(p+i)(p+i-1)/2,

with a uniform O(y^(-4)) remainder and Re B_0=-1/2 at phase zero.
Outside a fixed small peak neighborhood the trigonometric deficit
cannot be erased by exp(p tau) for tau<=epsilon/p. Inside that
neighborhood the negative y^(-2) term persists. Consequently
positivity forces

    dist(tau,2 pi Z)^2+exp(-2 tau)<=C p tau,
    D_p(exp(tau))<=C p tau.

The p^2 phase-shift error is absorbed into p tau since tau>=1.
On the nth peak this gives width C sqrt(p n), height C p n, and
exp(-4 pi n)<=C p n. If n_* is the first permissible index, then
n_*<=C log(1/p) and

    exp(-2 pi sigma n_*)<=C[p log(1/p)]^(sigma/2).

The exponentially weighted sum of the peak contributions is at most
C[p log(1/p)]^((sigma+3)/2). The remote tail tau>=epsilon/p is
exponentially small in 1/p. The finite y portion contributes nothing.

Conversely, a lattice peak with y comparable to K b^(-1/2), K fixed
large, lies at tau comparable to log(1/p). On a sufficiently narrow
fixed multiple of sqrt(b) around it, the growth exp(p tau)-1 has
size at least c b. The phase deficit has an arbitrarily small fixed
coefficient times b, the p sin(tau) term is o(b), and the y^(-2)
penalty is at most C b/K^2. This produces a positive height c b on
width c sqrt(b), with stable weight comparable to b^(sigma/2).
It proves the matching lower bound. Fixed lattice spacing prevents
any need to assert a single limiting leading coefficient.

The negative part converges by dominated convergence: use C y^2
near zero, a uniform bound near one, and C(1+y^(sigma/2)) at infinity.
The limiting negative mass is finite and strictly positive. This
verifies NVC8 and all load-bearing asymptotic orders in NVC5.

## 4. Actual cutoff profiles and essential forcing

For a_n=exp(-theta_p-2 pi n), r_n=a_n^2 and
v_n=a_n sqrt(1-a_n^2), the actual departure radius is exactly a_n.
After w=a_n y the two receiving radii converge to |1+y| and |1-y|.
The rescaled second derivatives are uniformly bounded near y=0;
away from zero, C(1+|y|^p) is an integrable tail majorant because
p<sigma. The fixed complete cutoffs tend to one at every fixed
receiver. Thus the asserted full positive and negative curvature
limits follow by dominated convergence.

The transport at x=0 vanishes despite the nonzero incoming velocity.
If Lambda P_*<lambda N_*, the maximal allowed generator is strictly
negative with size a_n^(p-sigma). Both that extremal integral and
the transport are continuous for each fixed smooth profile, so the
strict forcing lower bound persists on an open neighborhood. It
therefore controls the essential source norm, not merely its value
at an isolated point. This proves the necessary contrast bound for
arbitrary admissible realizing rows in d=1.

Inverting p log(1/p) gives p asymptotic to
a K^(-1/a)/log K for a=(sigma+3)/2, as stated. Necessity and sufficiency
agree up to fixed constants for this template when lambda is fixed.
The d=1 necessity has not been extended to higher dimensions.

## 5. Independent check of the TCA companion

The radial substitution y=sqrt(exp(2 tau)-1) gives its exact weight
W_sigma. At every positive peak tau_n=2 pi n,

    H_p(tau_n+sqrt(p)u)/p -> tau_n-u^2/2.

The area of this limiting positive parabola is
(4 sqrt(2)/3)tau_n^(3/2). The uniform peak width and height estimates
give the stated summable bound C p^(3/2)n^(3/2)exp(-sigma pi n),
so the positive leading constant follows by dominated convergence
over peaks. The negative mass has the claimed integrable near-zero
quadratic bound and exponential tail. Thus the exact leading ratio
in TCA5--TCA6 is justified.

The beta-integral expression also checks directly: integrate
[(1+y^2)^(z/2)-1]y^(-1-sigma) by parts, then set r=y^2. This yields

    z/(2 sigma) Gamma(1-sigma/2) Gamma((sigma-z)/2)
                                         /Gamma(1-z/2),

with vanishing boundaries under 0<sigma<2 and Re z<sigma. The real-part
identities in TCA11 use Re(1+i p)=1 and are correct. The cutoff transfer
and essential-forcing argument are the same dominated-tail and
continuity arguments verified above. I did not rerun the optional
floating-point diagnostic; it is not a premise of either proof.

## 6. Precise remaining scope

The sharp contrast order belongs to the specified radial power template,
in d=1 for necessity. It still diverges as p tends to zero. Neither this
audit nor either source defeats every positive exponent at one fixed
structural tuple, and neither proves the unrestricted positive-exponent
estimate. These quantifier limitations are correctly stated in NVC.
