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

---

## Separate addendum: BPC5–BPC6 only

### CANDIDATE_VERSION

New sections BPC5–BPC6 in `bessel_posterior_comparison.md`, frozen full-file Git blob `bf58b3f7d7e95126cbc4276bf6eedbc17e458a66`. The prefix before BPC5 was separately hashed and is exactly `a86d9e2fec6a02aff37ed93d497297e338aea95b`, so the earlier proof reviewed above is unchanged. The existing audit before this addendum was blob `96b09f1716fe25a5f9bf2d8d463844404a05ec92`.

### REVIEW_MODE_AND_ACTUAL_PROVENANCE

This addendum is by a different separately instantiated reviewer, `/root/small_contrast_independent_audit`, on 2026-10-24. The preceding BPC1–BPC4 report belongs to `/root/profile_reviewer`; its text and attribution are preserved. I read the complete current candidate and preceding audit to identify the dependencies, then independently reconstructed only BPC5–BPC6. I also inspected BP3's multiplier/transport identity for the contextual sentence about the coefficient m. The parent identified BPC5 as proposed by `theorem_interface` and reconstructed by root, and BPC6 as root-authored. Prior context and verdicts were visible, but they are not evidence for this addendum. I did not contribute to or edit these proof sections. No numerical testing, external expert review, or formal verification was performed. The executed source-prefix check verifies version identity, not mathematical truth.

### SCOPE_CHECKED_AND_NOT_CHECKED

BPC5 is checked for all `m,beta>0`, each finite nonnegative prior measure of mass M, every common probability convolution S, every fixed `r>1`, and every `0<theta<m/beta`. Its uniform-in-beta specialization fixes `kappa>0`, sets `m=kappa beta`, and takes `0<beta<1` with theta strictly below kappa. The coefficient-weighted variants require the stated positive bounds `lambda<=A<=Lambda`.

BPC6 is checked for all positive a,b with `kappa=a/b`, and hence for the same arbitrary finite priors and common convolutions. The uniform bound fixes kappa and uses `m=kappa beta`, `0<beta<1`. The exceptional set is measured by the reference p-mass. The explicit constant 2 is checked in the original `m=beta` specialization.

This addendum does not re-audit BPC1–BPC4, claim finiteness of the endpoint inverse kappa-moment, establish a pointwise lower ratio bound, control Lebesgue volume, or supply a derivative, physical transport, entropy-absorption or Holder estimate.

### VERDICT

**NO_GAP_FOUND** in frozen BPC5–BPC6, in the exact scope above.

### ISSUES

No material gap found. The constant that tends to one in BPC6 is the complete observed sublevel constant in BPC6.2. The latent constant `C_(a,b)` alone tends to `(kappa/(kappa+1))^kappa`; multiplication by the optimization factor gives one. This is consistent with the candidate's placement of the claim after BPC6.2. Endpoint sublevel control is strictly weaker than the endpoint inverse-moment assertion that the proof does not make.

### BPC5 reconstruction: moments and uniformity

With `a=m/2`, `b=beta/2`, the gamma densities are positive on `(0,infinity)`, and

\[
 \ell(s)=\frac{g_{a+b}(s)}{g_a(s)}
       =\frac{\Gamma(a)}{\Gamma(a+b)}s^b.
\]

Direct integration against `g_a` gives

\[
 \mathbb E_a\ell^r
 =\frac{\Gamma(a+rb)\Gamma(a)^{r-1}}{\Gamma(a+b)^r},
 \qquad
 \mathbb E_a\ell^{-\theta}
 =\frac{\Gamma(a-\theta b)\Gamma(a+b)^\theta}
        {\Gamma(a)^{1+\theta}}.
\]

The first integral is finite for all stated r; the second is finite exactly when `a-theta b>0`. Its integrand behaves like `s^(a-theta b-1)` near zero, explaining the strict threshold.

For M>0, take an independent original point with law `mu/M`, a gamma variable of shape a, and its conditional Gaussian velocity increment of variance `2s`. Add the independent common-convolution noise to the observation. Under the reference latent law the observed distribution is `p/M`; changing its gamma shape to `a+b` gives `q/M`. The observed Radon–Nikodym derivative is

\[
 L=\mathbb E_a[\ell\mid\text{observation}]
   =\frac{dq}{dp}.
\]

The observed measures are mutually absolutely continuous, even for singular priors. Conditional Jensen for `u^r` and for `u^(-theta)` gives the forward and inverse moment bounds with factor M. Equivalently, the reverse formula is the convex likelihood-functional data processing used in BPC3. The case M=0 is trivial.

Positivity, the coefficient bounds, and the semigroup identity `J_m J_beta=J_(m+beta)` imply

\[
 \lambda q\le S J_m(AJ_\beta\mu)\le\Lambda q.
\]

