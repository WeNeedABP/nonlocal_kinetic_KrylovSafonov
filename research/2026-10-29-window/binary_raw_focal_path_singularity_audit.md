# Independent audit of actual raw-shell reciprocal path singularity

Date: 2026-10-29. Reviewer: /root/binary_current.
Candidate: RAD, trace_raw_focal_actual_path_singularity.md,
38e182709255bf91664b02ad65ee65b6b9835bba.

**Verdict: NO_GAP_FOUND in RAD2--5 and their stated actual-law conclusion.**
This is mutual singularity of two finite-horizon PATH laws, already
detectable on their stopped positive-cone prefixes. It is not singular
spatial occupation, singularity at almost every fixed spatial level,
or a counterexample to the classical Holder target.

The whole candidate and RMT were read. Frozen dependencies used:

- RMT, trace_raw_mark_reciprocal_entropy_threshold.md,
  1b87ba6ae74a1c561ddf2237eab22ac663c9e264;
- RCG, coupling_reciprocal_clock_generator.md,
  eb05e2790378d92ae58269a5194d84d2825a52e3, including the exact
  reciprocal generator and the complete RCG4--5 remainder proof;
- SEC, trace_smooth_shell_endpoint_cone_carrier.md,
  368f441dc47a034c7d94047e6997b9e4fa907087;
- ASH, trace_all_orders_singular_line_hitting.md,
  4c695d135f9940f65d825d140fac0874a66daa90;
- BCS, trace_bounded_copy_spectrum_uniform_occupation.md,
  9787c61555d466c8384379df896b0bb8ee569412.

The previously audited SEC/ASH existence and full-target construction
keep their saved scope. The present audit independently checks the
new actual phase-square and likelihood-separation steps, rather than
inferring them from RMT's Lebesgue-almost-everywhere coefficient result.

## RPA1. The one-cycle lower bound is conditional on the actual past

On the shell-j normalization,

    n_j tau_j=M_j,

so dxi/du=eta and the self-shell coefficient is precisely
a0+epsilon cos(xi+c(u)eta) on 1<|z|<2. The sawtooth c takes values
between zero and one and has at most one interior reset on the
unit interval. Its prescribed right-continuous terminal value c_*
may differ from its left limit; the terminal test allows any
c_* in [0,1], so an endpoint reset is harmless.

The additive reference row
a0-epsilon 1_(1<|z|<2) contains an independent (a0-epsilon)-stable
component. The extra accepted proposal rate is
epsilon(1+cos), dominated by a deterministic finite Poisson rate.
The event of no dominating proposal is independent of the additive
noise, and the process equals the reference process on that event.

For terminal phase xi_1+c_* eta_1, the stable contribution has
characteristic modulus at frequency two at most

    exp[-C(a0-epsilon) int_0^1(c_*+u)^sigma du]
       <= exp[-C(a0-epsilon)/(1+sigma)] < 1.

Thus its cos-squared expectation is bounded below uniformly in
the initial phase and c_*. Multiplication by the no-proposal
probability proves a strictly positive one-band lower bound.
No conditioning on future survival or on a source-dependent
acceptance event occurs here.

The one-band backward test has bounded C2 phase norm uniformly on
the unit interval. Its additive kinetic semigroup preserves these
norms up to a fixed shear factor. The finite-annulus perturbation
is bounded on C_b^2; phase derivatives hit cos(xi+c eta) and the
test, never the discontinuous mark indicator. Patching the single
clock reset preserves the bound.

For the full target, all other shells lie either beyond rescaled
mark Q or below 2/Q. The bounded-test and centered-C2 estimates
pay them by C epsilon[Q^(-sigma)+Q^(-(2-sigma))]. One fixed large
Q makes this less than a fixed fraction of the one-band lower
bound. The resulting conditional lower bound therefore holds
under the full actual target law after every allowed past.

## RPA2. The reciprocal error and the increments keep the exact drift

The physical backward test is bounded and has reciprocal-velocity
Lipschitz norm at most C M_j. RCG4's exact receiving-value comparison
therefore bounds its generator error by C(1+M_j^(sigma/2)), independently
of its much larger position frequency n_j. Integrated over tau_j,
this tends to zero. The error is used only before cone exit and
vanishes after the pasted target continuation. The actual exit jump
is retained. Thus the conditional lower bound also holds under the
entire pasted Q law, without conditioning on cone survival.

The short-time increment estimate is valid for that NON-EVEN
reciprocal law. On a fixed small-mark region its row is bounded above.
Off that region, its rate and beta moment are uniformly finite for
0<beta<1: the reciprocal pole is integrable and the far tail is
Cauchy. The target after exit has the corresponding beta moment
because beta<sigma.

The symmetric-truncation drift is the exact absolutely convergent
first-moment difference from the even target. RMT's thin-strip
bound sum M_j^(sigma-2)<infinity pays this difference. At any
smaller truncation radius delta the remaining drift is the integral
over |z|<=delta, still uniformly bounded.

