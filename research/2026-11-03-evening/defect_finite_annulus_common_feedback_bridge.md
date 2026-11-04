# Paying a common-feedback replacement on a finite annulus

Date: 2026-11-04. Author: `/root/defect`.
Status: complete auxiliary bridge; independent audit requested.
Abbreviation: CFB. This applies to the ACTUAL MRA/BMA approximants.
It constructs tagwise Markov mimics by finite-activity uniqueness,
pays a change to one common feedback by an explicit old-population
relative-entropy cost, and supplies its endpoint smoothing directly.
It does not invoke the classical HHC theorem for an unproved classical
backward function. The resulting closing criterion is not yet paid
by the normalized sharp-family estimates.

## CFB1. Exact finite-annulus hypothesis

Let `(I,X,V)` be an existing conservative actual law P on `[0,T]`, with
the initial binary tag retained, `X'=V`, no continuous velocity
martingale, and zero symmetric-truncation drift. Its even predictable
multiplier has the form

\[
 k_t(\omega,w)=a_0(t,w)+b_t(\omega,w),\quad
 0\le b_t(\omega,w)\le B1_S(w),\quad
 0<\lambda_0\le a_0\le\Lambda_0.                 \tag{CFB1}
\]

Here a_0 is deterministic, even, and Borel; S is a fixed symmetric
annulus with finite nu measure, `nu(dw)=|w|^(-d-sigma)dw`; and B is
finite. Write `Lambda_1=Lambda_0+B` and

\[
                         M=B\nu(S)<\infty.       \tag{CFB2}
\]

The full row is bounded between lambda_0 and Lambda_1. The original
predictable b may read the entire hidden past and I. A state-only
row is NOT assumed.

BMA fits CFB1 with its deterministic a_out and with S a fixed annulus
containing all redistributed output cubes; their lower and upper
radii are comparable to r and R. Thus `nu(S)<=C r^(-sigma)`.
MRA fits after taking a_0 equal to its outside constant off the annulus
and to lambda on the annulus, leaving a nonnegative finite remainder.

## CFB2. Tagwise conditional rows and literal Markov realization

Let `mu_i(t,dz)=P(I=i,Z_t in dz)` be the subprobability marginal and
`mu=mu_0+mu_1`. Let

\[
       \pi_i(t,z)=\frac{d\mu_i(t)}{d\mu(t)}(z),\qquad
       \pi_0+\pi_1=1\quad dt\,\mu\hbox{-a.e.}     \tag{CFB3}
\]

be joint time/state Radon--Nikodym versions. Conditioning the finite
annular measure `b_t(w)nu(dw)dt` on `(t,I,Z_t)` yields even Borel rows
b_i(t,z,w) with `0<=b_i<=B1_S`; put `k_i=a_0+b_i`. Conditional
expectations are only asserted `dt mu_i nu`-a.e. Fill the remaining
points with the baseline, preserving every bound and evenness.

One can obtain jointly Borel versions by taking the conditional
expectation of the bounded function b on the finite measure
`dt dP 1_S nu(dw)` relative to `(t,I,Z_t,w)`. Reflection symmetrization
preserves the represented compensator and all bounds. At deterministic
times, using Z_t or Z_(t-) gives the same dt occupation.

For each i, construct a time-inhomogeneous Markov law with row k_i by
the deterministic additive kinetic baseline a_0 plus an independent
Poisson proposal clock of rate M. Proposal marks have law
`1_S nu/nu(S)` and are accepted with probability `b_i(t,z,w)/B`.
Between proposals the additive baseline is retained. This is a literal
finite recursion, valid for Borel b_i, with finitely many proposals
on each finite horizon. It gives a measurable Markov transition law
and its actual stated compensator. If M=0 the construction is just
the baseline. Evenness cancels the finite-annular truncation drift.

The resulting law, started with the original conditional initial law
given I=i, has EXACTLY the original one-time marginals mu_i after
multiplying by the unchanged tag probability. The following direct
uniqueness proof is the reason this is legitimate here, unlike an
unrestricted rough infinite-activity Markovization.

