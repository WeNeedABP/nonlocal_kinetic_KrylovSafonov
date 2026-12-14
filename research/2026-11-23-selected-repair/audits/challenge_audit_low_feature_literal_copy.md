# Audit of low-feature localization of the literal covariance copy

Date: 23 November 2026 UTC. Reviewer: `/root/proof_frontier`.
Source: `../notes/repair_low_feature_literal_copy_localization.md`,
exact **a2e3c5c89d39451b0cd822ef9924c5cdfd30816e** (LCP37).
Verdict: **NO_GAP_FOUND in the declared same-prior Fisher-path
decomposition and full capped-copy error bound**.

The complete source was read. I independently checked the heat
derivative, both differently weighted own-noise bounds, and the
rank-update integration of the literal cap. The result does not
pay the remaining high-feature copy. I have contributed related
Gaussian current and native endpoint calculations in this run;
that common context is disclosed.

## 1. The optimized value and the exact low/high split

For Gamma_s=Gamma+2sLL^T the heat generator is L L^T:Hess,
so differentiating the geometric perspective and integrating by
parts gives exactly p(1-p) times its relative score square, with
no extra factor one-half. The linear subtraction has zero copy.
Thus C2 concerns the optimized receiving value, including its
full change of decision; it is not an old-Euler upper estimate.

For the intrinsic slot, its posterior numerator equals the
colored numerator plus e times the base numerator. Subtracting
the base mean therefore cancels that floor EXACTLY. This proves
C4, with both vectors evaluated at the same output, covariance,
source measure, and original cap fields. The cutoff is on a
source field held fixed during the covariance path.

The Cauchy step C5 uses a posterior subweight between zero and
one. Its omitted mass factor is at most one, so the displayed
inequality has the correct direction even for a rare colored slot.

## 2. Both Gaussian noise weights are correct

On u<=theta,

    u^k<=theta^(kp)u^(k(1-p)).

Holder with exponents 1-p and p gives the numerator bound
theta^(kp) a_i^(1-p) B_lambda^p. Multiplying by the literal
P^(1-p) a_ie^(p-1) cancels the colored mass in the favorable
direction because a_ie>=a_i. Since P<=P_0, Gaussian integration
proves C6. Exp(lambda p|xi|^2) supplies the square moment with
factor 1/p. The version without that exponential proves C7.

The base-noise mean must use the different weight
P^(1-p)P_0^p. Jensen under Q_b first bounds its exponential by
the posterior exponential of its OWN noise. Conditional Holder
then gives

    E_(Q_b)e^(lambda(1-p)|xi|^2)
                             <=P^(-(1-p)) B_lambda^(1-p).

Multiplication by the displayed weight cancels P, leaving
P_0^p B_lambda^(1-p). This proves C8 and its moment factor
1/(1-p). No unweighted posterior-noise bound is substituted.

Combining the two moments with p(1-p) yields C9, uniformly in
p,e,k,theta and source rarity. The e-floor only decreases the
relevant negative-power colored weight. Taking theta=1 also
provides the full Fisher-path integrability. Standard positive
Gaussian approximation and spatial cutoffs justify the heat
identity for finite measures; the same conditional estimates,
with a source-tail indicator, control cutoff tails at each fixed
p. No finite first source-position moment is required.

## 3. Whole capped mark integration

Young's vector inequality gives C11 with coefficient 1+epsilon
on the precise high vector. All resulting terms are nonnegative,
so Fubini through every variance mark is legitimate. The tail
above the cap is included before any upper estimate is taken.

Put M_L=L^T Gamma^(-1)L. The matrix update gives

    L^T Gamma_s^(-1)L=M_L(I+2sM_L)^(-1).

Since x/(1+2sx) is increasing for x>=0, its largest eigenvalue
is exactly kappa_0^2/(1+2s kappa_0^2), proving the scalar
identity used in C13. Integrating in s gives one-half log,
and then the beta-stable variance integral scales as
kappa_0^(2beta). It is finite at both endpoints for 0<beta<1.
The capped version is smaller and retains the actual cap atom.

For the exact scaled-cap observer, c_obs=p^beta c_* and
E kappa_0^sigma<=C/(p^beta tau). This proves C14's absolute
low-vector error. No association is applied to the high Fisher
quantity, whose covariance dependence need not be monotone.

## 4. Scope

The high quantity is the actual posterior path integral at EVERY
receiving covariance Gamma_s. It is neither the copy of a
high-only refitted functional nor a quantity at Gamma_0 alone.
The claim is an upper bound on the whole optimized copy with
an exponentially small low-feature remainder. It supplies no
physical reserve, no complete current, and no native closure.
Those distinctions are explicit. No correction requested.
