# Independent reconstruction of regular and little-critical hyperplane exclusion

Date: 2026-10-27. Reviewer: `/root/final_actual_law`.
Verdict: **NO_GAP_FOUND in the stated proper geometric classes.** Neither
candidate establishes the regularity of the general measurable conditional
normal or center, or resolves the unrestricted Holder target.

## Frozen candidates and scope

- `regular_conditional_hyperplane_exclusion_20261027a.md` (RHE), final
  reviewed blob `61166efc0d4d9666c7e2b7170fdff03200d849e3`.
- `critical_modulus_conditional_hyperplane_exclusion_20261027a.md` (CHE),
  blob `c2b937db0c4377900be9f8954382ca8ccc81aa7e`.

The previous RHE blob `797cb98b9abf32b52e95511fbae1f8e2968d15cc`
left the positive initial-time cutoff implicit in its covariance-tail
section. The final version explicitly restricts that quantitative section
  to a fixed observation interval `[tau,T]`, `tau>0`, fixed position and
  velocity boxes, and a uniform PWI divergence budget for the COMPLETE
  stopped occupation, before restricting its estimate. This is the scope
reviewed here. Initial-time exhaustion gives qualitative statements, not
the same uniform power with a constant independent of tau.
CHE3's final scope clarification likewise applies its logarithmic rate
only on a fixed positive-time observation region, with PWI applied before
restriction; the earlier CHE blob was
`03262218844511c67be0c9bcd25953cd2c28eb05`.

The inherited inputs reconstructed in full were TVB
`terminal_velocity_barrier.md`, blob
`46ebd30b42b974c06cb65a1b933ec09c62d2e3bf`, and TNG
`terminal_nonlinear_graph_bound.md`, blob
`fcf2fc5957e6124e56b687d773763916b551e28f`.
PWI4a--PWI5 were separately checked against the local complete PWI note.
Only TVB1--TVB2 and TNG's actual-characteristic excursion argument are
needed for the new proofs; later Burgers or affine-graph extensions are
not hidden dependencies.

## 1. Past-measurable freezing is legitimate

For an actual predictable increment-even stable-comparable velocity
characteristic, the small-jump square-martingale estimate and large-jump
compensator bound imply, conditionally on any past time s,

    P(sup_[s,s+delta] |V_u-V_s|>R | F_s)
                                      <=C min(1,delta R^(-sigma)).

Integrating the exact transport gives

    P(|X_(s+delta)-X_s-delta V_s|>R | F_s)
                         <=C min(1,delta^(1+sigma) R^(-sigma)).

These inequalities do not require a Markov selection, a moment of the
untruncated large jumps, or independence of future accepted jumps from
the present state. Evenness is what removes each symmetric annular drift.

Fixing the terminal time t and conditioning at s=t-delta makes the
chosen normal n(t,X_s+delta V_s) and center c(t,X_s+delta V_s) measurable
past parameters. TVB's bounded smooth terminal supersolution is uniform
in every unit normal and real center, so it applies conditionally with
these choices. In particular, this is not the invalid substitution of
a center depending on X_t into an unconditional slab estimate. Arbitrary
Borel time dependence of n,c is harmless because their terminal time is
fixed throughout that one test.

On the compact target and the event that the transport error is at most
one, the frozen position lies in the larger position ball. The default
values outside that ball therefore create no retained target event.
The terminal velocity cutoff bounds the normal-freezing error by
`(B+1) omega(|Delta X|)`. No absolute bound on the center is necessary.

## 2. RHE exponents and finite resets

With `omega(R)=H R^eta`, choosing
`R=(r/((B+1)H))^(1/eta)` gives the two errors

    C r^(sigma a) delta^(-a),
    C H_*^(sigma/eta) delta^(1+sigma) r^(-sigma/eta).

For

    b=sigma(a+1/eta)/(1+sigma+a),
    zeta=sigma a(1+sigma-1/eta)/(1+sigma+a),

the choice delta=r^b makes both powers exactly zeta. Positivity is
equivalent to eta>1/(1+sigma). Enlarging H to at least one handles H=0
without dividing by zero. Large r are paid by the trivial bound one.

