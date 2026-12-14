# Audit of the joint power Bregman and capped-copy frequency balance

Date: 23 November 2026 UTC. Reviewer: `/root/proof_frontier`.
Source: `../notes/potential_power_joint_bregman_and_capped_copy_frequency_balance.md`,
exact **9e6ca541c5405f4faa8a78d8ba0c87ffe84b59e1** (PJB37).
Verdict: **NO_GAP_FOUND in the exact finite identities and declared
quadratic periodic, bounded-normalized-cap calibration**.
No arbitrary-prior nonlinear or annealed RTO comparison is inferred.

The complete source was read, with RFL37 and its audited PNS/MPB
ancestry. I independently reconstructed the Bregman identities,
conditional Schur ratio, full stable Fourier coefficients, and
literal capped variance integral. I authored CME/CFM and related
central-receiver calculations in this run; that collaboration is
disclosed.

## 1. Variational loss and joint convexity

The minimizing equation for v is
v^(k+alpha-1)=x+e, since (1-p)alpha=p(k-1). It gives the stated
v_*=(x+e)^((1-p)/(k-1)) and the exact minimum (x+e)^p-e^p.
The intrinsic lower range in B3 follows from e=exp(-L_0/p).
This range does not uniformly bound ratios raised to the power k.

The term u^k v^(1-k) is the convex perspective of u^k; both
additional powers of v in h_e are convex for alpha>=1 and k>1.
Direct expansion of the finite perspective Bregman proves
p v' B_k(u'/v',u/v) exactly. Thus B4 includes every finite
receiver, with no infinitesimal or mean-preserving assumption.

## 2. The physical and copy identities use different receivers

At a constant physical row, translating the incoming output
restores the SAME Gaussian K(y-z). Subtracting the source-linear
height term leaves the displayed joint loss increment. The further
decision-linear term integrates to zero because its coefficient
has zero conditional mean under the ORIGINAL output posterior.
This proves B5 with its original height-source coefficient kept
separate. Source-dependent q would invalidate that Euler
cancellation and is correctly excluded from this isolated floor.

For the finite copy, write K_s=K*G_s and evaluate the NEW optimal
decision at y+h. The same OLD conditional Euler equation kills
its linear decision increment. The remaining Bregman has u frozen
and exactly equals the difference of optimized values, proving B6.
This accounts for the complete receiving decision once; it is not
a frozen-Euler bound and is not B5 with a changed height receiver.

## 3. The Schur ratio really is conditional

For e=0 and x=E_(pi_y)u^k, the optimizer obeys
x=v^(k+alpha-1). Therefore

    ell_bar''=p(k-1)[k+alpha-1]v^(alpha-2),
    h_0''=p(k-1)(alpha-1)v^(alpha-2).

Their ratio is (alpha-1)/(k+alpha-1)=(c-1)/(k-1), as B7
states. It is not the ratio at an individual source u before
conditioning. The preserved earlier version is explicitly
identified, and the current source has the correct scope.

The negative-order mean in B8 is an infimum of linear functions
of its two coefficients, so its concavity and the SAME-Gaussian
Jensen direction in B9 are correct. The hidden-output dependence
of a hypothetically refitted receiver is precisely what that
nonnegative gap measures. No actual receiver is refitted.

## 4. Whole physical quadratic coefficient

Expand u^k to second order for u=u_*+epsilon cos(xi.z), then
expand (a+e)^p. Gaussian convolution attenuates the first cosine
by exp(-t/2), and its mean square is one-half. The result is
epsilon^2[A-B exp(-t)]/4, while the unobserved coefficient is
epsilon^2(A-B)/4. Thus B10--B11 are exact second variations.

For the joint Hessian, the conditional optimal decision variation
is minus the mixed derivative divided by the decision curvature.
Its Gaussian correlation with the physical cosine contributes
another exp(-t/2). The cross term and its decision-square completion
therefore subtract B exp(-t) from A. Full stable integration gives
a_0 epsilon^2[A-B exp(-t)]|L^Txi|^sigma/2, proving B12.
This independently checks both the coefficient one-half and the
conditional-variance term B(1-exp(-t)). Dropping that term would
lose the claimed fractional-power balance.

Smooth periodicity supplies a common quadratic mark majorant at
zero and a bounded full tail at each fixed p,e,epsilon regime.
The calibration does not construct a native source history;
the optional instantaneous source assignment is only a coefficient
check, as the source states.

## 5. Literal cap and the p^(sigma/2) balance

Layer cake gives, including the capped tail atom,

    int[1-exp(-2(a wedge B_cap)q)]nu_beta(da)
       =(2q)^beta/Gamma(1-beta)
                         int_0^(2B_cap q)e^(-v)v^(-beta)dv.

This is B13 with q=|L^Txi|^2. Its small-argument behavior is
x^(1-beta), not a linear function of x. Substitution into the
second variation proves B14 with the stated factor 2^beta/4.
Differentiated small-variance control is needed for passage
through the singular variance measure and is explicitly retained.

The norm inequality q<=kappa^2 t proves the use of B15.
Algebra gives G/B=(c-1)/[k(1-p)]+(k-1)e/[k(1-p)u_*^k].
For c>1 the first term is rho_p comparable to p. At t<=1,
the relevant quotient is bounded below by a constant times
A_cap^(beta-1)(rho_p+t)t^(beta-1). Its minimum occurs at
t=(1-beta)rho_p/beta and is a constant times rho_p^beta.
For t>=1 the quotient is bounded below by a positive constant.
These are precisely B17 and B18, including their dependence on
the normalized cap and the distinction c>1 versus c=1.

When the normalized cap is fixed and nonzero, e=0 and t of order
p give the matching p^beta scale. The stated intrinsic-floor
version follows when e/u_*^k is exponentially small in 1/p.

## 6. Unproved transfer is explicit

This is a substantive finite-mark identity plus an exact quadratic
all-mark calibration. It is not a nonlinear comparison for arbitrary
actual priors. RTO has a random, unbounded normalized cap ratio;
one cannot move it past the observer-dependent decision loss
without an additional argument. The rough residual row and original
source reserves also remain. The source makes all these restrictions
explicit. No correction requested.
