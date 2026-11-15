# Audit of the negative Shannon source above stable order one

Date: 2026-11-15 UTC. Auditor: /root/lag_flux.
Audited source: SSN version 1,
../notes/shannon_compensated_source_is_negative_above_order_one.md,
Git blob f4e679dec4d6639b1a59ac38cb424c19f0a45554.
Verdict: **NO_GAP_FOUND in the stated auxiliary counterexample and
finite-compensation consequence**. The exact target remains unresolved.

This is a fresh written reconstruction of SSN's three-atom decomposition
and four limits. The auditor did not participate in their joint derivation.
The auditor did author the NCD/KCO inputs; this review therefore checks
SSN's new argument independently, rather than serving as an independent
second audit of all those inherited inputs. It is not formal verification.

## 1. Exact kernel and source derivative

Stable scaling gives
K_1(x)=sigma |x|^(-1)int_0^|x|p_1(u)du, and K_1(0)=sigma p_1(0).
Its far coefficient is exactly sigma/2 for any fixed stable normalization.
The stable bounds imply p/K=O(|x|^(-sigma)); it is integrable for every
fixed 1<sigma<2. Positivity gives C_sigma>0.

At a fixed positive age and for the stated compact positive colored
priors, the two critical convolutions are globally comparable. Thus
the posterior color fractions stay strictly between zero and one.
Differentiating -sum_i int q_i log(P_i/P) in a color-i source direction
gives precisely

    int [-p_source log u_i
                    +K_source(q/P-q_i/P_i)].

The source atom is already present with positive mass m. Therefore
K_source/P_i and K_source/P are bounded by 1/m, so the rational
terms have full integrable face-density majorants. The logarithm
is bounded. This proves the literal positive-source derivative,
with no discarded tail or renormalized signed measure.

## 2. The four-term decomposition was reconstructed

For the source at zero in color zero, set r=P_1/P_0. The source's
own negative refitting term is

    -m K_s p_s P_1/(P_0 P)
       =-p_s r/(1+r)
                    +epsilon p_s K_- P_1/(P_0 P).

Combining its first term with p_s log(1+r) gives exactly R_L.
The remaining satellite and opposite-color contributions are
-epsilon int K_s p_- P_1/(P_0P) and
+n int K_s p_+/P, with the signs and coefficients in SSN6.
Hence D_L=R_L+E_L-N_L+O_L is correct, and each displayed
component is nonnegative and finite.

This cancellation is material. Estimating the source contribution
before subtracting its own refitting term would miss the actual
1/L scale of the sign calculation.

## 3. All four asymptotic limits retain their full tails

For R_L, on |x|<=cL/2 the source comparison gives
r<=C(1+|x|)/L and phi(r)<=r^2/2. The truncated second moment
is O(L^(2-sigma)), so this part is O(L^(-sigma)).
On the complement, the global shifted-kernel ratio bounds
log(1+r) by C log(2+L), and the stable mass is O(L^(-sigma)).
Consequently L R_L tends to zero precisely in the asserted
range sigma>1.

For E_L, multiplying its exact epsilon=kappa/L by L and using
P_1/P<=1, P_0>=mK_s gives

    L E_L<=(kappa/m)int (p/K)(x) K(x+L)dx.

The fixed integrable p/K, boundedness of K, and pointwise decay
of the translated K prove the limit by dominated convergence.
In particular the satellite neighborhood has not been removed.

For N_L, substitute x=-L+u. The three numerator/denominator
limits in SSN9 have the stated factors k_infty, d_0 and b.
The complete integrand of L N_L is dominated by
(kappa/m)p(u). This verifies both the exact nonzero limit and
the domination of the infinite u tail.

For O_L, substitute x=cL+u. On |u|<=cL/2, the integrand of
L O_L is bounded by C p(u)/K(u) and converges to
(k_infty/c)p(u)/K(u). On the complement, P>=mK_s bounds
its entire contribution by C L int_(|u|>cL/2)p(u)du,
which tends to zero. The change of denominator in this second
region is necessary and is correctly made in the source.
It pays the portion near the original source even though the
first-region domination alone would not.

These arguments prove SSN11 as a genuine limit of the full
derivative. None assumes that the stable law has a second moment.

## 4. Finite parameter choices give a strict sign

For fixed kappa, the negative coefficient in SSN11 increases
with b to

    k_infty int p/(K+d_0/kappa).

As kappa increases, this expression increases to
k_infty C_sigma by monotone convergence. The ordered choices
in the source are therefore valid: first finite kappa above
the 3/4 threshold, then finite b above the 2/3 threshold,
then finite n=b(c+1)/k_infty, and only then L large.

With c=2 the positive coefficient is k_infty C_sigma/2.
The resulting limiting difference is strictly below
-k_infty C_sigma/6. Taking sufficiently large finite L
gives SSN12 with its stated 1/12 margin. All constants and
prior masses are fixed before that final limiting step.
The example can be normalized as a finite probability prior
without changing its posterior-based directional sign.

The result is a valid auxiliary counterexample for every
fixed sigma in (1,2). The Gaussian experiment is not needed
for this conclusion, and the proof does not silently pass
through sigma=2.

## 5. Centered entropy and its finite compensated consequence

For compact positive colored priors, the Bernoulli KL perspective
is comparable near the common color fraction to the centered
quadratic perspective of NCD, with constants depending on the
fixed color-ratio bounds. Hence the stated centered Shannon
discrimination is finite. Direct age differentiation gives

    a partial_a D_a^log=B_a^log-M H(c_1).

The derivative is against the full probability stable face.
The KCO channel contracts the KL perspective even though its
uncentered critical output mass is infinite: the centered
nonnegative perspective is finite, and positive Fubini plus
conditional Jensen apply. Thus B_a^log<=M H(c_1), as stated.

The pointwise difference of the two unscaled output entropies
is nonnegative because each coordinate increases when K_b is
replaced by K_a. Its integral equals the finite centered
compensation in SSN13 by the exact perspective decomposition.
This establishes finiteness without separately assigning
values to divergent uncentered entropies.

Finally, SSN4 has a uniform full-face majorant for reference
ages in a compact interval around one. The posterior bounds
are uniform there. Continuity of the negative derivative
therefore gives a nontrivial interval on which it remains
negative; differentiating the finite age integral proves SSN14.

## 6. Scope that remains essential

The established claim is failure of universal positive-source
monotonicity for an auxiliary compact prior/source pair. The
construction is not claimed to be an actual low-work native
population, and it is not a bounded classical PDE solution.
No native chronology or source geometry has been replaced.

The p/K integrability used twice in the proof fails when
sigma<=1. The source explicitly leaves that range unclassified;
this audit supplies no assertion there. A positive native
estimate could still depend on premises absent from this
static calibration, but those premises would have to be
proved and included in the actual current.

