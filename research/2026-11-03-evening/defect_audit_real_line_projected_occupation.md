# Independent audit of the real-line and outgoing-coordinate occupation obstruction

Date: 2026-11-03. Auditor: `/root/defect`.
Candidate: `comm_real_line_nonkinetic_occupation_obstruction.md`,
frozen blob `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7` (RLO).
Inherited input read directly: `../2026-10-28/AUDIT.md`, frozen
`f86094a120c644f80c6bcbe84bd4f91f9aacf408`, especially all of Section 6.

Verdict: **NO_GAP_FOUND** in RLO1--5 with the stated finite-shell
invariant-measure construction as inherited input. The real-line
construction and kinetic embedding are reconstructed below. This is an
internal mathematical audit, not formal verification or a resolution
of the original classical regularity problem.

## 1. What is inherited and what is newly established

The inherited circle proof supplies the finite disjoint-shell smooth
rows k_N, their invariant probabilities mu_N, a lacunary singular weak
limit mu, and uniform convergence of their smooth test generators with
tail cost `sum_(j>N) n_j^(sigma-2)`. That proof explicitly excluded a
real-line lift from its earlier theorem. RLO correctly supplies a new
REAL path construction before any limit; it does not enlarge the old
circle theorem by merely identifying quotient states.

For each finite N, outside finitely many positive-radius shells the
kernel is additive. The finite-shell difference is a bounded finite-rate
perturbation and has a direct proposal/acceptance construction. Reserving
the fixed channel J on `P<|w|<2P` keeps all densities nonnegative and
leaves residual lower ellipticity. Its real increments, not just their
circle projection, are retained.

## 2. Real tightness and the joint limiting generator

The conditional maximal estimate

    P(sup_(u<=h)|V_(tau+u)-V_tau|>r | F_tau)
        <= C h r^(-sigma)

follows uniformly in N by splitting at r/2. The probability of a larger
jump is bounded by its actual upper compensator; the remaining centered
small-jump martingale has conditional bracket at most
`C h r^(2-sigma)`. Evenness makes the annular truncation drift zero.
This argument does not require an integrable large-jump first moment
when sigma<=1.

Compact initial representatives, compact containment, and this estimate
give real-path Aldous tightness. The flag's finite constant rate supplies
the same joint criterion. A diagonal extraction on bounded horizons
therefore gives an actual real joint cadlag law.

For a smooth compactly supported test of (v,flag), the joint generator
has a non-flipping part with density k_N nu-J and a flipping part J.
The tail estimate applies to each flag component. Every finite generator
is continuous and bounded, and their uniform limit is continuous and
bounded. Consequently the martingale identities pass through the path
limit using deterministic continuity times and bounded past tests.
Uniform generator convergence is essential here; weak convergence is
not being applied directly to a rough limiting coefficient.

The joint generator identifies the actual marked jump compensator,
including `J(w)dw dt` on flag-changing jumps. Localized coordinate and
quadratic tests identify zero symmetric-truncation drift and the stated
jump characteristics. No continuous covariance can appear: uniformly
in N its possible small-jump source is bounded by `C r^(2-sigma)`, which
vanishes as r tends to zero. The assertion is a martingale-problem law;
it does not assert integrability of V itself at orders where stable
large jumps have no first moment.

The finite-N projected one-time marginals are mu_N. The real-to-circle
projection is continuous, and the maximal estimate gives stochastic
continuity. Thus the limiting projected marginal is mu at every
deterministic time. Fubini, followed by a countable exhaustion of the
half-line, gives a pathwise zero occupation integral outside the periodic
carrier B. No closedness of B is needed.

## 3. The compact real initial law after the true reset

Let S be the first actual flag flip. Its constant predictable rate q
gives exponential survival and finite mean. Compensation at that first
flip gives a Haar law for `V_S mod P`: for bounded periodic g, the
integral of `g(v+w)` against J is exactly q times its Haar mean.

The integer M=floor(V_S/P) is measurable at S. Thus
`W_t=V_(S+t)-PM` starts from a genuinely uniform REAL variable on
`[0,P)`. Periodicity of the original row permits the random recentering.
For each integer m, use the translated test phi(v-Pm) after S on the
event {M=m}; its supremum norm, derivative norms and generator bound are
uniform in m. Optional sampling with bounded approximations to S and
then summation over m proves the martingale identities for W. There is
no assumption of a Markov or strong Markov property.

The carrier property is already pathwise on the entire half-line, so it
also holds on every random interval [S,S+T]. Periodicity preserves it
under the integer recentering. The initial Haar source is outside the
null carrier almost surely; this is consistent with a time-occupation
assertion, which does not constrain the single time zero.

## 4. Gluing on exact occupation carriers

Since the carrier A is Haar-null, averaging translates gives a theta
with `mu_theta(A)=0`. The translated real construction therefore has
zero occupation in the first carrier and full occupation in its own
translated carrier. Removing the first carrier makes the two Borel
sets disjoint without losing time mass.

The pointwise row glued from k_infty on the first carrier and its
translate on the complement retains Borel measurability, periodicity,
increment evenness and the original bounds. Under each already
constructed law the generator is changed only on a set of zero actual
time occupation. All martingale identities survive. In particular, the
order is: continuous-generator path construction, exact carrier
identification, then Borel gluing. A weak passage through the glued row
is neither asserted nor needed.

A bounded portion of a null carrier has positive occupation by monotone
exhaustion. Hence one real law already refutes a universal positive-power
Lebesgue small-set occupation estimate in this unrestricted martingale-
law scope, even with the compact initial uniform density.

## 5. Exact kinetic embedding and the scope boundary

For a fixed future T and a buffered interval t<=T_0<T, let
`h=T-t`, `q'(t)=h^sigma`. Starting from V_0=0 and X_0=Y_0, put

    dV_t=h(t)^(-1)dY_(q(t)),
    X_t=Y_(q(t))-h(t)V_t.

The integrand is bounded on the asserted interval. The product rule
cancels every jump in X and gives exactly `dX=V dt`. Under `j=h w`,
the time/mark density is

    h^sigma |h w|^(-1-sigma) h dw
         = |w|^(-1-sigma)dw.

The resulting actual common state row is therefore
`khat(x+h v,h w)`, with the original lambda, Lambda and evenness.
Symmetric truncation is preserved. The projected coordinate is exactly
`X_t+(T-t)V_t=Y_(q(t))`; the clock has bounded positive derivative on
the buffer, so its two projected occupation carriers remain null and
disjoint. Both laws start from the same compact X source and V_0=0.

This rules out the proposed generic outgoing-coordinate Krylov shortcut
even after requiring one common physical kinetic row. It makes no
claim that actual X-time occupation is singular. It also does not
construct one common classical near-binary profile, opposite initial
values of such a profile, a prescribed common Markov selection, or the
normalized sharp-failure package. Those limitations are explicit and
essential; the unrestricted target is not refuted.
