# Independent audit of the Bessel posterior comparisons

## CANDIDATE_VERSION

Complete BPC1–BPC4 in `bessel_posterior_comparison.md`, frozen Git blob
`a86d9e2fec6a02aff37ed93d497297e338aea95b`.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate spawned LLM reviewer, not an author of these calculations. The
parent identified BPC1–BPC2 and BPC4 as root-authored, and BPC3 as proposed
by `theorem_interface` and reconstructed by root. The reviewer read the
complete frozen candidate, reread the exact SE12 regularization argument,
and inspected BP2 for the final application to the positive collision
potential. The reviewer reconstructed every displayed moment, its
uniformity, the measure-theoretic comparisons, and the unbounded-label
limit. Prior project context and author-status labels were visible; no
previous verdict on this candidate was supplied or used as evidence.

A further parallel check was attempted but the worker limit prevented
it. This audit is therefore one separate reviewer, not a multi-reviewer
certificate. The candidate was not edited. This is written LLM scrutiny,
not formal verification or expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

The bounds hold for every `0<beta<1`, every finite nonnegative phase-space
measure of mass M, a measurable label coefficient `0<=A<=Lambda`, and
every common probability convolution specified in the candidate. The
reverse estimates additionally fix `0<theta<1`; their constant may depend
on theta but is uniform in beta. The lower-tail conclusion requires
`A>=lambda>0` and concerns mass under the smoothed reference measure.
The auxiliary energy inequality is checked for `0<epsilon<1` and the
triangular smoothing family of SE4.

No pointwise upper or lower bound on the new posterior ratio, endpoint
estimate at theta equal to one, physical mixed-flux estimate, entropy
absorption theorem, or full-target Holder conclusion is asserted or
certified here.

## VERDICT

**NO_GAP_FOUND** in complete frozen BPC1–BPC4.

## ISSUES

No material mathematical gap located. The constant `pi/2` is the sharp
upper endpoint value of the displayed **latent** second-moment bound
`C_beta`; the proof does not claim equality for the observed convolution
ratio's second moment. The exceptional set in BPC3 is measured by p-mass,
and its threshold kappa is positive. The difference energies in BPC4
need not be monotone under label truncation; Fatou, rather than monotone
convergence of those energies, is the correct passage used in the proof.

## BPC1: gamma calculation and uniform forward bound

With `b=beta/2`, a Gaussian of variance `2S` conditional on
`S~Gamma(b,1)` has characteristic function

\[
\mathbb E e^{-\eta^2S}=(1+\eta^2)^{-b}.
\]

This is exactly the Bessel convolution in the candidate. Shape `2b`
gives `j_(2beta)`, also equal to the convolution square of `j_beta`.
Both latent gamma densities are positive for `s>0`, with likelihood
ratio `ell_b(s)=Gamma(b)s^b/Gamma(2b)`. Direct integration gives

\[
\int\ell_b^2g_b
=\frac{\Gamma(b)^2}{\Gamma(2b)^2}
  \frac{\Gamma(3b)}{\Gamma(b)}
=\frac{\Gamma(b)\Gamma(3b)}{\Gamma(2b)^2}.
\]

Euler's gamma product has canceling exponential factors in this ratio
and prefactor `(2b)^2/(b(3b))=4/3`, yielding BPC1.3. For each factor,

\[
\frac{d}{db}\frac{b^2}{(n+b)(n+3b)}
=\frac{2bn^2+4b^2n}{[(n+b)(n+3b)]^2}>0.
\]

The logarithms are bounded on any bounded b interval by a constant
times `1/n^2`. Thus the product converges uniformly there, is increasing,
and tends to one as b decreases to zero. Consequently `C_beta` tends
to `4/3` as beta decreases to zero and has upper endpoint value

\[
C_1=\Gamma(1/2)\Gamma(3/2)/\Gamma(1)^2=\pi/2.
\]

These are endpoint limits of a quantity defined for `0<beta<1`;
no density at beta equal to zero is being assumed. Conditional Jensen
under the gamma-shape-b observation law gives
`integral j_(2beta)^2/j_beta <= C_beta`, including the finite observed
moment and the claimed uniform bound.

## BPC2: arbitrary measures and common smoothing