Write S_(s,t) for the deterministic additive baseline semigroup and

\[
 (B_i(s)f)(x,v)=\int_S[f(x,v+w)-f(x,v)]b_i(s,x,v,w)\nu(dw).
                                                        \tag{CFB4}
\]

This is a bounded operator on bounded Borel tests with norm at most
2M. The old actual jump formula, applied to the baseline backward
test and then conditioned in its finite b term, gives the weak
variation-of-constants relation

\[
 \mu_i(t)f=\mu_i(0)S_{0,t}f+
                 \int_0^t\mu_i(s)B_i(s)S_{s,t}f\,ds.   \tag{CFB5}
\]

For a direct justification first take bounded smooth f and stop the
baseline backward test at `t-epsilon`. Its material identity cancels
the entire infinite-activity baseline. The only remaining integral
is B_i, bounded by `2M||f||_infty`; send epsilon to zero. Actual
stochastic continuity at deterministic times and the probability
baseline's continuity pay the terminal passage. Kinetic cutoffs or
direct bounded-test localization pay the transport term without a
full stable first moment. Bounded continuous f suffice to identify
the finite measures; the relation then extends by the corresponding
bounded kernel/measure identities. The explicitly constructed Markov
law satisfies the same relation.

Subtract any two such finite-measure solutions. Since B_i and the
baseline are bounded kernels, their signed difference eta obeys

\[
            \|\eta_t\|_{\rm TV}
                    \le 2M\int_0^t\|\eta_s\|_{\rm TV}ds.
                                                        \tag{CFB6}
\]

Gronwall proves equality of all one-time marginals. It is not claimed
that the original full path law equals its mimic. Mix the two Markov
laws with the original tag probabilities and call the resulting
tagged path law P^m. Its one-time tagged marginals, all current-phase
posteriors pi_i, and every one-time terminal-test loss equal those of
P. Conditional on the tag it is the displayed Markov law.

If the original finite-annular row has a bounded finite/Hilbert factor
representation, conditional expectation of its source factor preserves
that representation and its norm bound. This observation is useful for
BMA, but finite rank is not needed for CFB2--6 themselves.

## CFB3. One common feedback and its exact old-population cost

Define the common row

\[
 \bar k(t,z,w)=\pi_0(t,z)k_0(t,z,w)+\pi_1(t,z)k_1(t,z,w).
                                                        \tag{CFB7}
\]

Outside the chosen Radon--Nikodym full-measure set, choose any probabilities pi_i; the
displayed convex combination remains even and between the same bounds.
It equals a_0 off S and has a nonnegative remainder bounded by B.
The same finite-proposal construction therefore gives one common
state-feedback Markov law P^c, used from both unchanged tagged initial
laws. In P^c the future coefficient reads the current phase and time,
not the initial tag or a latent original path.

Finite-annulus jump Girsanov gives the path relative entropy in the
direction OLD TAGWISE MIMIC to COMMON FEEDBACK:

\[
 \begin{aligned}
 D(P^m\Vert P^c)
   &=\int_0^T\int\sum_i\pi_i(t,z)
        \int_S\left[k_i\log\frac{k_i}{\bar k}-k_i+\bar k\right]
                        \nu(dw)\,\mu(t,dz)dt\\
   &=\int_0^T\int\int_S
       \left[\sum_i\pi_i k_i\log k_i-\bar k\log\bar k\right]
                        \nu(dw)\,\mu(t,dz)dt.
 \end{aligned}                                          \tag{CFB8}
\]

Every occupation on the right is the paid OLD population. The equality
uses `sum pi_i k_i=bar k`. All likelihood ratios lie between fixed
positive constants and the changed mark set has finite activity.
Consequently the usual finite-count likelihood is a true probability
density on each finite horizon; its entropy is finite. The even
difference has zero truncation drift. Under this likelihood the stated
tagwise characteristics are obtained, and finite-proposal uniqueness
identifies P^m. No infinite-activity absolute-continuity assertion is
being made.