A fixed deterministic-rate q receiving-reset component can be suppressed
on the last window by the bounded no-reset likelihood. The no-reset
subprobability is exp(-q delta) times an actual law with the same original
stable bounds. Its reset complement costs at most q delta. This is a
change of law, not an independence assertion about the original velocity
component and the future reset clock. Since

    zeta/b <= a sigma/(a+1) < 1

for eta<=1, a<=1/2, sigma<2, this additional term is bounded by
q r^zeta. Its constant is not uniform as q tends to infinity.

Letting the tube radius decrease excludes any exact regular velocity
hyperplane, including a singular projected component whose conditional
velocity law is carried by it. Countable local covers and countable
compact/positive-time exhaustions preserve this zero-mass conclusion.

## 3. CHE's order of limits and logarithmic refinement

Write p=1+sigma. Choosing the excursion radius
`R=L delta^(p/sigma)` yields the valid radius-r tube estimate

    C [(r+(B+1)omega(L delta^(p/sigma)))
                            /delta^(1/sigma)]^(sigma a)
      +C L^(-sigma)+q delta.

First send r to zero with L,delta fixed, then delta to zero with L fixed,
and only then L to infinity. The identity

    omega(L delta^(p/sigma))/delta^(1/sigma)
      =L^(1/p) omega(L delta^(p/sigma))
                         /(L delta^(p/sigma))^(1/p)

proves vanishing under the little-critical assumption
`omega(R)=o(R^(1/p))`. There is no interchange of nonuniform limits.
The geometric requirement R<=1 eventually holds at every fixed L.
A nondecreasing enlargement of a little-critical modulus remains
little-critical, since sup_(u<=R) epsilon u^(1/p)<=epsilon R^(1/p).

For `omega(R)<=H R^(1/p) log(e/R)^(-gamma)`, the choices

    delta=r^(sigma/2),
    L=log(e/r)^b,       b=a p gamma/(p+a)

give normalized width at most
`r^(1/2)+C log(e/r)^(b/p-gamma)`. The two logarithmic exponents are

    sigma a(gamma-b/p)=sigma b
                       =sigma a p gamma/(p+a)=zeta_log>0.

The reset term is a power of r and is smaller at small r. The logarithm
of the excursion radius is comparable to log(e/r), because its leading
term is `(p/2)log(1/r)` and the log-log correction is lower order.
This verifies CHE2 without a temporal modulus or an assumption of
differentiability of the normal.

## 4. Conditional covariance tails and PWI

On a fixed stopped velocity box let E_kappa be the set where the ordinary
conditional velocity covariance has determinant below kappa. The
candidates explicitly assume a deterministic choice of unit normal and
conditional center with directional variance at most kappa^(1/d),
uniform regularity, and the same geometric bounds for all laws and kappa.
Chebyshev conditionally on (t,x), followed by the full-law tube estimate,
indeed gives

    mu(E_kappa)<=tube_error(r)+T kappa^(1/d)r^(-2).

For RHE, r=kappa^(1/[d(zeta+2)]) gives
`delta_0=zeta/[d(zeta+2)]` and tail C kappa^delta_0. PWI's
nondegenerate determinant-region bound then optimizes to the projected
volume exponent `delta_0/((d+1)delta_0+1)`.

For CHE, r=kappa^(1/(4d)) leaves the variance error
kappa^(1/(2d)), hence the logarithmic tail
`C log(e/kappa)^(-zeta_log)`. Choosing kappa=|E|^(1/2) in PWI's
split leaves its nondegenerate error C|E|^(1/(2(d+1))), which is
bounded by the same logarithmic modulus at small |E|. The Gaussian
weight in PWI is harmless on the fixed velocity box by the explicit
matrix inequality in PWI4a. The uniform divergence budget is required
and is explicitly retained.

For a uniform little-critical modulus with no stated rate, the same
ordered choices give a uniform qualitative tube modulus; choosing r
first and then kappa gives the qualitative determinant tail and PWI
uniform integrability. This remains a proper class with an added
uniform selection/regularity hypothesis.

## 5. Exact unresolved scope

Neither Lusin measurability nor the matrix singular-polar theorem supplies
a countable cover by normal/center fields having the stated moduli.
The pure critical power does not make this proof's normalized freezing
error vanish. The arbitrary measurable conditional hyperplane of PSH,
the arbitrary measurable exact partition of LSP, and the unrestricted
all-order Holder theorem therefore remain open after both accepted
auxiliary results.