For `M>0`, choose an independent original point with law `mu/M`, a
gamma variable of shape b, and the conditional Gaussian increment in
velocity. The observed phase-space law, multiplied by M, is
`P=J_beta mu`. Changing only the latent gamma shape to `2b` gives
`R=J_(2beta) mu`. The two latent laws are equivalent, so the observed
laws are mutually absolutely continuous even if their spatial
projection is singular.

The observed Radon–Nikodym derivative is the conditional expectation
of `ell_b`, and hence

\[
\int\left(\frac{dR}{dP}\right)^2dP\le M C_\beta.
\]

There is no assertion that P has a product Lebesgue density. The
spatial coordinate can be retained as part of the observation throughout.
For the actual Q, positivity of convolution and `A<=Lambda` give
`Q<=Lambda R`, so `Q<<P` and its derivative is at most
`Lambda dR/dP`, P-almost everywhere. This proves BPC2.1.

A further common probability convolution is another Markov observation.
The new derivative is the conditional expectation of the preceding
Radon–Nikodym label, under the normalized reference P. Conditional
Jensen again contracts the second moment. This remains valid when
P and Q have different total masses; Q is represented by a nonnegative
integrable label, whose mean need not equal one. It proves BPC2.2
with the same mass factor M. When M is zero, all measures vanish
and the assertions use the stated zero convention.

## BPC3: reverse moment, uniformity, and sublevel mass

For the reverse latent likelihood, the exponent of s in
`g_b^(1+theta) g_(2b)^(-theta)` is
`b(1-theta)-1`, and its exponential factor is `e^(-s)`.
Its integral is therefore exactly

\[
D_{\beta,\theta}
=\frac{\Gamma(b(1-\theta))\Gamma(2b)^\theta}
        {\Gamma(b)^{1+\theta}}.
\]

It is finite for every fixed `0<theta<1`. Using
`Gamma(r)~1/r` as r decreases to zero gives

\[
D_{\beta,\theta}\longrightarrow
\frac{2^{-\theta}}{1-\theta}.
\]

The ratio is continuous on `0<b<=1/2` and extends continuously to
`b=0` by this limit. Its maximum on the resulting compact interval
is finite. This proves the existence of `D_theta` independent of
beta. At theta equal to one, the latent integrand has an `s^(-1)`
singularity at zero, so the candidate correctly makes no such endpoint
claim.

Condition on the observation under the denominator law, namely
gamma shape `2b`, and use the convex power `r^(1+theta)`. Adding the
independent original point and the further common convolution preserves
this data-processing inequality. In measure notation it is

\[
\int\left(\frac{dP_S}{dR_S}\right)^{1+\theta}dR_S
\le D_\theta M,
\quad P_S=SJ_\beta\mu,\quad R_S=SJ_{2\beta}\mu.
\]

This is precisely the density notation `integral p(p/q)^theta` used
in BPC3.2. It also supplies the required absolute-continuity convention.

If `A>=lambda`, then `Q_{A,S}>=lambda R_S`. It follows, P_S-almost
everywhere, that
`dP_S/dQ_(A,S) <= lambda^(-1) dP_S/dR_S`. The reverse moment bound
therefore gives

\[
\int\rho_A^{-\theta}\,dP_S
\le\lambda^{-\theta}D_\theta M,
\qquad \rho_A=\frac{dQ_{A,S}}{dP_S}.
\]

For each `kappa>0`, Markov's inequality on
`{rho_A<kappa}` yields the claimed bound
`D_theta (kappa/lambda)^theta M`. This is uniform over the prior,
the coefficient A within its stated bounds, the common convolution,
and beta. It is not a bound on the Lebesgue volume of that set or
a positive essential infimum of the ratio.

## MOST_FRAGILE_STEP_RECONSTRUCTED: unbounded labels in BPC4

Let `r=dQ/dP`. BPC2 gives a nonnegative label in `L2(P)`. For
`L>0`, set `r_L=min(r,L)` and `Q_L=r_L P`. Leave P unchanged and
define

\[
p_h=S_hP,\qquad q_{h,L}=S_hQ_L,
\qquad b_{h,L}=q_{h,L}/p_h.
\]

Then `0<=b_(h,L)<=L`, and the two measures solve the same linear
auxiliary equation. The lower bound on the label used elsewhere in
the scalar entropy proof is not needed for SE12's variance identity.
For this bounded label, the same denominator regularization gives

