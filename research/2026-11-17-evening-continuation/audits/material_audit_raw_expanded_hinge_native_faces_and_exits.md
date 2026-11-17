# Independent audit of raw expanded hinge losses

Date: 2026-11-17 UTC. Reviewer: `/root/material_time`.
Source: **RHI28**, version 1,
`../notes/receiving_raw_expanded_hinge_native_drift_and_true_exits.md`,
blob `7b8cb6108da54d0dbe763823c233e2c02f381f58`.
Verdict: **NO_GAP_FOUND in the native drift, raw faces, exact gray sink
and true receiving estimates. The shifted cross current remains open.**

I read the entire source and reconstructed its assertions against the
complete CPB, AHB, BIR28 and ZGR28 sources. The actual selected fold row,
the raw receiving label and the fixed-alpha classical limit are essential.

## 1. The strengthened fold reserve and tail plateau comparison

CPB's finite-annulus inequality gives

    b_H<=-lambda A_H/4-lambda int R/2+e.

Using A_W<=A_H+int R yields exactly RHI1, with both coefficients
lambda/4. This step is valid on the same actual fold law and does not
hold merely by choosing an arbitrary row in its allowed interval.

For a in [-eta,delta+eta], both endpoints a and a+1-delta lie on opposite
sides of 1/2 under d_*=delta+eta<1/4. Direct substitution into l_a+H
gives all three pieces in RHI3. At a lower tail sender w<=a, the fold
remainder at a receiver w' is zero for w'<=1/2 and is 2w'-1 otherwise.
The function G_a cannot fall below a when a<=delta/2. If a>delta/2,
such a decrease requires w'>1-a. Its size is at most 2a-delta, hence
at most delta+2eta; the fold remainder is then at least 1-2d_*.
The upper-tail statement follows by w->1-w, a->delta-a, which preserves
the same decision range.

Pairing the two original marks identifies the sum of their one-sided
fold remainders with R_w. The factor 1/2 in the generator gives exactly
q_max(delta+2eta)/[2(1-2d_*)]. Condition RHI5 leaves lambda/8 of the
fold remainder and lambda/4 of A_W, proving RHI6. At a strict central
sender the loss and its material derivative vanish, and every actual
arrival loss is nonnegative.

At kink values the conclusions have the declared convex/Tanaka meaning.
Convolution in the scalar label is an average of l_(a+u) with the same
interval length, so enlarging the decision range by the mollifier radius
justifies the regularized lower bound. The smoothing scale is removed
at fixed alpha. Nonnegative convex remainders are retained, not treated
as an unbounded signed error. Thus RHI7 has only the inherited
h_j+O(alpha^2) negative error; no O(alpha) positivity barrier is used.

## 2. Expanded decisions give the stated raw fine face

On R_kin<=L^M, AHB's actual alpha(1+log R)R^alpha bound is
O_M(alpha log L). Its logarithm is retained, and L^(M alpha) is bounded
for small alpha. Thus the proposed eta is sufficient after the
fixed-alpha classical approximation limit.

For any set of label values in [-eta,1+eta] of diameter at most 1-delta,
the possible left endpoints form
[max W-(1-delta),min W]. This interval intersects [-eta,delta+eta]:
its right endpoint is at least -eta and its left endpoint is at most
delta+eta. The Gaussian sharp-modulus estimate therefore supplies one
admissible decision containing all good raw labels.

For every real w, both hinges cannot be simultaneously positive. A
direct check on w<0, w in [0,1] and w>1 proves
l_a(w)<=delta+eta+dist(w,[0,1]). The native beta moment and AHB bound
then give the RHI10 tail rate: first absorb the logarithm and R^alpha
into R^(beta/2), then spend the remaining beta/2 on R>L^M. The bad
Gaussian-noise event factors against the actual latent label moment
because the observation noise is independent. No conditional posterior
tail probability is assumed. Dividing by delta~alpha log L, integrating
the bad weighted loss, and applying Holder against rho proves RHI11.
The true-box term vanishes at fixed alpha because M_j grows like R_j^alpha
while the actual exit probability decays like R_j^(-beta).

