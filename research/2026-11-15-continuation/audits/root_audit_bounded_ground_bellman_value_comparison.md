# Root audit of bounded-ground Bellman values and linear entropy cost

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND**.

Complete frozen source reviewed:
`../notes/spatial_bounded_ground_bellman_comparison_and_linear_entropy_cost.md`,
Git blob `a02cad54e21abbcb7efa8b671d65d4f724f5f842` (EGB v1).
The earlier idea of rebuilding the Bellman envelopes under the bounded
ground change was discussed jointly. The author subsequently supplied
the global pointwise value comparison; its proof and every use below
were independently reconstructed in this review.

## Verification

The unpenalized-value identification uses precisely the existing NGB
construction. Every smooth approximate value is bounded above by the
supremum over the union of finite-annulus controls. Conversely any one
fixed admissible control belongs to every sufficiently large annulus,
and its nonnegative penalty is uniformly at most `C epsilon_n`.
This proves the reverse inequality pointwise. The complementary upper
value has the same representation because starts precede the unit-mass
reward strip. No source-conditioned supremum is introduced.

For a fixed predictable control, the two grounds act on the SAME
complete original row `q+b`. The bounded ratio `rho_e` and the full
even-row potential bounds make
`rho_e(V_t)/rho_e(V_s) exp(-int(V_ge^b-V_g^b))` a bounded positive
true martingale. Its canonical drift and jump ratios are exactly the
second ground transform. The bound is independent of state, control
annulus and native stage. The copied predictable functional remains
the same under the two equivalent laws. Applying this likelihood to
the nonnegative reward before taking the supremum proves both sides
of EGB5 for each own-bit cost, on the entire velocity space.

Reconstructing NGB with `g_e` keeps the control margin and the complete
physical baseline. The translated Student ground has the required
relative derivative and full-tail bounds. The two losses and full
curvatures are bounded by the control gap under that genuine law;
one may also obtain their measure domination directly by the NGE
conditional-Dynkin argument. Measurability in the bounded auxiliary
parameter follows from the finite-stage construction and monotone
limit.

The key source transfer is then pointwise:
`rho_e P_i^e<=C_R P_i` on every literal original `B_i` receiver.
It requires no new claim that the product channel has constant rate
under the changed ground. Each such source launches its own full
continuation; all later original physical marks are retained.

In the joint chain rule, `F^e` has only its actual martingale and
continuous decreasing loss. The sheared ORIGINAL `U` is harmonic
under the shifted ORIGINAL row `q_e` and the ground `g_e`. The sector
identity therefore retains the positive `q_e` joint Bregman form,
and its only native error is
`-D_F L_(q-q_e)^ge F^e dt-D_F dK_0^e`.
Original increment evenness pays the signed generator by the actual
ground curvature; its logarithmic score and the pointwise source
comparison give exactly `C_R log(1/eta)d_src`.

The source floor uses the unchanged common harmonic field and the
unchanged GSL source kernel. The fine `F^e` error follows from the
new own-bit supermartingale; the fine `H_e` error returns to the
original natural law by the explicit bounded path likelihood before
the auxiliary shear is averaged. This is the same legal complete
GSL endpoint calculation, without identifying the occupations.

## Scope

EGB removes the earlier square-root native debit in NRE and its
clipped NPP projection. Thus the native-error order alone permits
`log(1/eta)=alpha^(-p)` for every fixed `p<1`. Any later estimate
with extra logarithms must still pay them. The signed current,
the incoming conditional prior and the sheared-field refit are
not controlled by this comparison. The full target remains open.
