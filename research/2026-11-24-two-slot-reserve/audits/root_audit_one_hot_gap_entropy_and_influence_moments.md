# Audit of the one-hot gap entropy and positive-loss moments

Date: 24 November 2026 UTC. Auditor: `/root`.
Candidate GEM38, `notes/reserve_one_hot_gap_entropy_and_influence_moments.md`,
exact blob `89dda5e0947580561628fca950defa862ca0d020`.
Outcome: **NO_GAP_FOUND in its variational, entropy, moment and insertion-gradient claims**.
This is a written reconstruction, not formal verification or a complete
stable-current estimate. The candidate was read in full from its exact
GitHub blob after the local executor became unavailable.

## Exact identities and entropy

The source Euler equation gives N_total=k int s(1-s), so adding its
quadratic penalty gives Q=(k+1)int(1-s). Substitution s=t0 b proves
int(1-b)=Z/k and the exact formula for the sum of normalized output
masses. Conditional Jensen gives the bound for 1-H; subtracting that
same lower moment from the exact output sum gives the bound for O.
No unobserved source label is replaced by a posterior sample.

For the binary inequality, if r<=1/2 and p<=1/4, then
r^p-r >=(1-2^(-3/4))r^p and (1-r)^p>=1-r. Thus the binary power
excess dominates its smaller powered component by a fixed factor.
The larger component's entropy is at most r. These facts prove G5
with constant 3. Multiplying by H and retaining the separate amplitude
entropy proves G6. Concavity of x log(e/x), including the case 2Z>M,
then gives E<=10 Z log(eM/Z).

The tilted joint measures have equal masses and exactly the same
source marginal as their Gaussian comparison measures. The sourcewise
Jensen argument bounds the nonnegative B log B term before subtracting
it, so G8 is a finite relative-entropy identity. Applying the Gaussian
noise exponential moment and then conditional Jensen to each posterior
mean gives G9. The base-posterior contributions use sum g_i<=2;
the actual c t0^2=t0 normalization yields G10 and G11. The pM remainder
in that Fisher estimate is explicitly retained.

## Positive loss and its unbounded-output tail

Weighted Young gives the nonnegative joint loss in G12. Its integrated
mass is exactly Z, since its source mean is the actual insertion gap.
The loss is at most k+2 plus the displayed power term T. The bound for
log-positive T follows from b<=1, p t0<=1 and R_i<=1. Splitting at
ell=2(k+2) proves G15; integrating T log-positive T gives the stated
output entropy with its actual factors. The negative part of ell log
ell is bounded below by -1/e against a finite base measure, so there
is no hidden infinite subtraction in this second entropy calculation.

Comparing the loss-weighted measure with (Z/M) times the original
source/Gaussian joint measure now gives G17. Both have mass Z. Holder
on this SAME positive measure gives the sigma-moment bound

    W_sigma <= C Z {log[e(k+2)M/Z]}^(sigma/2).

This bound has no additive pM term. It is a moment of the joint loss,
which is different from the output Fisher controlled earlier.

For G19, varying an inserted phase holds the original output decision
fixed and varies only its canonical source response. The integrated
source Euler equation cancels that response derivative. Differentiating
the Gaussian then gives the displayed first-noise-moment formula.
Cauchy--Schwarz against the nonnegative loss proves the relative
insertion-gradient estimate; at zero loss the same formula gives zero
gradient. No new physical population is assigned to these analytic
comparison measures.

## Unresolved use

The sigma-moment and insertion-gradient estimates are supported on the
old source measure. The full stable current also visits canonical
receivers away from that measure. Neither an infimum of Gaussian
convolutions nor a small functional value supplies the missing lower
receiving comparison. GEM explicitly leaves it open. Its estimates do
not alone pay native source constraints, true stopped deaths, or the
covariance copy in a complete temporal argument.
