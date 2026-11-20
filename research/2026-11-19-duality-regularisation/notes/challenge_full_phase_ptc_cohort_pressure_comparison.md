# Full birth-phase PTC: a propagated density ceiling and the exact pressure comparison

Date: 19 November 2026 UTC. Author: `/root/regularisation_challenge`.

Status: proved auxiliary conditional-tail calculation and an algebraic
limitation of the proposed chronological pressure improvement. Independent
audit requested. No new projected density or Hölder theorem is claimed.

This follows the request to use the complete PTC information on
`(X_birth,V_birth)`, rather than only velocity-cell masses. The resulting
pressure exponent improves the previous velocity-only calculation, but
the SAME full-PTC premise already gives a stronger direct bound. Keeping
that comparison prevents a false bootstrap of the birth exponent.

Exact inputs read in full:

- PTC, `../../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`;
- the new killed-cohort theorem
  `challenge_large_mark_killing_relative_gap_and_affine_pressure.md`,
  blob `53f86b5832e0701e60a8f23cdbc1385388faf3ae`, covered by the
  independent audits `b414519d473f8a3444a11af50136d993164fbe8f` and
  `e28ae5b36406a2226ad0ba921389c1f458e4b2d0`;
- the preceding exact immutable-label tensor calculation
  `challenge_birth_cell_pressure_and_frostman_threshold.md`,
  blob `67a0b75eb62f1d68c336b6ee040753a95e18a5e8`;
- historical RFA,
  `../../2026-11-10-transport/notes/replicated_frostman_array_and_full_signed_current.md`,
  blob `3da73618f27b9ac7c6d38ca000e4152c2ed4ce65`, which supplies a
  different frozen-current diagnostic obeying every sublinear projected
  Frostman bound, but no positive-age native history;
- PFC v2,
  `../../2026-11-14-continuation/notes/projected_frostman_carrier_sobolev_gain.md`,
  blob `39a3baa2c6322da24ab522acdcb4b3312ed6f5dc`, whose positive Sobolev
  gain requires an additional mixed spatial/velocity carrier norm.

Neither RFA nor PFC is used as a substitute for the actual conditional
calculation below. Their precise scopes rule out calling a global
projection bound an exact-position conditional bound or a mixed norm.

## 1. A same-history Gaussian observation bound

Let an original even kinetic law run on `[s,s+h]`, with its original
predictable multiplier in `[lambda,Lambda]`. No Markov assumption or
finite initial velocity moment is needed here. Put

    epsilon=h^(1/sigma), delta>=h epsilon, tau=t-s,
    L_tau=X_s+tau V_s,
    E_tau=X_t-X_s-tau V_s.

The original stable upper bound gives, conditionally on the complete
history at s,

    P(sup_(s<=u<=s+h)|V_u-V_s|>R | F_s)
                                  <=C min(1,h R^(-sigma)).       (P1)

For completeness, split actual marks at R. A mark above a fixed fraction
of R has probability at most `C h R^(-sigma)`. On its complement the
centered small-mark martingale has quadratic variation at most
`C h R^(2-sigma)`. The maximal L2 inequality gives the same probability
bound. Increment evenness supplies the zero truncation drift. This is a
conditional assertion about the existing marked history, not a new
comparison process.

Since `|E_tau|<=h sup|V_u-V_s|`, (P1) implies

    P(|E_tau|>r | F_s)
             <=C min(1,h^(1+sigma)r^(-sigma))
             <=C min(1,(delta/r)^sigma).                       (P2)

Let `G_delta` be the spatial Gaussian with covariance `delta^2 I`. For
each fixed past history, write `D=|y-L_tau|`. On `|E_tau|<=D/2`, the
Gaussian is at most `C delta^(-d)exp[-D^2/(8delta^2)]`; on the remaining
event its supremum and (P2) apply. Thus

    E[G_delta(y-X_t)|F_s]
       <=C delta^(-d) min(1,(delta/|y-L_tau|)^sigma).              (P3)

The value at zero distance is one. This kernel need not be integrable
against Lebesgue measure when `sigma<=d`; it will be integrated against
the projected birth measure. No unjustified isotropic heat-kernel upper
bound is asserted.