At the coarse face, for a bit the loss is (a)_+ for zero and
(delta-a)_+ for one. Expanding the decision range cannot improve on
delta min(P_0,P_1). The uniform label Lipschitz constant is 1 before
division by delta, so the raw near-bit error gives the stated powered
coarse error. The common original cores are unchanged.

## 3. Deterministic output padding and literal gray sinks

Every candidate loss vanishes on the common interval
[d_*,1-d_*]. Deleting a true receiver there leaves every Q_a and their
minimum unchanged, including at an atom or at B=0. The deterministic
epsilon rho term also stays unchanged. This proves a literal zero
debit; it does not multiply an infinite derivative by zero.

The coefficient beta is bounded by p epsilon^(p-1), since the factors
rho^(1-p) and (epsilon rho)^(p-1) cancel. For RAW labels the full
population derivative beta L_a(W) need not have a uniform pointwise
bound; the source correctly prices it through the actual weighted loss
moment instead. At each fixed classical stage W_j is bounded, so the
finite-floor/full-mark pairings are legal. Their uniform estimates use
the separately stated native raw moments.

The negative same-output drift costs at most RHI14. For
epsilon=L^(-B_pad) this is a fixed power of L times alpha/log L after
j->infinity, and hence tends to zero. The epsilon^p baseline is kept
at the fine face. An optional decision penalty must be a declared fixed
output term, and its derivative/affine contribution must stay in the
regularized functional; the note says this explicitly. A sufficiently
small compact hinge smoothing preserves the interior gray margin.

## 4. True stopping, opposite overshoots and time atoms

The threshold g=2d_* is fixed independently of the Gaussian horizon.
Before its first raw own-error exit, an I=0 path has W<g, and an I=1
path has W>1-g. Continuous exits are in the zero-loss middle interval.
An I=0 jump exit outside it must have actual W_receiver>1-d_*, so its
actual clipped-label jump is at least 1-g-d_*>=1/2; the reflected case
is identical. Therefore the CPB clipped bracket bounds the probability
of such a first opposite exit by C alpha+o_j(1). The original initial
near-bit error pays initial opposite exits. There is at most one
declared first exit per path.

RHI9 and Cauchy--Schwarz with the ACTUAL maximal raw overshoot give

    E[sup_a L_a(W_receiver);opposite exit]
      <=C alpha+(E O_*^2)^(1/2)P(opposite exit)^(1/2)/delta
      <=C[alpha+alpha^(3/2)/delta]+o_j(1).

This uses the O(alpha^2) second overshoot moment; replacing it by a
first moment would not give the claimed improvement. A padded secant
between the pre- and post-removal measures is bounded by
p epsilon^(p-1) times that true weighted loss. One may bound the
minimum-risk difference by the supremum of the removed linear losses,
then integrate their Gaussian kernels. Thus the estimate holds for
arbitrary actual phase receivers and time atoms, not only for densities.
It is linear in the removal measure and does not use the invalid
cohort mass-power aggregation excluded by RAC28.

The full box receiver term is retained with its M_j bound and vanishes
in the required fixed-alpha order. A simultaneous exit is counted only
once. Because the same receiver measure is used for every horizon,
Tonelli and gamma<1 give the displayed finite horizon-averaged weight.

## 5. Exact commutator scope

For each fixed active decision a_y, apply the generator product rule
to L_(a_y)(W(z))g_C(y-z). This gives precisely the frozen-label current,
the same-output native drift and RHI17. No derivative of the optimizing
a_y enters the first variation at that output. The cross product of
the two first differences remains: pairing an even row does not remove
their odd-times-odd component.

The source makes no claim that RHI6 controls that product. At a central
sender it is valid to retain the entire nonnegative arriving loss
together, as the note recommends. At tail senders a further signed
estimate is still required. No conclusion about its sign or about the
complete target follows from this audit.

## Conclusion

RHI28 supplies a favorable uniform raw-hinge drift with only the
original O(alpha^2) error, a polynomial-log raw fine face, and paid true
gray/overshoot/box receivers under deterministic output padding. In
combination with PKC28 it reduces this route to the explicitly written
same-law shifted live commutator. That reduction is supported; the
remaining commutator is not resolved here.
