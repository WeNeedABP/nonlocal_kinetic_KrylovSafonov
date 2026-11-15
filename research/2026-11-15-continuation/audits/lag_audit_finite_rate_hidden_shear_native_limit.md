# Fresh audit of the finite-rate hidden-shear ledger and its native limit

Date: 2026-11-15 UTC. Auditor: `/root/lag_flux`.
Verdict: **CHECKED / NO_GAP_FOUND**, at the auxiliary and conditional scope
stated in FCL v1. The sufficient signed-current bound FCL27 is still open.

## Exact version and inputs

The complete candidate read and reconstructed is
`../notes/spatial_finite_rate_hidden_shear_entropy_ledger_and_native_limit.md`,
Git blob **c660ddcf041cbbd39a7383a1761c5e98a535857f**.

The following supporting arguments were reopened at their precise scopes:

- GSM v2, `../../2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`,
  **56bc611c05c4d75045a0b37a1f0ff2e354fced1a**: global fixed-stage phase
  bounds and the small physical residual's radial amplitude.
- NGB v2, `../../2026-11-13-continuation/notes/natural_bellman_envelope_and_linear_recent_fidelity.md`,
  **2c07b3240b5265ba83bfe59e03f373e114d57ef8**: the control class,
  verification, and in particular NGB18--19's copied-control small-map
  and complete large-tail estimates.
- NLA v2, `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  **a0b78dd9cf86ae5c47327a3028c7754b878fd8e9**: natural drift, original
  product source, full Student tail and fixed-stage harmonic regularity.
- EGB v1, **a02cad54e21abbcb7efa8b671d65d4f724f5f842**; BPE v1,
  **1ac81b413e41d63945a4085f73d8ab642060fa73**; GSL v1,
  **03a0b2b480ae49193e12665f8cb1baeb61fc7044**; and HLO v1,
  **56a62946d964e874cac216927bbdd1dc7dff6df6**. Their complete relevant
  source, entropy, harmonic-face and hidden-shear arguments were read.

This is a fresh audit of FCL. I did not derive its finite physical cutoff,
birth density, L1 incoming-trace argument, or grouped entropy proof. I
previously checked a related exact-harmonic support algebra in another
observation; that earlier collaboration is not presented as an independent
check of its author. No numerical evidence is used here.

## 1. The physical cutoff and fixed-stage coupling are literal

FCL2 deletes physical marks from the entire controlled row. The retained
small canonical drift is the truncated integral of
`w(q+b)[g_e(v+w)/g_e(v)-1]`; original evenness cancels the unweighted
linear term. Consequently the finite-rate process has deterministic
motion `X'=V` and ordinary retained jumps, and is equivalently represented
by that compensated drift. A missing small drift is not hidden in the
cutoff operation. The complete large receiving tail stays present.

For the control piece the SAME predictable even control is copied, so
NGB18 differentiates only the ground ratio, uniformly in the control's
annulus and mark regularity. The native residual has the fixed-j GSM/NLA
L2-Lipschitz amplitude. The proposed physical cutoff map
`F_delta=F 1_{|F|>delta}` need not have a uniform Lipschitz constant; the
comparison never uses one. Its exact decomposition into a full-map
difference and a deleted receiving increment gives a quadratic error
bounded by `C delta^(2-sigma)`. The omitted canonical drift has the same
order by paired small-mark cancellation.

Before the first unmatched large proposal, the full-map L2 estimate and
Gronwall therefore give FCL7. Matched large increments cancel in the
difference, so no first large-jump moment is needed. NGB19 bounds the
complete large-kernel total variation by the phase difference, uniformly
in a copied control. Integrating this mismatch intensity gives probability
`O_j(delta^((2-sigma)/2))`. The globally Lipschitz fixed-stage reward is
paid before mismatch and its boundedness afterward. This proves the
uniform-start, uniform-control FCL4 with its stated fixed-j constant.

Copying a control into the common enlarged predictable filtration does
not add a label argument or change the driving compensators. Verification
bounds any such randomized control, and optimizers can be copied in both
directions. Taking suprema is therefore legitimate. This argument is
specific to the native smooth coefficient at fixed j; FCL correctly makes
no analogous assertion for an arbitrary measurable state row.

## 2. The finite-rate Bellman work and native interfaces are retained

At positive delta the transport-coordinate integral equation has a
bounded Lipschitz Hamiltonian and bounded jump operator. Picard iteration
there is pointwise along characteristics; it does not require strong
sup-norm continuity of unbounded transport. Its bounded measurable
maximizer has an interlaced finite-rate law. The resulting own-field drift
is exactly `-J_delta(P_i)`, and J_delta contains ALL retained physical
marks and both receiving ground ratios.

Truncating a full exterior control at a large radius recovers the same
value as the union of finite annuli. The mismatch hazard tends to zero
pointwise in the sender and is dominated by the finite complete tail
rate. Dominated convergence along that fixed controlled law suffices;
uniform-in-sender vanishing of the outer tail is neither needed nor
claimed. The two upper costs then give FCL10. The BPE convex decreasing
coordinate entropy proof applies to this actual finite-rate pair and
yields FCL11 with no factor C_delta.

