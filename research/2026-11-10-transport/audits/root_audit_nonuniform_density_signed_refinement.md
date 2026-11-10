# Independent audit: signed current with a nonuniform common density

Date: 2026-11-10 UTC. Auditor: /root.
Source: notes/nonuniform_density_signed_current_refinement_obstruction.md,
version 2, exact blob 0f7147e2882bfee47f10c80b645d672b03ada6af.
Verdict: **NO_GAP_FOUND in the frozen-prior diagnostic scope.**

Version 1 dde1a17c0fbe7fcbe4cc45c12f6ccfe4045837e1 was read in full.
The real-line extension in version 2 was then read and reconstructed.
This audit does not claim an actual positive-age kinetic construction,
a native current bound, or a target counterexample.

## 1. The row, noise and true binary approximation

At the specified frozen velocity V=0 the natural Student ratio is
g(w)/g(0)=ell(w). Thus the original common row q=q_0+Delta I(X)
has precisely Q=q ell as its transformed row at that prior. It is
increment-even and stays in the one fixed coefficient interval.
The TBC noise has the displayed positive Fourier multipliers and,
between any two positive ages, an independent additive increment.
Refinement is therefore a common convolution comparison, even
though tau is not a homogeneous semigroup parameter.

The finite Fourier function psi in SFR4 satisfies
\[
\psi*k_\tau=-\cos x-\tfrac B2-\tfrac B2\cos2x
 =-(1+B\cos x)\cos x.
\]
Since rho>=1-b>0, f=psi/rho is bounded, and
p_epsilon=1/2+epsilon f lies in [1/4,3/4] for small epsilon.
The cell construction approximates its colored measures after
each fixed positive copy, including two derivatives. It leaves
the total density rho*k_t exact. The actual tag is the literal
binary cell function, not the fractional duty cycle.

Because q is defined from that SAME deterministic tag on X, its
conditional color rates are exactly q_0 and q_1. There is no
replacement of the current prior or of a posterior.

## 2. Independent reconstruction of the full signed formula

For the ideal coarse posterior u=1/2-epsilon cos x, set z=cos(tau w).
Then
\[
U=\tfrac14-\epsilon^2\cos^2x,\quad
d_w=\epsilon\cos x(1-z),
\]
and
\[
E_w=\epsilon^2[
 \cos^2x(1-z)^2+\sin^2x(1-z^2)].
\]
Under normalized Haar and P=1+B cos x, the covariance contribution
is
\[
\Delta B\epsilon(1-z)/4
 -3\Delta B\epsilon^3(1-z)/4.
\]
The constant part of the retained negative square is
-(qbar-A_0)epsilon^2(1-z). Its cubic part is
\[
\Delta B\epsilon^3[
 3(1-z)^2+(1-z^2)]/8.
\]
Combining the two cubic contributions gives exactly
-Delta B epsilon^3(1-z^2)/4. This verifies SFR9 and hence
\[
{\cal J}_*
 =\frac{\Delta B}{4}\kappa(\tau)\epsilon
  -(qbar-A_0)\kappa(\tau)\epsilon^2
  -\frac{\Delta B}{8}\kappa(2\tau)\epsilon^3 .
\]
The symbol is positive and finite. All marks and the actual
reference subtraction have been retained.

The true posterior's C2 error O(epsilon^3) changes the paired
integrand by an integrable O(epsilon^3)min(|w|^2,1) majorant
at the fixed age. In particular the small-mark linear terms
are paired before the stable integral, including at sigma>=1.
Thus the full signed current is positive of order epsilon.

At either copy age, u=1/2+epsilon g+O_C2(epsilon^3) gives
\[
R=\tfrac14-\epsilon^2\int Pg^2+O(\epsilon^4).
\]
This identity does not require a fair tag prior. Data processing
under the independent extra convolution supplies nonnegativity
of the risk drop; the expansion bounds it by C epsilon^2.
Therefore no fixed linear refinement bound can pay the positive
order-epsilon full signed current.

## 3. The real-line extension does not lose uniform moments

The circle argument alone would need an additional step for
unwrapped real observations. Version 2 supplies that step.

For the normalized restriction rho_N to a long integer-period
interval, both P_N and its first two derivatives, after multiplication
by the interval length, approach the periodic densities in its
interior. The same holds for the numerator defining g_N. This
follows from the integrable tails of the TBC kernel derivatives.
Relative scores give uniform bounds for g_N and its first two
derivatives, independent of the number of periods.

Choose an interior boundary margin R_N tending to infinity but
o(N). The complementary output mass tends to zero by the boundary
fraction and the noise-tail probability. At fixed finite receiving
marks, the translated interior points remain interior after a
harmless enlargement of the margin. The uniform paired current
majorant is C min(|w|^2,1)ell(w)nu(dw), integrable over all marks.
Truncating marks, passing the bulk limit, then removing that
truncation proves convergence of the linear current coefficient
to its strictly positive circle value.

One finite interval is then fixed BEFORE epsilon decreases.
Consequently this realization has one common compact support and
fixed bounds on all spatial moments; an increasing-support
sequence is not hidden in the final obstruction.

For the final literal binary tag, each small cell has exactly
zero rho-weighted discrepancy. Subtracting a kernel derivative
at a cell endpoint and using the relative derivatives through
order three bounds the jth derivative of the copied discrepancy
by C eta P_N, for j<=2, at EVERY real output. Relative scores
also bound derivatives of P_N. The quotient rule therefore gives
a global posterior C2 error O(eta), including the far output tails.
The finite-order relative derivative extension is justified by
TBC's same kernel decomposition; its proof explicitly permits
all fixed derivative orders on positive strips.

Choosing eta small after epsilon reproduces the current and risk
orders on the real line. The two positive copy ages, interval,
coefficient bounds, and moments are fixed in the final sequence.
This verifies SFR18 in its stated real-line scope.

## 4. Interpretation and boundary of the result

The leading signed contribution is the interaction
\[
(\Delta\epsilon/2)\int P\,{\cal L}_{\tau,\ell}g
 =\Delta B\kappa(\tau)\epsilon/4.
\]
It vanishes for the flat density in PFR and is positive here.
Thus merely retaining the signed current does not make a generic
linear copy-refinement payment valid. A prospective potential
must account for this density interaction or use additional
compatibility with the actual evolution.

The frozen V=0 prior is not a positive-age BSC mixture, and no
native classical profile is propagated through a structural
physical horizon. These absences are decisive. SFR does not
disprove the target, BSC's whole-source payment, or a genuinely
time-integrated native comparison.

Exact sources used: SFR versions 1 and 2 above; TBC
f23d3bc7796fb18dc49b423d1a43ad40fd456cfc; DOP
998d6c31f1610640cf7a01d08b6c8466d52ad052; PFR
89f3d23a049dfb2c843332b83a90841ddaf5787f and root audit
0518127fa785d2ce987f9ccfc984d47362001b52.

Written through the functioning GitHub connector while the local
executor remains unavailable. No local execution is claimed.
