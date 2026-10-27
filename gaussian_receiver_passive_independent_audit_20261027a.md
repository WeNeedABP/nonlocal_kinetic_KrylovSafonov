# Reconstruction of the Gaussian-receiver future-position budget

Date: 2026-10-27. Reviewer: `/root/actual_evolution`.
Candidate: `gaussian_receiver_future_position_passive_budget_20261027a.md`
(GFP), frozen Git blob `0b35293abe93a5a3a8a006d522ce33cc01f6f345`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate agent reconstruction. The author
communicated the proposed product-observation estimate before this review; the
reviewer supplied the warning about an artificial Gaussian-copy entropy charge.
The joint Gaussian Hessian argument and parameter exponents were reconstructed
from the written source. This is not formal verification.

VERDICT: **NO_GAP_FOUND within GFP's frozen product-prior scope.** No extension
to an actual evolved nonproduct law, or to the unrestricted target, is certified.

## GRA1. Gaussian differentiation with the actual joint label

After division by h the observation is Q+V, where
`Q=X/h+S_h` and the pair `(Q,F(X))` is independent of
`V~N(0,tau I)`. Differentiating the Gaussian convolution quotient gives the
stated gradient and Hessian identities. The bounded residual F-m, Gaussian
score moments, and conditional Jensen give gradient L4(p) and Hessian L2(p)
norms of orders tau^(-1/2) and tau^(-1), respectively.

For `psi_F=2F m-m^2`, the Hessian is
`2(F-m)D^2m-2 grad m tensor grad m`. Therefore its L2 norm under the JOINT
unshifted experiment is at most C/tau. To shift the output by j while retaining
its true label, change only V in the joint integral. Its Gaussian likelihood
ratio has L2 norm `exp(|j|^2/(2tau))`. This yields GFP3.3 by Cauchy--Schwarz.
No posterior density ratio under an arbitrary prior was asserted.

The state-dependent current is even conditional on (X,V). Centering its
second difference and only then replacing its mark density by the fixed upper
envelope is legitimate. In particular the proof never treats the original
current as independent of the Gaussian receiving velocity. For
`|j|<=sqrt(tau)`, the segment second-difference formula bounds the average by
`C |j|^2/tau`; for larger j it is bounded. Integration against the full stable
mark envelope gives exactly `C tau^(-sigma/2)`, uniformly in h.

## GRA2. The coarse estimate uses two different likelihood roles correctly

The posterior m itself is computed by convolving the stable noise with the
independent Gaussian velocity and then averaging the compact spatial shift
X/h. Relative stable first and second derivative bounds persist under that
Gaussian convolution. Centering the numerator by E F and subtracting one
origin likelihood gives amplitude and gradient bounds

    C B sqrt(Var F)/(h r_h),
    C B sqrt(Var F)/(h r_h^2),       r_h=h^(1/sigma).

They apply once `B/(h r_h)` is structurally small. Splitting the physical
stable difference energy at r_h then gives
`D<=C B^2 Var(F) h^(-3-2/sigma)`.

By contrast, the paired-current identity is conditioned on the ORIGINAL
hidden variables (X,V), so its likelihood is the un-convolved stable density.
That density has bounded score C/r_h, and the pre-posterior residual averaged
over the full hidden experiment is at most Var(F). Thus its absolute paired
bound is `C[D+sqrt(Var(F) D/h)]`, as claimed. This distinction is necessary and
is present in the candidate. It leads to the integrable coarse estimate
`C B Var(F) h^(-2-1/sigma)`.

## GRA3. Full integration and scaling

With `h_B~B^(sigma/(1+sigma))`, the fine contribution is bounded by
`C tau^(-sigma/2) h_B = C R^(sigma/(1+sigma))`, where
`R=B/tau^((1+sigma)/2)`. Integrating the minimum of the fine constant and the
coarse power over the whole positive axis gives the second contribution
`C R^(sigma/(2sigma+1))`. For R<=1 this dominates the fine term. For R>=1,
the coarse integral starting at h_B is uniformly bounded, leaving the fine
power plus a constant. The displayed two regimes in GFP1.1 follow.

The powers are dimensionless under the exact kinetic scaling. All q and h
regions have been retained. The small-jump integral uses sigma<2 and the
large-jump integral uses sigma>0; no first stable moment enters.

## GRA4. Latent-label reduction and exact limitation

If I is independent of V conditional on X and the current law is a function
only of the actual state (X,V), its conditional law and the copied stable noise
do not reveal any additional I once X is fixed. Both the pre-posterior and the
linear color term can therefore replace I by `E[I|X]`; the quadratic posterior
term is then unchanged as well. A branch-dependent current at the same (X,V)
would invalidate this replacement, so the shared-kernel condition matters.

The Gaussian velocity is part of the FROZEN RECEIVING PRIOR. Arbitrary adaptive
subsequent evolution need not preserve it as independent observation noise.
Nor is the theorem an estimate for a general live phase color F(X,V) without
its explicitly required spatial reduction. Artificially adding a new Gaussian
velocity to every observation introduces a separate positive entropy charge
in the physical future-position balance. These are actual surviving interfaces,
not deductions supplied by this audit.