The source B_i in FCL12 is exactly GSL's original later-reset source,
including its original full-law spatial marginal. It is not assigned a
new cutoff reset compensator. EGB's global pointwise comparison and FCL5
give FCL13 directly at every literal receiver. Complete cutoff future work
is then paid by conditional continuation from those sources.

For FCL14 the comparison is between the actual full and cutoff
continuations from the same weighted source. Uniform convergence of the
harmonic values and the fixed-stage Lipschitz full U pay the coupling
error. The remaining full raw harmonic face is precisely the GSL/EGB
time-averaged velocity face. This does not assert continuity of a terminal
posterior under weak convergence of laws.

## 3. Birth density, L1 propagation and receiving versions

The Jacobian in FCL17 is correct: for fixed original x the map
`(e,v,N)->(x-tau_s e,v+e,N-e)` has absolute determinant `tau_s^d`.
The literal receiver identity is
`eta(v)rho_e(v)=r(v)g(v+e)/a_0`. Substitution gives exactly FCL17,
including its ground, noise, shear and normalization factors. The
positive lower bound on tau_s is essential and is present. This gives an
ordinary observed density even when the original spatial marginal and
the joint latent-e law are singular.

In free observation coordinates each retained mark is the SAME
translation `(A,Y_v,C)->(A-rw,Y_v+w,C)` for every latent e. Multiplication
by a nonnegative latent rate preserves zero observed mass on a null set;
translation, mark integration and the finite-rate series preserve
absolute continuity. The total incoming, outgoing and native-loss
measures have integrable L1 norms bounded at fixed delta. Their weak
forward equations are therefore Bochner L1 equations.

I independently checked the receiving weight in FCL19. The product
formula initially has the usual weighted incoming and outgoing terms.
The along-characteristic native derivative contains `-L_c p_i-J_i`.
Its `-L_c p_i` changes the outgoing weight to **p_(i,+)**. Thus the
displayed `c_e p_(i,+)(a_+-a)` is correct; replacing that outgoing weight
by p_i would be an error.

For a pointwise absolutely continuous representative of m, nonnegativity
implies m'=0 almost everywhere on {m=0}. Its outgoing measure vanishes
there, hence the nonnegative incoming density also vanishes there.
This proves FCL20 for the time-integrated incoming trace. The observable
reference row is structurally dominated by the actual row at each latent
sender, so its receiving trace is dominated as well. These arguments
identify ordinary posterior versions at the finite-rate receiving
outputs. They do not transfer that identification to the infinite-rate
limit.

## 4. Exact perspective chain and signs

On the cone `eta_c m<=n_i<=(1-eta_c)m`, the perspective derivatives are
`partial_(n_i)=log(u_i/h_i)` and `partial_m=1-u_0-u_1`.
They are bounded at fixed eta_c. The reference harmonic h is absolutely
continuous along the observed transport, with bounded derivative at
fixed delta. Thus the scalar almost-everywhere chain rule and integration
apply to the L1 curves. At m=0 their vector derivative is zero almost
everywhere; no nonlinear incoming derivative is dropped.

Substituting FCL19 yields the pre-regrouping current

```
E int c_e sum_i[p_(i,+) Delta log(u_i/h_i)-Delta u_i] nu
 +E int d_ref sum_i (u_i/h_i) Delta h_i nu,
```

plus the displayed native loss. This agrees with FCL's direct check.
The old full affine support evaluated at V_+ includes its h derivative
times Delta h. Retaining it gives the same current as HLO's support
formula, after adding and subtracting
`sum_i log(u_i/h_i)L_(b_e)p_i`. Its sign is precisely the negative sign
in FCL23. Expanding the two supports then gives FCL22's Z, nonnegative S,
and both receiving/refit terms in R. I found no missing drift, h term,
or extra posterior prior in this regrouping.

Original evenness of the signed multiplier, under the unchanged
receiving ground, bounds the native L_b p by the complete retained
ground curvature. FCL10 pays this and the K losses, yielding FCL24.
That argument does not bound R by itself, and FCL does not claim it does.

## 5. Faces, order of limits, and exact remaining obligation

GSL's source floor applies to ANY common field in [0,1], so it applies
to U_delta. HLO's paired-source identity and the original sharp decoder
are unchanged; they give the same good logarithmic observation scale.
The literal source prior is independent of delta. At fixed native stage
the uniform convergence of p and h therefore also controls the birth
posterior and its entropy face. Terminal entropy is instead bounded
directly by Jensen, own-bit fidelity and the transferred RAW harmonic
face. These are distinct valid arguments, with no terminal conditional-
expectation continuity premise.

With the signs just verified, the ledger gives exactly FCL26. The
cutoff-uniform lower bound FCL27 would absorb a strict fraction of S and
contradict the positive source floor after the prescribed limits. At
fixed alpha and j, delta may first be chosen to make its fixed-j coupling
error arbitrarily small. Its derivative constants therefore do not need
to be structural. They may NOT enter the proposed uniform absorption
constant. No convergence of the individual Z_delta, R_delta, S_delta or
their receiving traces is required for this contradiction route.

FCL27 remains an unproved same-law current estimate. FCL is a rigorous
finite-rate reduction with a genuine native approximation and a closed
weak-chain interface, not a proof of spatial communication or of the
unrestricted authoritative target.