There is also an elementary optimality statement. For any other common
row q of the form CFB1 with the same baseline and bound B, the old expected
instantaneous likelihood cost is minimized pointwise at `q=bar k`.
The derivative of the sum of costs with respect to q is
`1-(sum pi_i k_i)/q`, and its unique minimum is the arithmetic mean.
Thus CFB8 is the minimal full-path relative entropy among these common
state-feedback replacements, with the old P^m fixed.

The convex function h(a)=a log a has second derivative 1/a. Hence the
integrand in CFB8 has the quantitative two-sided bound

\[
 \frac{\pi_0\pi_1}{2\Lambda_1}|k_1-k_0|^2
 \le\sum_i\pi_i h(k_i)-h(\bar k)
 \le\frac{\pi_0\pi_1}{2\lambda_0}|k_1-k_0|^2.
                                                        \tag{CFB9}
\]

Define the exact row-contrast quantity

\[
 \mathcal A=\int_0^T\int\pi_0\pi_1
                  \int_S|k_1-k_0|^2\nu(dw)\,\mu(t,dz)dt.
                                                        \tag{CFB10}
\]

Then `D(P^m||P^c)` is comparable to A with the constants in CFB9.
The simpler sufficient bound is

\[
 D(P^m\Vert P^c)\le\frac{B^2\nu(S)}{2\lambda_0}\mathcal R,
 \qquad
 \mathcal R=\int_0^T E_P\operatorname{Var}(I\mid Z_t)dt.
                                                        \tag{CFB11}
\]

Here `|k_1-k_0|=|b_1-b_0|<=B`. If B is structural, this is
`D<=C M R`. It charges ambiguity at the SAME current phase together
with the actual mark-dependent difference of the two conditional
rows. Small phase risk alone is insufficient unless its rate-weighted
size is controlled.

## CFB4. Paid endpoint and path-cylinder transfers

Use the total-variation convention `TV(P,Q)=sup_A|P(A)-Q(A)|`.
Pinsker and CFB8--11 give

\[
  \operatorname{TV}(P^m,P^c)
       \le\sqrt{\tfrac12D(P^m\Vert P^c)}
       \le C\sqrt{\mathcal A}\le C\sqrt{M\mathcal R}.
                                                        \tag{CFB12}
\]

This pays every bounded path-cylinder loss under these two constructed
laws. The old original P need not equal P^m as a path law, so only
one-time marginal consequences transfer from P without an additional
argument. In particular, for any common Borel `F:phase->[0,1]`,

\[
 \left|E_{P^c}|F(Z_T)-I|-E_P|F(Z_T)-I|\right|
                         \le C\sqrt{\mathcal A}.
                                                        \tag{CFB13}
\]

For any independent spatial observation W,

\[
 E_P\operatorname{Var}(I\mid Z_t)
       \le E_P\operatorname{Var}(I\mid X_t+W),          \tag{CFB14}
\]

by conditional-variance/data-processing, since the noisy observation
is obtained from the phase by an independent kernel. Thus a SAME-law
integrated copied risk is a sufficient input to CFB11. Neither the
copied posterior nor an original rough field is evaluated at a changed
population without this explicit charge.

## CFB5. Common-feedback endpoint smoothing needs no classical theorem

The common Markov law P^c is the deterministic additive baseline plus
the finite extra proposal mechanism. Its bounded backward expectation
need not be asserted classical. Its dependence on the INITIAL phase
can instead be estimated by conditioning on the first potential
proposal time, an independent exponential variable of rate M.

First record the baseline estimate. If `q=1+sigma`,