For every bounded nonnegative PAST weight Z, the left side may be
multiplied by Z before averaging. The same upper bound also applies to
any honest alive submeasure of that original cohort, because its alive
indicator is at most one. No future-survival conditional law is used.

## 2. PTC pays the apparently nonintegrable observation kernel

Assume that the birth law has the projected bound

    mu_s{|X_s+tau V_s-y|<=r}<=C_F M r^beta,
    0<r<=1, all y, all 0<=tau<=h,                              (P4)

where `0<beta<min(1,sigma)`. The mass M on the right is the original
incoming mass used in the projection estimate, not a rare-output mass.

PTC supplies (P4) after a fixed positive original age. Indeed the scalar
projection `e.X_s+tau e.V_s` has the deterministic focal clock

    int_0^s |tau+s-u|^sigma du >=s^(sigma+1)/(sigma+1).

For `s>=s0>0`, the PTC constant is therefore uniform in small h and tau.
A Euclidean ball is contained in any one of these scalar slabs. The PTC
exponent can be decreased so that beta is strictly below sigma, which is
the condition needed in the following dyadic sum.

Integrating (P3) against (P4), split into the ball of radius delta,
annuli of radii `2^k delta<=1`, and the remaining tail. The first part is
`C_F M delta^beta`; each annulus contributes at most

    C_F M delta^beta 2^(k(beta-sigma)).

The series converges. The far tail is at most `C M delta^sigma`, which
is smaller than `C M delta^beta` for delta<=1. Hence the full or honest
alive Gaussian-observed density obeys

    rho_delta(t,y)<=C C_F M delta^(beta-d),
                                  s<=t<=s+h.                  (P5)

The same estimate holds for every additional past-labeled submeasure,
with the SAME original M on the right. It does not acquire the label's
smaller mass without an additional conditional hypothesis.

The immediate time-retaining consequence, for any `p>=1`, is

    int_s^(s+h) int rho_delta^p
       <=C_p C_F^(p-1) M^p h delta^(-(d-beta)(p-1)).              (P6)

This estimate follows from the pointwise ceiling and the true total
occupation mass at most hM. It neither proves a density before Gaussian
smoothing nor changes beta. At positive original times, the direct
current-time PTC estimate already implies a bound of this form. The
conditional calculation above records explicitly how the birth focal
projection and the original recent displacement fit together.

## 3. Full phase cells and the paid immutable-label pressure

Now specialize to the SAME honest large-mark-killed cohort as in the
preceding notes, with cutoff `R epsilon`, `h=epsilon^sigma`, and
`delta=kappa h epsilon` for fixed structural kappa. Restrict the incoming
birth velocities to a fixed past set `|V_s|<=R0`. Partition birth
velocities into epsilon cubes with centers B=b_j, and retain these labels
throughout the alive evolution. The preceding exact tensor argument pays
all endpoints, true prekill sources, and the discrepancy between B and
the actual current velocity. It gives

    int_s^(s+h) int rho^((d+1)/d)
       [det(Cov(B|t,y)+epsilon^2 I)]^(1/d)
                                      <=C M^((d+1)/d).         (P7)

Its error current is still
`E[alive a_i(B)(B-V_t)G_delta(y-X_t)]`; its divergence is bounded using
`h epsilon/delta`, not set to zero. This is exactly the immutable-label
pressure theorem, not a replacement by the current covariance.

The full phase partition also has a literal birth-mass gain. Split birth
positions into delta cubes as well. Every phase cell lies in a spatial
slab of width `C delta`, so its mass is at most `C M delta^beta`, rather
than only `C M epsilon^beta` from a velocity cell. Summing the individual
cell bounds therefore yields

    sum_(position,velocity cells) int_I rho_cell^((d+1)/d)
          <=C M^((d+1)/d)epsilon^(-1)delta^(beta/d),             (P8)

on `I=[s+h/2,s+h]`. Each is a genuine past cohort; the same actual alive
record is retained. This is a valid diagonal gain, but summing its output
densities still requires a cross-cell estimate.

