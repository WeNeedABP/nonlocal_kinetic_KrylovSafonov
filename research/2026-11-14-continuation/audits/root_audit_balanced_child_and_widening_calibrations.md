# Root audit of balanced-child and widening calibrations

Date: 2026-11-14 UTC. Reviewer: /root.
Exact complete sources:

- BCF, `../notes/balanced_child_factorization_and_fine_budget_amplification.md`,
  `80a67b048a902066f9b93f709791dbce9afd14cf`.
- WTW, `../notes/terminal_weight_widening_retains_logarithmic_reaction_clock.md`,
  `bbcc918b0df181d229ed8af710264d340dea6eb9`.

Result: **PASS at the stated identity and calibration scopes.** The scalar
examples and frozen Cauchy prior do not have the required native chronology
and are not target counterexamples. Written audit only.

For BCF, undoing the complete H multiplier also undoes its complete
Doob-plus-potential equation. After the literal birth strip, the exact
semigroup identity M_i(s)P_(s,t)=M_i(t) therefore gives the displayed
factorization. The color/output multiplier is independent of the physical
state during each continuation, even when the Gaussian latent is retained
and subsequently mixed. The postbirth restriction is essential.

The self-consistent equations give equal projected births. With constant
original densities, D=P_0-P_1 is constant, and
`(S^2-D^2)'=beta(S^2-D^2)`, proving BCF7. Bounded multipliers imply the
risk comparison by monotonicity and homogeneity of the harmonic mean.

For the first scalar calibration, both inserted color masses are
C(z-1)alpha(1-alpha). Their sum stays bounded on z<=1/alpha. Since
P_0>=1/2 and the total mass is at most 1+2C, the risk is at least
`C alpha(z-1)/(4(1+2C))`; its integral is of order 1/alpha.
For the second, beta tau/2=p/z gives A_i=(z/z_0)^p exactly. The risk
is c/(2 z_0^p z), while the total birth integral is proportional to
int z^(-2)dz. These examples disprove the asserted mass-only inference,
not the possibility of a native amplification estimate.

For WTW, the stable scaling change sends the reference lower age to
`c_tau^sigma A tau` and the sender to c_tau v. It preserves the stated
normalized mass and gives displacement power (1-theta)r. Combining
the explicit derivative of k(c_tau W) with the original dilation
gives exactly `c_tau[((theta-1)W+V).grad log k]/tau`. The V contribution
is additive and horizon-integrable, not a risk-sized or vanishing error.

In the Cauchy test, at each output separated from the source centers,
tau^(-1)K_(A tau)((f-x_i)/tau) tends to 1/(2|f-x_i|), and the
terminal logarithm is (1-theta)z+O(1). Including the fair-color factor
gives the stated C_h. Deleting neighborhoods of radius tau^delta,
0<delta<1-theta, makes the scaled reaction multiplier uniformly bounded.
Their omitted contribution is O(z tau^delta), using the opposite-color
density in the Brier loss. The same split bounds the lower face:
off the neighborhoods p_a/K_a<=C tau^(2-delta), and on them the opposite
color again pays the small interval. Hence the coefficient p persists.

The derivative in that test always holds the Gaussian floor fixed.
Selecting a small floor separately after a fixed tau establishes the
countertest scope; it does not authorize differentiating a moving floor.
No native signed-prefix conclusion follows from either calibration.
