# Scoped audit: source-start residual bracket and drift

Date: 2026-11-10 UTC. Reviewer: /root.

CANDIDATE_VERSION: notes/source_start_residual_small_time_bracket_and_drift_moments.md, Git blob c44860608dfb7f2ea970a4f48432859ea3b15ba7.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

Root proposed the short-leg strategy after FGT; the author's complete
implementation has been independently reconstructed here. This is
written review, not formal verification.

## Law and hypotheses

The full note was read. It uses the audited FGT version
fae39520f1f63fe17a4e092914784ccfa9e8b9be and requires the fixed exponent
M>max(d+2,4). The starting velocity is averaged over the genuine reset
receiver r_g, independently of the starting position and time. Uniformity
in a specified starting velocity is neither proved nor needed.

Removing the conservative reset a_*(P_g-Id) gives the stated nonnegative
residual kernel. The killed full transition before this marked event
has deterministic survival e^(-a_* ell). Thus multiplication by
e^(a_* ell) yields a consistent conservative residual family, and
RLB9 has the correct orientation. The same identity holds at bounded
stopping ages by the killed multiplicative functional.

At product start, the original h(V_0) denominator cancels. Retaining
the endpoint g(V_tau) proves the stopping moment estimate RLB12.
Discarding only that bounded endpoint factor proves path domination
RLB11. Neither statement relies on independence of the residual
motion from its phase or on an original fourth moment.

## Short-time interpolation

For the original even law, marks larger than z/2 cost at most
C ell z^(-sigma). Before the first such mark, the smaller centered
velocity martingale has bracket at most C ell z^(2-sigma);
annular drift vanishes by original evenness. The maximal inequality
therefore proves RLB13, uniformly in the starting phase.
Domination transfers the event bound to the non-even residual law.

For Z=|V_ell-V_0|, the changed-law fourth moment is bounded. On z<=1,
the tail is bounded by min(1,C ell z^(-2)); on z>=1, it is bounded
by min(C ell,C z^(-4)). Layer-cake integration at exponent 4/3
gives C ell^(2/3) on both regions. This coarser universal estimate
correctly avoids a special logarithmic case at sigma=4/3.
Holder with exponents 4/3 and 4 then gives

    E |(1+|V_ell|^2)-(1+|V_0|^2)| <= C sqrt(ell).

The full quadratic jump bracket is not used in this interpolation,
so the argument is not circular.

## Lyapunov localization and Fatou direction

FGT gives A^g Phi <= C-c <v>^(M-d-sigma+2) and
a2 <= C <v>^(M-d-sigma+2), with Phi=1+|v|^2.
Subtracting the reset adds a_* Phi minus a fixed constant.
The power M-d-sigma+2 exceeds 2, so that added term is absorbed.
Consequently R Phi <= C-c a2, retaining the full transformed a2
as an upper control for the smaller residual bracket.

At exit from a velocity ball, the true overshoot has an integrable
second moment; the independent stopping fourth-moment bound also
ensures this. Dynkin gives RLB19. The stopped occupation integrals
increase to the full integral. Since the terminal Phi is nonnegative,

    limsup [C ell+E Phi(V0)-E Phi(V_(ell cap tau_n))]
       <= C ell+E Phi(V0)-E Phi(Vell).

This is the required Fatou direction. No uniform integrability of
the quadratic occupation itself is assumed. The previous modulus
then proves RLB6, including the full receiving tail, at rate sqrt(ell).

## Full drift

The small-mark drift is uniformly bounded for the fixed weight.
For large incoming |v|=R, the near region 1<|w|<=R/2 costs at most
C(1+R^(1-sigma)+log R), with the appropriate order-specific term.
On |w|>R/2, m=d+sigma>1 gives the convolution bound
C R^(M-m+1). The reset has mean drift -a_*v, so removing it adds
+a_*v, exactly as in RLB24. Thus the claimed exponent is valid.

For 1<p<=M/(M-m+1), the product g(v)|b_res|^p is bounded.
The endpoint likelihood, before discarding g, proves the stated
source-start Lp drift bound. The denominator exponent is smaller
than M because m>1; hence a p>1 exists for every target tuple.
Large-mark compensation is retained in this drift.

## Scope

The constants are uniform in starting time, position and original
measurable row, for the fixed source receiver and weight. The common
strong Markov property allows use conditional on the past before
the fresh velocity draw. A different fixed product receiver changes
its normalizing constant, as stated.

This proves a vanishing quadratic budget for one actual residual leg,
plus a finite source-start Lp drift. It does not prove a renewal
estimate, a diffusion limit, conditional covariance nondegeneracy,
strong occupation convergence, or the target Holder estimate.