A particularly direct cross-cell estimate avoids an artificial compact
cutoff on the small-jump displacement. Let rho_j be the current noisy
density of one velocity-labeled submeasure. By (P5),

    rho_j(t,y)<=C M delta^(beta-d)                             (P9)

for every j. Put `C_+=Cov(B|t,y)+epsilon^2 I`. At least half the conditional
mass lies in its radius-sqrt(2d) covariance ellipsoid. The number of
epsilon-grid centers in that ellipsoid is at most
`C epsilon^(-d)(det C_+)^(1/2)`. Combining this count with (P9) gives

    rho<=C M delta^(beta-d)epsilon^(-d)(det C_+)^(1/2).

Thus

    (det C_+)^(1/d)
        >=c M^(-2/d)delta^(2-2beta/d)epsilon^2 rho^(2/d).

Substitution into (P7) proves the complete cross-cell estimate

    int_I int rho^(1+3/d)
        <=C M^(1+3/d)delta^(-2+2beta/d)epsilon^(-2).            (P10)

Interpolating with `int_I rho<=hM` gives

    int_I int rho^(1+1/d)
       <=C M^(1+1/d) h^(2/3)delta^(-2/3+2beta/(3d))
                                                   epsilon^(-2/3)
       <=C M^(1+1/d)
                     epsilon^(-(4-2(1+sigma)beta/d)/3).        (P11)

Relative to the earlier velocity-only interpolation, beta is effectively
replaced by `(1+sigma)beta`. The comparison with Gaussian smoothing alone
would therefore change its formal threshold to

                         (1+sigma)beta>d/2.

That is not the appropriate comparison once the full-PTC premise has
been used: (P6) is already available from exactly that premise.

## 4. The same-premise comparison defeats the proposed bootstrap

At `p=1+1/d`, (P6) is

    int_I int rho^(1+1/d)
       <=C M^(1+1/d)h delta^(-1+beta/d)
       <=C M^(1+1/d)epsilon^(-1+(1+sigma)beta/d).                 (P12)

The ratio of the upper bound (P11) to (P12) is a constant times

                      epsilon^(-[1+(1+sigma)beta/d]/3),

which diverges as epsilon decreases. The pressure interpolation is
therefore strictly weaker than the direct same-premise estimate.
At the larger exponent `1+3/d`, the ratio of (P10) to the direct (P6)
is `epsilon^(-1-(1+sigma)beta/d)`, also unfavorable. Interpolation between
these bounds cannot produce an improved Frostman exponent.

The temporal normalization must also be retained. Covering a fixed
positive-length physical interval by h-sized cohorts incurs order `1/h`
birth faces. Multiplying both (P11) and (P12) by that factor leaves the
same unfavorable ratio. In particular the total epsilon exponent from
(P11) is `sigma+(4-2(1+sigma)beta/d)/3`; it is NOT
`(sigma+4-2(1+sigma)beta/d)/3`. Moving sigma inside that denominator would
create a spurious chronological gain.

Finally, (P10)--(P12) are time-retaining occupation estimates. No fixed
terminal projection bound with a stronger exponent follows merely by
dividing an integral by its time length. A terminal event is not a past
cohort, and generic displacement tails have to be paid before using it.
The conditional calculation (P1)--(P6), applied with a smaller recent h,
recovers precisely the existing beta projection ceiling and does not
bootstrap it. Nothing in the displayed pressure bounds improves that
ceiling even at the occupation level.

## 5. Scope and next executable opening

The birth-phase information does give a stronger diagonal cell mass and
an exact same-history observation bound. But its new pressure exponent
does not improve the other consequence of the same information. This is
an obstruction to this particular proposed bootstrap, not an obstruction
to the target or to a more signed chronological argument.

The lost information is explicit: the tensor proof pays the label/current
discrepancy by total variation, and the ellipsoid estimate uses only a
scalar upper bound on each output-labeled density. A closing argument
would need additional original-history structure that survives both
operations, or a source-sensitive relation between fine spatial density
and conditional velocity spread. The bounded density-relative entropy
and the Student observation's conditional moment calculations are
different possible interfaces. Their physical currents and any terminal
conversion must remain on the same actual law.
