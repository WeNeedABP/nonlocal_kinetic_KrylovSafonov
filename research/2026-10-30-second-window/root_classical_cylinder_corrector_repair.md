# Classical-cylinder repair of the bounded path-corrector construction

Date: 2026-10-30. Author: `/root`.
Status: complete proposed repair, independent audit requested.

## PCR1. The material input correction

The authoritative ancient sharp U_alpha is CONTINUOUS, not known to be
classical. MRP1 and MRP5 explicitly say this, and permit a continuous
martingale part of U_alpha evaluated along its realized physical law.
The earlier PMC1 claim of a compact C2 norm of U_alpha was unsupported.
The repair below never differentiates U_alpha. It uses a SEPARATE
classical approximation for the finite-cutoff construction and keeps
the original U_alpha for its sharp classifier.

Sources read in full:

- `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
  MRP2--5, Git blob `24bf43568433987c8b6f000bae1ca60d227d8b25`.
- `../2026-10-28-continuation/row_original_classical_martingale_realization.md`,
  ROR1--5, Git blob `e1d7c45d9de47a7899638bd64c6e40d005e209c3`.

Only the approximation/realization statements of those sources are used;
ROR's additional row-window hypothesis is not needed in the unrestricted
application. Its elementary cutoff of the retained original classical
sequence supplies the same approximation data without a row constraint.

Fix T, the inherited beta moment, and 0<alpha<beta/8. All constants
below may depend on T and structural data, but not on the bounded payoff.

## PCR2. Classical approximations with an exact pointwise bounded residual

MRP2's smooth bounded realizations, or ROR2's cutoff of the retained
original classical sequence, give growing R_j and globally bounded
classical fields W_j, with appropriate fixed-factor cylinder margins,
such that

    sup_(t<=T, |x|,|v|<=2R_j)|W_j(t,x,v)-U_alpha(t,x,v)|<=epsilon_j,
    ||W_j||_infinity<=C_T(1+R_j)^alpha,
    epsilon_j ->0.                                      (PCR1)

On the smaller region |x|,|v|<=R_j the two classical Pucci inequalities
have residual H_j->0. Time reflection and the small shift before the
ancient cap are the same as in MRP/ROR. Enlarge the approximation and
tail-cutoff cylinders by fixed factors to leave the receiving margins
in PCR1. No sharp Holder modulus for W_j is asserted.

One may choose a Borel even row k_j in [lambda,Lambda] with

    A^(k_j) W_j=h_j,       |h_j|<=H_j                    (PCR2)

POINTWISE on the stopping region. To see this without an exceptional-
base occupation assumption, let L_-W_j and L_+W_j be the lower and
upper extremal jump operators. Their extremal rows choose lambda or
Lambda according to the sign of the centered difference. Project the
required negative transport derivative onto [L_-W_j,L_+W_j], then
interpolate these two rows to realize that projected number. If the
interval has zero length choose either row. The projection error is
h_j. The signs of transport are those of the reflected forward
generator; the interval construction works with that required value.
All these choices are measurable and increment even.

The smooth viscosity inequalities give these pointwise classical
interval bounds. For the ROR original-classical alternative, the bounded
classical tail cutoff has continuous extremal operators on each inner
compact: bounded local Hessians dominate small marks and the global
bounded field dominates large marks. Its transport derivative is also
continuous. Hence interval inequalities initially holding almost
everywhere extend to every base. The tail error is already included
in H_j. Extend k_j by a fixed admissible even row outside the region.

This explicit row choice is useful because the reference process below
has only finitely many jumps. It need not avoid arbitrary Lebesgue-null
base sets, and no such occupation claim is being used.

## PCR3. Choose the approximation before the corrector and its cutoff

At each alpha choose j=j(alpha) so large that epsilon_j<=alpha^2,
H_j<=alpha^2, R_j tends to infinity, and

    C_T R_j^(-beta)<=alpha^2,
    C_T(1+R_j)^(2alpha) R_j^(-beta)<=alpha^4,
    C_T R_j^(-sigma)<=alpha^2.                          (PCR3)

All conditions can be imposed simultaneously: 2alpha<beta and all
approximation errors tend to zero. Set W_alpha=W_j, R_alpha=R_j.
Let tau_alpha be the first exit from |x|,|v|<R_alpha, including initial
exit. The structural stable-upper maximal estimate gives
`P(tau_alpha<=T)<=C_T R_alpha^(-beta)` under EVERY row considered,
including their small-jump truncations.

The stopped classical field has the UNIFORM new-law bounds

    E|W_alpha(0,Z0)-I|<=C_T alpha,
    E sup_(t<=T)dist(W_alpha(t wedge tau_alpha,
                            Z_(t wedge tau_alpha)),[0,1])^2
                                      <=C_T alpha^2.   (PCR4)

Before exit, use PCR1 and the deterministic ancient range of U_alpha
evaluated under this new law's own maximal moment estimate. On the exit
event use the global bound on W_alpha and the second tail bound in PCR3.
Initial outside points are covered by the same estimate. No likelihood
norm or expectation transfer from a reference law enters PCR4.

Now and only now use the individual compact velocity Hessian bound of
W_alpha. Choose delta_alpha->0 with delta_alpha^d<=alpha^2 and

    sup_(t<=T,z in stopping compact)
       |(1/2)integral_(|w|<=delta_alpha)
                          D_w W_alpha k_j(t,z,w)nu(dw)|<=alpha^2. (PCR5)

Taylor's theorem and sigma<2 justify this choice. Define the reference
row `k_j 1_(|w|>delta_alpha)`. It has finite total rate; deterministic
kinetic flow plus finite-rate thinning constructs its actual canonical
law P_alpha^0 from the unchanged tagged initial distribution. Before
tau_alpha the drift of W_alpha under it has magnitude at most 2alpha^2,
by PCR2 and PCR5. There is no upper mark cutoff: W_alpha is bounded,
and the retained large-mark Levy mass is finite.

All of W_alpha, k_j, R_alpha and delta_alpha are chosen BEFORE the
bounded canonical payoff F_alpha. Thus the later constants do not
depend on its complexity, frequency or derivatives.

## PCR4. The corrected PMC process and its uniform cap estimates

For any |F_alpha|<=1 on that reference finite-point-process path space,
take its bounded Doob martingale g and predictable jump integrand xi,
as in PMC2. The finite canonical filtration and positive finite-row
likelihood make the SAME versions available under the selected new law.
In particular |g|<=1, |xi|<=2 and g_-+xi(w) is in [-1,1] at almost
every hypothetical retained receiving mark.

Use the process and its PAIRED hypothetical increment

    H=W_alpha(t,Z_t)-alpha g_t,
    D^H(w)=D_w W_alpha-alpha[xi(w)+xi(-w)].              (PCR6)

Select the PMC row against gamma(H)D^H, using its alpha^2 eta m0
threshold; after the localization exit use the reference row. The
exact new drift of H before stopping is

    r_alpha+(1/2)integral_(|w|>delta_alpha)
                                     (q-k_j)D^H(w)nu(dw),
    |r_alpha|<=2alpha^2.                               (PCR7)

The old corrector drift is zero. The two cap inequalities therefore
hold with their common source changed only to

    s_alpha(t)=2alpha^2(t wedge tau_alpha)
                           +c_*alpha log(1+t wedge tau_alpha).

PCR4 and |g|<=1 pay the stopped H overshoot and its initial deficit.
The cap-sum endpoint identity and its second-moment argument give the
same O(alpha) and O(alpha+alpha^2) bounds as PMC8. All those calculations
now concern a bounded classical W_alpha and a finite-point-process
martingale, so no regularity or continuous-part assertion about the
ancient U_alpha has been used.

## PCR5. Return to the exact original sharp field at every needed receiver

Let G be the scalar cap repair of H. On the approximation region,

    |clip G-clip U_alpha|<=2alpha+alpha^2.               (PCR8)

This holds both at departures before tau_alpha and at all hypothetical
receivers inside |x|,|v+w|<=2R_alpha, using the bounded receiving value
g_-+xi(w). At a departure before tau_alpha, a receiver outside that
region must have |w|>R_alpha, since x does not jump. The fixed finite
receiving channel J obeys

    integral_(|w|>R_alpha)J(w)dw<=C R_alpha^(-sigma)<=alpha^2.

Thus its entire far-receiver contribution over [0,T] is O(alpha^2).
The post-exit contribution is at most q_J T P(tau_alpha<=T)=O(alpha^2).
Clipped fields are bounded, so no derivative or unbounded overshoot
multiplier enters these two receiver errors.

The stopped cap/receiver argument for W_alpha and PCR8 now gives

    E integral_0^T 1_(N_(t-)<L) integral J_delta(w)
       |clip U_alpha(t,X_t,V_t+w)-I|dw dt
                                      <=C_T(L+1)alpha. (PCR9)

The extra alpha^2 error from the approximation and receiving tails is
absorbed in this bound. Averaging receivers in B1 misses a ball of
volume O(delta_alpha^d)<=O(alpha^2), exactly as in PMC5. OLU's spatial
classifier uses ONLY the sharp modulus of the ORIGINAL U_alpha,
not that of W_alpha. It therefore has the same fixed-s logarithmic
risk estimate, uniformly over every bounded alpha-dependent payoff.

Finally extend the cutoff control on the omitted ball only for the
compact control topology. Its compact-smooth-test generator discrepancy
is O_phi(delta_alpha^(2-sigma)). The usual actual-law compactness and
fixed-positive-noise OLU passage give the same full stable-comparable
limiting law and spatially readable nontrivial tag. Neither W_alpha,
g, xi nor the selected nonlinear formula needs to converge. The exact
common profile is retained only where its established continuity and
sharp modulus suffice.

This repairs the bounded path-corrector interface. It does not restore
the invalid assertion that U_alpha is classical, and it does not by
itself prove any scalar-forward residual is zero.