Thus the forward bound acquires `Lambda^r`, and the inverse bound acquires `lambda^(-theta)`. Different total masses of the coefficient-weighted measure cause no problem: it is a nonnegative Radon–Nikodym label bounded above and below by multiples of L.

For `m=kappa beta`, one has `a=kappa b` and `0<b<1/2`. Applying `Gamma(z)~1/z` to the formulas yields respectively

\[
 \frac{(\kappa+1)^r}{(\kappa+r)\kappa^{r-1}},
 \qquad
 \frac{\kappa^{1+\theta}}
      {(\kappa-\theta)(\kappa+1)^\theta}.
\]

At fixed kappa, r and theta below kappa, these limits are finite. The ratios extend continuously to the compact b interval `[0,1/2]`, proving the asserted uniform bounds. One may therefore choose kappa above any prescribed finite inverse-moment order; no uniformity as theta approaches kappa is claimed.

The contextual transport coefficient also checks directly: for the Bessel multiplier `m_m(eta)=(1+eta^2)^(-m/2)`, its logarithmic derivative is `-m eta/(1+eta^2)`. The corresponding flux is `-m partial_v R(J_m mu)` with the conventions of BP3. Thus the coefficient is indeed m and tends to zero when `m=kappa beta` at fixed kappa. This identity alone supplies no absorption estimate.

### MOST_FRAGILE_STEP_RECONSTRUCTED: the observed endpoint sublevel

For t>0, the event `ell<t` is the gamma event

\[
 S<\left(t\frac{\Gamma(a+b)}{\Gamma(a)}\right)^{1/b}.
\]

Since `exp(-s)<=1`, the shape-a gamma distribution function is bounded by `s^a/Gamma(a+1)`. Substitution gives BPC6.1 for every t>0, with

\[
 C_{a,b}=\frac{[\Gamma(a+b)/\Gamma(a)]^\kappa}
                   {\Gamma(a+1)}.
\]

A lower-tail probability does not itself pass directly through conditional expectation. The valid intermediate quantity is the convex positive-part function: for every u>0,

\[
 \mathbb E(u-L)_+
 \le\mathbb E(u-\ell)_+
 =\int_0^u\mathbb P(\ell<s)\,ds
 \le\frac{C_{a,b}}{\kappa+1}u^{\kappa+1}.
\]

The equality follows from Tonelli for a nonnegative integrand. For `u>t`, the left side is at least `(u-t) P(L<t)`. Minimizing the resulting bound in u gives `u=(kappa+1)t/kappa`, and hence

\[
 \mathbb P(L<t)
 \le C_{a,b}\left(\frac{\kappa+1}{\kappa}\right)^\kappa
                 t^\kappa.
\]

This proves the displayed endpoint estimate for the observed likelihood ratio. It remains valid after any of the stated common convolutions, because the same observation construction applies. Multiplication by M restores the unnormalized p-mass. If the coefficient-weighted measure Q satisfies `Q>=lambda q`, the event `{dQ/dp<t}` is contained, p-almost everywhere, in `{L<t/lambda}`, giving BPC6.3.

For `a=kappa b` and b tending to zero, the complete constant is

\[
 \frac{[\Gamma((\kappa+1)b)/\Gamma(\kappa b)]^\kappa}
      {\Gamma(\kappa b+1)}
 \left(\frac{\kappa+1}{\kappa}\right)^\kappa
 \longrightarrow1.
\]

It extends continuously over the compact interval `0<=b<=1/2`, so it has a finite bound depending only on kappa. When kappa=1,

\[
 C_{b,b}=\frac{\Gamma(2b)}{b\Gamma(b)^2}
         =\frac1{b B(b,b)}\le1,
\]

because `0<b<1/2` implies `(1-s)^(b-1)>=1` on `(0,1)` and therefore `B(b,b)>=int_0^1 s^(b-1)ds=1/b`. The optimization factor equals 2, proving the claimed uniform linear bound. Integrating a bound proportional to `t^kappa` against the inverse-moment layer weight at order kappa would encounter a logarithmic endpoint divergence; no endpoint moment follows or is asserted.

### SOURCE_AND_HYPOTHESIS_CHECKS

The new displayed gamma identities, asymptotic constants, convex positive-part inequality, optimization and measure-relative transfer were reconstructed above without an external source shortcut. The underlying gamma/Gaussian observation mechanism is explicit in the unchanged BPC1–BPC3 prefix. The transport-coefficient check uses the displayed BP3 multiplier identity in `bessel_potential_bridge.md`, source blob `ec1a7315d199f68aac831d57d81caf6d6eebdcc7`, with beta replaced by general m; it does not reuse any unproved physical flux estimate. Finite mass, singular spatial priors, lower coefficient positivity and all strict moment thresholds are retained. The full target and physical entropy/transport obligations remain unresolved by BPC5–BPC6.
