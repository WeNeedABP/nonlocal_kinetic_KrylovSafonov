# Independent audit of the quantitative Osgood tube theorem

Date: 2026-10-30. Auditor: /root/fixed_cutoff.
Reviewed source: root_quantitative_osgood_hyperplane_tubes.md,
git blob d43e0ac87aa2b01ff3529dcd2cf30e3a50b2ce1d.
Verdict: NO_GAP_FOUND at the stated fixed-modulus, fixed-rate scope.

The complete QOG file was read and reconstructed. The prior complete
QCG audit is cutoff_audit_quantitative_critical_hyperplane_tubes.md,
80899efd14dfb8015cc9b82d5d08c91c8e093868. The OGE scale construction
6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1 was read in full earlier in
this run; its exact concavity and endpoint-integral hypotheses remain
inputs, rather than claims about arbitrary measurable hyperplanes.

## 1. Threshold, lattice and future budget

Continuity, positivity and monotonicity of R, together with R(0+)=0,
make h_epsilon positive for each admitted positive epsilon. The threshold
is attained and R(h)>=4epsilon above it. Moreover h_epsilon tends to
zero, so the integral J_epsilon diverges by the stipulated scale budget.
Flat portions of R cause no problem for this definition.

Writing l=log(h_0/h), the intervals [ju,(j+1)u) partition the nonnegative
line. Therefore integration of the finite shifted-lattice sum over
a in [0,u) equals the integral of qhat over [0,L_epsilon]. This is an
exact nonnegative Tonelli identity, not a Riemann approximation. A
deterministic offset with sum at least J_epsilon/u exists even when q
is nonmonotone. It may depend on the deterministic scale function and
epsilon, but not on a realized path or color.

The last retained trial is allowed to end below h_epsilon: only its
starting radius must exceed 4epsilon. The future maximal estimate uses
the length exp(-u)h_j, independently of whether that endpoint was also
retained as another trial.

The reset-to-trial ratio is Qh/q=Q R(h)^sigma. Monotonicity of R makes
the single small-h_0 condition uniform over every selected scale. The
conditional future-reset cost likewise satisfies

    Q exp(-u)h_j <= (c_1/4) q(h_j) exp(-u).

Together with q<=q_0, this gives the uniform future-bad bound D exp(-u).
The first-success events are disjoint and measurable at their own trial
endpoints. QCG's conditional summation thus remains valid without any
monotonicity of the trial intensities. The no-success bound is the
product of the conditional failures and is at most exp(-c J_epsilon/u).
Optimizing u=sqrt(c J_epsilon), once it exceeds log 4, proves QOG1.4.

## 2. Concave Osgood scales

For the non-Lipschitz case, OGE's natural relation
h=ell/[C_* omega(2ell)] produces a continuous increasing inverse near
zero. A flat interval of this ratio would force omega(2ell) to be
linear through the origin there; concavity would then force a finite
slope at zero, contrary to this case. The Lipschitz case is separately
covered by the displayed critical scales.

The natural radius is continuous, nondecreasing and tends to zero.
Taking its maximum with (h/q_0)^(1/sigma) preserves these properties.
Because omega(r)/r is nonincreasing, enlargement of R at fixed h can
only improve omega(2hR)/R. Thus clipping the trial intensity does not
spoil the geometric gap. The divergent integral of the clipped q is
exactly the OGE integral result, including the boundary term in its
change of variables. Restricting the upper observation scale does not
change divergence at zero.

## 3. Single logarithm and its endpoint

Set p=1+sigma, a=beta p and L=log(e/h). For

    R=A h^(1/sigma)L^(a/sigma),

the logarithm of 1/(2hR) is comparable to L once h is sufficiently
small after A has been fixed. The powers in the modulus-to-radius ratio
are

    L^(a/(sigma p)+beta-a/sigma)=L^0.

The remaining A factor is A^(-sigma/p). This verifies the asserted
fixed-A cancellation, without an unmentioned h-dependent constant.
The derivative of log R with respect to log h tends to 1/sigma, so R
is increasing on a sufficiently small interval.

At R(h_epsilon)=4epsilon,

    sigma log(1/epsilon)
       = log(1/h_epsilon)-a log L(h_epsilon)+O_A(1).

Thus L(h_epsilon) is comparable to log(1/epsilon). The exact integrals
of L^(-a) are L^(1-a)/(1-a) for a<1 and log L for a=1. They give the
claimed stretched powers of log(1/epsilon), and the square root of
loglog(1/epsilon) at the endpoint. Fixed lower-scale terms can be
absorbed for sufficiently small epsilon; their thresholds are correctly
allowed to depend on the fixed data.

## 4. Finite iterated logarithms

Let ell_m(L)=L log L ... log_(m-1)L for fixed m. Under the proposed
scales, write M=log(1/(2hR)). Then

    M=(p/sigma)L-(1/sigma)log ell_m(L)-log(2A),
    ell_m(M)/ell_m(L) -> p/sigma.

The first factor has the displayed limiting ratio; each higher
logarithmic factor has ratio one. Consequently the modulus-to-radius
ratio is bounded by a fixed multiple of
H A^(-sigma/p)[ell_m(M)/ell_m(L)]^(1/p). Choosing A and then a small
observation scale gives the required geometric margin. The derivative
of log ell_m(L) tends to zero, proving the stated monotonicity of R.

The integral identity

    integral dL/ell_m(L)=log_m L

has the correct index: m=1 gives log L. The threshold has
L(h_epsilon)/log(1/epsilon) tending to sigma, since log ell_m(L)=o(L).
Hence J_epsilon has the stated asymptotic size
log_(m+1)(1/epsilon), up to its fixed lower-scale contribution. This
verifies the iterated-log index and excludes an off-by-one rate claim.
There is no uniformity assertion as m tends to infinity.

## 5. Projected-integrability consequence and exact debt

The covariance argument uses the same conditional Chebyshev split and
full stopped PWI current as the independently checked QCG6. For a
uniform tube modulus F it yields

    mu{det C_v<kappa}
       <=F(kappa^(1/(4d)))+T kappa^(1/(2d)).

The PWI complementary-region estimate and kappa=|A_set|^(1/2) give
the asserted projected modulus for the explicit logarithmic families;
positive powers are smaller than these slowly decaying terms. For a
general Osgood scale function, the displayed F-based split remains the
precise quantitative assertion and still gives uniform integrability.

All these statements require a single admitted modulus uniformly for
the selected conditional normal/center fields. The theorem does not
derive such a modulus from PSH, normal-current bounds, or source
equivalence. It also does not provide a cutoff-uniform reset limit or
an unrestricted resolution of the research target.
