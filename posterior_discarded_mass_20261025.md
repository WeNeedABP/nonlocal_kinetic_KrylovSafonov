# Small discarded path mass has a small posterior-contamination set

Written by `/root/backward_coupling`, 2026-10-25. Status: complete auxiliary
measure lemma, author-checked; independent review requested. It is intended
for actual-history localization while retaining the original law's weak PDE.
It is not a projected occupation theorem.

## PDM1 — A radial posterior ratio is weak type for every base measure

Let mu,nu be finite positive Radon measures on R^N, with mu nonzero. Let A
be any invertible linear map, and let kappa:[0,infinity)->(0,infinity) be a
bounded continuously differentiable decreasing function, tending to zero
at infinity. Define

\[
 P_\mu(z)=\int\kappa(|A(z-y)|)d\mu(y),\qquad
 P_\nu(z)=\int\kappa(|A(z-y)|)d\nu(y).
\]

Then for every eta>0,

\[
 \boxed{\quad
 \mu\{z:P_\nu(z)>\eta P_\mu(z)\}
 \le C_N\eta^{-1}\nu(\mathbb R^N).
 \quad}
 \tag{PDM1.1}
\]

The constant does not depend on either measure, A, or kappa. No Lebesgue
density, doubling assumption, or integrability of kappa on R^N is required.

**Proof.** Push both measures forward by A, reducing to A=I. Layer cake gives

\[
 P_\nu(z)=\int_0^\infty[-\kappa'(rho)]\nu(B_\rho(z))d\rho,
\]

and the analogous identity for mu. Thus a strict posterior-ratio inequality
implies that some centered ball satisfies
`nu(B)>eta mu(B)`. It can be chosen closed: approximate the relevant open
ball from inside by closed balls and use the strict inequality.

On the portion of the bad set inside any fixed bounded ball, select one
such witnessing ball at each point. The Euclidean Besicovitch covering
theorem gives a countable selected cover with multiplicity at most C_N.
Consequently

\[
 \mu(E)\le\sum_i\mu(B_i)
 <\eta^{-1}\sum_i\nu(B_i)
 \le C_N\eta^{-1}\nu(\mathbb R^N).
\]

Exhaust the bad set by bounded portions. The posterior fields are continuous
because kappa is bounded and continuous and the measures are finite, so the
bad set is Borel. This proves PDM1.1.

The only external geometric input is the standard bounded-center
Besicovitch covering theorem, in exactly the form stated in D. H. Fremlin,
*Measure Theory*, results-only Chapter47, section472B, checked directly at
<https://www1.essex.ac.uk/maths/people/fremlin/chap47.ro.pdf> on2026-10-25.
It provides finitely many disjoint countable ball families covering a bounded
set of centers. The dimension-only multiplicity formulation is immediate.
The same form is independently stated in Alexis Michelat's ETH notes,
Theorem1.1.1, <https://metaphor.ethz.ch/x/2018/fs/401-4530-18L/Lecture_3.pdf>.
No differentiation theorem or uncentered maximal inequality is substituted.

## PDM2 — Application to the joint kinetic weight

Let N=2d and use JWP's weight

\[
 W_{r,\delta}(x-y,w-v)
 =c_m\delta^{-d}(1+|x-y|^2/\delta^2+|w-v|^2/r^2)^{-m}.
\]

The prefactor cancels in posterior ratios. PDM1 applies with
`A=diag(delta^(-1)I_d,r^(-1)I_d)` and
`kappa(rho)=(1+rho^2)^(-m)`, for every m>0. In particular its validity does
not require joint phase-space integrability, which JWP does not assume.
If `nu<=mu`, define the discarded fraction

\[
 e(x,v)=\frac{\int W(x-y,w-v)d\nu(y,w)}
              {\int W(x-y,w-v)d\mu(y,w)}.
\]

Then

\[
 \mu\{e>\eta\}\le C_{2d}\nu(\mathbb R^{2d})/\eta.
 \tag{PDM2.1}
\]

For `0<eta<1`, on its complement the retained mass `mu-good=mu-nu` satisfies
`P_(mu-good)>=(1-eta)P_mu`. Its normalized W-posterior differs from that of
mu by at most eta in total variation, using the convention
`TV(P,Q)=sup_B |P(B)-Q(B)|`. Indeed the full posterior is the convex mixture
of the retained and discarded posteriors, with discarded weight e.
Hence every posterior core fraction changes by at most eta there.

This is a weak estimate on the actual base measure mu. It is not an
unjustified strong L1 bound for the posterior ratio, and no reverse-column
estimate for a nonintegrable phase kernel is used.

## PDM3 — Adaptively selected nearby centers

Suppose a measurable center b=b(x,v), possibly selected through a path label,
satisfies `|b-v|<=A_0 r`. Uniformly in the receiver `(y,w)`,

\[
 C_{A_0}^{-1}W(x-y,w-v)
 \le W(x-y,w-b)\le C_{A_0}W(x-y,w-v),
 \tag{PDM3.1}
\]

where `C_(A_0)` depends only on A_0 and m. This follows from
`1+|z|^2+|a-d|^2` being comparable to `1+|z|^2+|a|^2` for `|d|<=A_0`.
Thus a discarded fraction greater than eta at b implies a discarded fraction
greater than `eta/C_(A_0)^2` at the actual velocity v. Therefore

\[
 \mu\{\text{discarded posterior fraction at }b>\eta\}
 \le C_{2d}C_{A_0}^2\nu(\mathbb R^{2d})/\eta.
 \tag{PDM3.2}
\]

The event may depend on the selected label. The right-side controlling event
at actual `(x,v)` does not, so the same bound holds on an augmented path
space whose phase marginal is mu. No pushforward density of b is needed.

## PDM4 — Actual time-integrated localization

Let mu_t be actual phase laws and nu_t<=mu_t the sublaws of histories to be
discarded, measurable in t. They may be defined by a past-dependent stopping
rule or by a complete-history event. Suppose

\[
 \int_0^T\nu_t(\mathbb R^{2d})dt\le\varepsilon T.
\]

Fix `0<eta<1` for the posterior-comparison assertions. Applying PDM2 or
PDM3 at each time and integrating gives an actual receiving-
path contamination time at most `C epsilon T/eta`. This remains valid if
r,delta are deterministic functions of t, since the constant is independent
of their values. It also holds for one chosen scale at a time in a
multiscale construction.

Outside that exceptional set, dropping the selected histories changes local
mass by at most a factor eta and every posterior core fraction by at most
eta. The PDE and generator may continue to be applied to the original law
mu_t. The retained sublaw is **not** claimed to satisfy a closed kinetic PDE
with a bounded killing source. This distinction matters for restrictions by
small-martingale excursions or other history events.

No estimate for a supremum over arbitrarily many distinct anisotropies or
for the union of all scale-dependent contamination events is asserted.
Such a use would require a separate counting or maximal theorem. The lemma
controls one specified posterior scale, or a deterministic time choice of
that scale, uniformly.