\[
 d_{\rm kin}(z,z')=|v-v'|+|x-x'|^{1/q},\qquad
                       0<\gamma<\min\{1,\sigma\},
\]

then the deterministic additive baseline satisfies

\[
 \operatorname{TV}(S_{0,s}(z,\cdot),S_{0,s}(z',\cdot))
    \le C\min\{1,|x-x'|s^{-q/\sigma}
                         +|v-v'|s^{-1/\sigma}\}
    \le C_\gamma d_{\rm kin}(z,z')^\gamma s^{-\gamma/\sigma}.
                                                        \tag{CFB15}
\]

Here is a self-contained way to pay the only smoothing input. Split
the baseline into the constant isotropic lambda_0 stable noise and
an independent deterministic remainder. Convolution by the latter
cannot increase total variation. The former kinetic density scales
from unit time with spatial width `s^(q/sigma)` and velocity width
`s^(1/sigma)`. Its unit density has integrable first derivatives:
represent the stable velocity as Brownian motion subordinated by a
positive `sigma/2`-stable clock. Conditional on the clock, its kinetic
endpoint is Gaussian. Two separated physical subintervals, for example
`[0,1/4]` and `[3/4,1]`, give a covariance lower bound by a structural
constant times the minimum of their two clock increments, times the
identity in phase dimension. This follows by averaging the uniformly
positive Gram matrix of the two vectors `(1-u,1)` over those separated
intervals. All inverse moments of these positive clock increments are
finite: the Laplace representation of `x^(-p)` and
`E exp(-s Delta)=exp(-c s^(sigma/2))` gives the convergent integral.
The conditional Gaussian first-derivative L1 bound can therefore be
averaged. Translation and kinetic scaling prove the first inequality
in CFB15. The initial shear adds `s(v-v')` to the position shift,
whose cost is another `|v-v'|s^(-1/sigma)`.

For the second inequality, if `a=d_kin/s^(1/sigma)<=1`, its two
terms are bounded by `a^q+a<=2a^gamma`; if a>1 the probability bound
is already enough. All constants are structural and independent of
the baseline's upper-row complexity, r, R, and the number of factors.

Let `P^c_(s,T)` be the actual common Markov transition. At a potential
proposal at time s, let Q_s be its accept/reject Markov kernel. For
`0<=F<=1`, first-proposal conditioning gives the exact identity

\[
 P^c_{0,T}F
     =e^{-MT}S_{0,T}F+
       \int_0^T Me^{-Ms}S_{0,s}\big(Q_sP^c_{s,T}F\big)ds.
                                                        \tag{CFB16}
\]

The function inside S is merely bounded between zero and one, which
is sufficient for CFB15. Thus

\[
 \boxed{\quad
 |P^c_{0,T}F(z)-P^c_{0,T}F(z')|
 \le C_\gamma d_{\rm kin}(z,z')^\gamma
                 [T^{-\gamma/\sigma}+M^{\gamma/\sigma}].
 \quad}                                                 \tag{CFB17}
\]

Indeed the proposal integral is bounded by
`M^(gamma/sigma) integral_0^infinity exp(-u)u^(-gamma/sigma)du`,
finite because gamma<sigma. The M=0 case is read directly from the
baseline. This polynomial cost is sharper than a no-proposal lower
minorization. It relies only on this finite-proposal construction,
not on an arbitrary rough-row semigroup's regularity or HHC's
classical-solution interface.

## CFB6. A fully actual closing criterion

Suppose now that `P(I=0)=P(I=1)=1/2`. Let the two conditional initial
phase laws admit a coupling with

\[
             m_\gamma=E\,d_{\rm kin}(Z_0^0,Z_0^1)^\gamma.
                                                        \tag{CFB18}
\]

Let `e=E_P|F(Z_T)-I|` for a common `[0,1]` terminal test. Its
conditional terminal gap under P, and hence under P^m, is exactly
`1-2e`. Use CFB13 to change to P^c and CFB17 on the coupled initial
phases. This proves

\[
 \boxed{\quad
 1-2e\le
 C_\gamma m_\gamma[T^{-\gamma/\sigma}+M^{\gamma/\sigma}]
                  +2\sqrt{\tfrac12D(P^m\Vert P^c)}
 \le C_\gamma m_\gamma[T^{-\gamma/\sigma}+M^{\gamma/\sigma}]
                  +C\sqrt{\mathcal A}
 \le C_\gamma m_\gamma[T^{-\gamma/\sigma}+M^{\gamma/\sigma}]
                  +C\sqrt{M\mathcal R}.
 \quad}                                                 \tag{CFB19}
\]

This is a genuine criterion on an existing history-dependent law,
with the entire common-feedback construction and endpoint interface
paid. In particular, if the first term is at most a fixed number
below one and e is small enough, its conditional row-contrast action
A cannot tend to zero. The sharper exact action in CFB8/10 may be
smaller than the crude `M R` bound; it must not be replaced by the
crude bound when a useful cancellation or row agreement is available.

## CFB7. What BMA plus the current spatial trace actually supplies

At fixed T and the current constructive BMA tolerance kappa,

\[
 r=\kappa^{1/(2-\sigma)},\qquad
 M\le C r^{-\sigma}=C\kappa^{-\sigma/(2-\sigma)}.
                                                        \tag{CFB20}
\]

For a spatial Gaussian observation of width a, the actual weak
approximation and GRB/UCT give on their OWN original populations

\[
 \mathcal R\le C\left[\omega(\log(1/a))
                                   +\kappa(1+a^{-2})\right],
                                                        \tag{CFB21}
\]

within the admitted alpha logarithmic range and with the same fixed
time interval. The source function omega is the inherited logarithmic
trace modulus, not a power of a. BMA also pays the one-time terminal
test by its explicit `C(1+||D^2F||_infty)kappa` error. All these
transfers precede CFB's tagwise mimic and common-feedback replacement.

The displayed upper bound for `M R` is

\[
 C\kappa^{-\sigma/(2-\sigma)}
       [\omega(\log(1/a))+\kappa(1+a^{-2})].             \tag{CFB22}
\]

This estimate cannot be made small by the currently available choices
while kappa tends to zero. Even requiring the approximation term
`kappa a^(-2)` merely to stay bounded forces
`log(1/a)<=\tfrac12 log(1/kappa)+O(1)`. On that range the guaranteed
omega decays only as an inverse power of `log(1/kappa)`, with the
stated additional original-law logarithm. Multiplication by the
negative power of kappa in CFB22 defeats that bound. The admissible
alpha range cannot improve this upper estimate; restricting it only
makes the available range shorter.

This is a failure of these PARTICULAR guaranteed estimates to close
CFB19, not a lower bound on the actual sharp-family action A or a
counterexample to the target. Exponentially close initial anchors
could pay the polynomial first term in CFB19, but do not themselves
pay A. A new actual estimate of the ambiguity-weighted mark contrast
CFB10, or a stronger receiving trace that pays it, is needed.

## Provenance and scope checks

MRA `defect_actual_mark_redistribution_finite_factor.md`, frozen
`14319b113e33e0dbd4cd4b70d0e16f0628aa5dec`, and BMA
`root_barycentric_mark_approximation.md` supply the actual finite-
annular approximants. No original rough field is declared harmonic
under those laws. PEA/HHC factor constants are not used in CFB17 or
silently made uniform.

The summary's ABR/MSO entries and
`research/2026-11-01-window/root_markov_mimicking_source_check.md`
warn that arbitrary rough infinite-activity superposition does not
automatically give a Markov mimic. CFB stays inside the special
bounded finite-activity perturbation for which the literal recursion
and CFB5--6 prove the needed uniqueness. It does not repair that
general missing hypothesis.

The stable Gaussian-mixture smoothing argument is the same elementary
constant-channel input reconstructed in the earlier additive-kernel
audits; the new use is the first-proposal endpoint estimate and its
combination with the exact same-population common-feedback KL cost.
No external regularity theorem, unproved common state feedback, or
unobserved-density estimate is imported. The exact unrestricted
target remains unresolved.