Splitting at delta=h^(1/sigma) gives a small-jump quadratic-variation
bound C h delta^(2-sigma), a large-jump beta-power bound
C h delta^(beta-sigma)+C h, and drift contribution C h^beta.
Because sigma>=1 and beta<1, all are bounded at the required
beta-moment scale h^(beta/sigma). The maximal beta moment and
Y'=R then give the separate position increment estimate h^beta.
The pole/large tail is used only in these increment estimates
and the RCG comparison; it is never inserted into a false uniform
small-strip ratio bound.

## RPA3. The nested-time argument proves actual divergence

For each fixed terminal time s, the selected times
a_l=s-tau_(j_l) increase to s. The approximation

    Z_l=cos(n_(j_l)Y_(a_(l+1))
                    +m_(j_l)(s)R_(a_(l+1)))^2

uses the TERMINAL coefficient m_(j_l)(s), which is bounded by
M_(j_l). Replacing it by the earlier-time coefficient would not
give the claimed approximation; RAD correctly keeps it frozen.

The beta-Holder bound for cos squared and RPA2 pay BOTH errors

    n_(j_l)^beta tau_(j_(l+1))^beta,
    M_(j_l)^beta tau_(j_(l+1))^(beta/sigma).

The superfast deterministic subsequence makes their expectations
summable. Thus sum |T_l-Z_l| is finite almost surely, and Tonelli
also makes sum E[|T_l-Z_l||F_(a_l)] finite almost surely.

Z_l is measurable at F_(a_(l+1)). Its centered differences relative
to F_(a_l) are bounded martingale differences. The series with
coefficients 1/l converges in L2 and almost surely, and Kronecker's
lemma gives the needed Cesaro convergence. Combining it with the
uniform conditional square-phase lower bound proves a strictly
positive lower asymptotic average of T_l. Infinitely many phase
squares are therefore bounded below by a fixed positive constant.

This statement is proved separately for every deterministic s.
Measurability and Fubini give almost-every-time validity on almost
every path. No uncountable intersection of probability-one events
is taken. RMT's exact thin-strip criterion then yields infinite
small-mark Hellinger and both entropy rates whenever the prestate
lies in the live cone, for every sigma>=1. Cadlag right continuity
and the strictly interior initial velocity give a positive initial
cone lifetime almost surely. Hence the integrated rates are infinite
on every positive clock horizon.

## RPA4. The finite-strip likelihoods really separate the path laws

For every finite shell head, the mismatch strips are bounded away
from zero uniformly over the compact live prestate cone. The ratio
q/a is bounded above and away from zero there. Its predictable
pre-exit indicator includes the exit jump; 1_(s<=kappa) is the
appropriate left-continuous predictable convention.

Under P, the proposed finite-strip likelihood is a true positive
martingale. A deterministic finite bound on its squared-intensity
rate pays the elementary stopped L2/Gronwall proof. The coefficient
outside those strips is unchanged, and no claim that this finite
change already produces the full Q law is needed.

The same logarithmic path functional under Q has exactly

    log L^N = M^N + A_N,
    A_N=int 1_(pre-exit) int_(B_N)
                         [q log(q/a)-q+a]nu ds.

On this fixed compact ratio range,
q(log(q/a))^2 is bounded by a constant times the displayed entropy
integrand, including near ratio one by their quadratic Taylor
limits. Thus <M^N><=C A_N pathwise.

A_N is continuous, increasing in time, and increasing with the
finite strip union. The active-shell divergence survives the
square-integrable Jacobian background and implies A_N(S)->infinity
Q-almost surely. Stop when this continuous drift reaches K, capped
at S. There is no drift overshoot, and the stopped martingale has
second moment at most C K.

Choose the finite head so Q(A_N(S)<K)<=1/K. Chebyshev gives
Q(log L_stop>=K/2)>=1-C'/K. Under P, optional stopping and Markov
give probability at most exp(-K/2) for the SAME canonical event.
For K_l=2^l both exceptional sums converge. Borel--Cantelli yields
a single event with Q probability one and P probability zero.

Every functional stops at the cone exit; even when the drift-level
stop is S, its integrands have already become zero after exit.
The separating event is therefore measurable from the stopped
prefix. This establishes mutual path-law singularity at the
candidate's stated scope.

## RPA5. Scope retained

RAD pays the actual occupation of the divergent coefficient states;
it is stronger than RMT's frozen-state or Lebesgue-a.e. diagnostic.
It refutes strict reciprocal PATH-law equivalence for this raw
focal construction at and above order one.

It gives no conclusion about the measure class of the two
spacetime position occupations. Singular path measures can have
absolutely continuous low-dimensional marginals or occupations.
The fixed sparse target still has its BCS L2 occupation bound.
An occupation-specific comparison using the remaining finite
first-mark variation is neither proved nor refuted by RAD.

No opposite immutable spatial tags, original small-energy sharp
family, or classical Holder counterexample is constructed.
