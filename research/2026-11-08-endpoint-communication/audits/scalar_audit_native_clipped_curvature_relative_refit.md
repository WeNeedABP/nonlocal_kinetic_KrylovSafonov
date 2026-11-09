# Independent audit: native clipped curvature and relative birth refit

Date: 2026-11-09 UTC. Reviewer: `/root/scalar_endpoint`.
Candidate: `../notes/native_clipped_curvature_and_relative_birth_refit.md`,
frozen blob `6f50d7b5b3974bedba713b407994f87787f7adf0`.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

The reviewer did not derive or write this candidate. I read its complete
frozen text and reconstructed the convexity, source-action, and projection
identities. I also checked the relevant native clock and clipped-bracket
statements in FPR and FSA. The source information premise is UBG's
ordinary-prior birth-gap theorem, rather than the weaker conditional-clock
version alone. I had independently read UBG's complete proof before
reviewing CBRF; its separate independent audit remains the authoritative
review of that input.

## 1. The clipping estimate uses the paid convex clocks

For p0(u)=u^- and p1(u)=(u-1)^+, the representation
F=U+p0(U)-p1(U) has the stated signs. Convex Tanaka applied to the
actual raw semimartingale gives a nonnegative convexity clock for
each p_j. One can use the predictable compensator of the jump
remainder, absorbing its compensated part into the martingale;
the continuous local-time contribution remains in the same
nonnegative clock.

After localization, expectation of the martingale is zero. The
initial p_j(U_0) is nonnegative and can be dropped in the upper
bound, while |p_j'|<=1. Thus

    E C_j(T) <= E p_j(U_T)+E TV(B) <= C D.

The terminal overshoot and raw variation required here are native
FPR/FSA inputs. They are not inferred just from the pointwise bound
0<=F<=1.

For every actual velocity increment, the convex jump remainder is
R_j(U,U+w)>=0. Even pairing of the actual row lower bound a nu
pays a/2 times the sum of the +w and -w remainders. The continuous
local time, if present, is additional and favorable. Pointwise,

    delta2 F=(1+p0'(U)-p1'(U))delta2 U+R0,pair-R1,pair.

Consistent subderivatives at the two distinct corners make the
coefficient lie in [0,1]. Taking absolute values and integrating
therefore proves the full, not truncated, clipped-curvature bound.
All tail contributions are retained as nonnegative integrable
terms. This is a correct passage from the raw absolute curvature
budget to the clipped one.

## 2. The even source action has the correct factor and sign

Write Delta F=F(z+w)-F(z). For each immutable tag i,

    (i-F(z+w))^2-(i-F(z))^2
           =2(F(z)-i)Delta F+(Delta F)^2.

Conditioning i on the ordinary incoming phase gives F-b. Since h
is even, twice the integral of Delta F equals the integral of
delta2 F. Consequently CBRF8 has exactly its displayed factor:

    A_h=int mu h (Delta F)^2
             +int mu (F-b) int h delta2 F.

In particular there is no missing factor two in the second term.
The first term is bounded by c_h/a times the actual full clipped
jump energy. The second is bounded in absolute value using
|F-b|<=1 and h<=c_h nu. Integrating both terms gives CBRF9.
This avoids an absolute first-difference integral, which would
not be justified by the stated budget at all orders.

The actual clipped semimartingale's finite-variation part is
continuous in the FPR/FSA construction. Thus its phase-jump
increments are included in the paid martingale bracket. Any
continuous martingale bracket is retained as an additional
nonnegative contribution. No source jump is lost or counted with
the wrong law.

## 3. The relative refit follows from projection on the two own measures

For the incoming tagged pair and the genuine birth pair, conditional
least squares separately gives

    Err_in(F)=r(mu)+Q_in,
    Err_birth(F)=r(mu G)+Q_birth.

The source action is f times the difference of these two errors.
Hence

    f(Q_birth-Q_in)=A_h-f D_G(mu).

The ordinary-prior UBG bound pays the integral of the nonnegative
second term. Taking an absolute value and using CBRF9 proves
CBRF12. This requires no comparison of the separate refit
baselines with the total source clock.

Both posterior versions are used only on their own incoming or
birth measure. In particular the argument does not evaluate b
on mu G. Bounded weights, including any fixed regularized
denominator bounded below by eta, cost only their supremum.
For several deterministic channels, summing absolute source
actions is legitimate because their summed densities are bounded
by c_h nu, and UBG pays the sum of their birth gaps.

## 4. Terminal and research scope

Every calculation is first valid on strict prefixes with finite
source rate. The absolute nonnegative bounds pass to the genuine
terminal by domination or monotone limits. There is no terminal
likelihood or hidden uniform-integrability assumption.

The proved estimate concerns the *difference* between the two
native-field refits. It supplies neither separate integrability
of f Q_in and f Q_birth nor the receiving refit to an incoming
posterior trace. It also supplies no kinetic-copy, spatial, or
different-time transfer. These limitations are correctly retained
in the candidate. No amendment is requested.