\[
\int_\varepsilon^1 F_{B_h}(p_h,b_{h,L})\,dh
\le V_{\varepsilon,L}-V_{1,L},
\qquad V_{h,L}=\int q_{h,L}^2/p_h.
\]

The fixed-cutoff regularization is legitimate for finite mass M,
not just mass one. Adding a positive constant to `p_h` in the
denominator does not alter its generator because `B_h` annihilates
constants. For fixed positive regularization and h bounded away from
zero, the smoothing kernel's integrable bounded derivatives control
the small-jump integrals. The bounded label and finite measures
control the large-jump terms. Removing that regularization uses
endpoint dominated convergence and Fatou, exactly as in SE12.

Now let L increase to infinity. Positivity of the smoothing kernel
and monotone convergence give `q_(h,L) increasing to q_h`.
For positive mass P, the triangular smoothing kernel makes `p_h`
positive, while both smoothed measures are finite and bounded at
each fixed h. The ratios therefore converge almost everywhere (in
fact pointwise with those kernel versions). At each endpoint,

\[
V_{h,L}\uparrow V_h=\int q_h^2/p_h
\le\tfrac\pi2\Lambda^2M<\infty.
\]

It follows that the difference of the two endpoint variances converges
to `V_epsilon-V_1`; finiteness is what allows taking this difference.
The squared differences in the energy are nonnegative and converge
pointwise, but need not increase with L. Fatou on the joint
`(h,z,jump)` measure gives

\[
\begin{aligned}
\int_\varepsilon^1 F_{B_h}(p_h,b_h)\,dh
&\le\liminf_{L\to\infty}
    \int_\varepsilon^1F_{B_h}(p_h,b_{h,L})\,dh\\
&\le V_\varepsilon-V_1
\le\tfrac\pi2\Lambda^2M.
\end{aligned}
\]

This is exactly BPC4.1. The argument truncates the original
Radon–Nikodym label and then evolves it by the same equation. It
does not replace an unbounded evolving coefficient by an unrelated
bounded-coefficient dynamics.

## Near-zero example and source/application checks

The Gaussian-mixture density has the integral representation

\[
j_\alpha(v)=\frac1{\sqrt{4\pi}\Gamma(\alpha/2)}
\int_0^\infty s^{(\alpha-3)/2}
 e^{-s-v^2/(4s)}\,ds.
\]

Scaling `s=v^2r` gives a positive multiple of `|v|^(alpha-1)`
asymptotically for `alpha<1`. At `alpha=1` the divergence is
logarithmic; for `alpha>1` the value at zero is finite. Thus
`j_(2beta)/j_beta` tends to zero in each of the candidate's three
cases. With a velocity atom and `A=1`, this is indeed the initial
measure-relative label. It disproves a uniform pointwise lower
bound in the stated generality, while remaining compatible with
all finite inverse moments of order theta strictly below one.

The load-bearing variance dependency was inspected at
`scalar_entropy.md` blob `b38f928464bd6784d3904bd2f47507a0cd29cb7c`,
specifically SE4, the smoothing-kernel properties, and SE12. The
final contextual application was checked against BP2 in
`bessel_potential_bridge.md`, blob
`ec1a7315d199f68aac831d57d81caf6d6eebdcc7`: if its positive collision
potential is `N=(1/beta) A J_beta mu`, then another Bessel
convolution is exactly `(1/beta)Q`. In that application the abstract
upper and lower bounds on A must be the bounds actually furnished
by BP2, including its comparison constants.

## SOURCE_AND_HYPOTHESIS_CHECKS

The displayed gamma moments, product monotonicity, Gaussian mixture,
conditional Jensen inequalities, sublevel estimate, and Fatou passage
were all reconstructed above. No uninspected external regularity
or probability theorem is used as a shortcut. Singular priors and
nonunit finite mass are retained throughout. Uniformity in beta is
proved for the displayed moment bounds, while theta remains fixed
strictly below one.

These results supply a finite auxiliary variance budget for a
potentially unbounded posterior label. They do not supply the
pointwise coercivity needed by the scalar physical-entropy argument,
and they do not control its mixed transport term. The full target
and the relevant flux absorption remain unresolved.
