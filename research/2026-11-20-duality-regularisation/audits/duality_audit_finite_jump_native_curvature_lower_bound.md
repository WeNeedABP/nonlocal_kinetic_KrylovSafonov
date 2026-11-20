# Audit of finite-jump comparison and the native curvature lower bound

Date: 20 November 2026. Auditor: `/root/duality_bridge`.

Candidate: `notes/mollification_finite_jump_native_curvature_lower_bound.md`, exact blob **a0af6c20a9a60f2af23ddf1748d4f48c4c046728** (**FJR34**).

Verdict: **NO_GAP_FOUND in the fixed-core, finite-classical, ordered-limit scope.** The comparison gives a positive normalized native curvature cost. It does not establish a generic actual transition density or exclude finite positive rescaled dual multipliers.

## Inputs read and used

The full candidate was read. Its source and stopping conventions were compared with the fully read literal ZBU32 **13364903477669cc33c67f721b252a011b191c57**, FHK34 **7b81965cc5ec5ba73192298b41fda9f6c459033a**, FCM34 **75ce5366c717b56e11421cf8a0343d5546aae833**, and PFR34/RHP34. The direct proof below only needs the displayed original absolute-curvature resource and the native fixed-core separation; it does not invoke an unproved density consequence of the original rough row.

## 1. The reference common terminal component

For two jump times in the disjoint fixed intervals, the map

    (w1,w2) -> (x_i+T v_i+(T-s1)w1+(T-s2)w2,
                v_i+w1+w2)

has absolute Jacobian (s2-s1)^d. The displayed inverse is correct. A bounded common terminal box and the fixed time separation give a uniform bound on both inverse marks for either initial anchor. Choosing V first makes the smooth increment density uniformly positive there. The Poisson two-jump density is exp(-rho T)rho^2 ds1 ds2 times the two mark densities, so the stated positive common submeasure follows, including the T^(-d) lower estimate for the inverse Jacobian.

The reference coupling is of path measures disintegrated over this common terminal part. Its matching event carries paths with exactly those two bounded jumps, so all reference paths on that event remain in one fixed compact. No statement about the actual rough process's endpoint density is needed.

## 2. Law change and the full drift convention

The new kernel equals the original q-row on retained small marks, plus the added even finite density, and deletes only a finite-rate set of larger original marks. Relative to K=q nu its intensity ratio satisfies the displayed boundedness and square-integrability estimate. The added part has

    int g^2/K <=(B_g/ell)int g,

while the removed region has rate at most C U epsilon^(-sigma). The stated L2 likelihood bound follows from the compensated jump-product square identity and Gronwall after localization. The finite uniform quadratic-compensator bound makes the likelihood a true mean-one martingale. Zero intensity ratios on the deleted finite-rate region cause no missing event.

Evenness makes every symmetric truncated first-moment correction zero. Thus the likelihood change does not insert a hidden velocity drift. At the actual finite stages, the retained truncated constant baseline has its ordinary additive kinetic semigroup, and the remaining annular perturbation and added channel have finite rates. Their interlacing construction identifies the changed law without a limiting rough martingale-problem uniqueness assumption.

The event bound J12 is exactly Cauchy--Schwarz against this full path likelihood.

## 3. Coupling and the small-noise estimate

Sharing the additive compound-Poisson channel leaves the actual-minus-reference velocity equal to the retained compensated small-jump martingale. Its position difference is the time integral of that martingale. The full small-jump bracket is bounded by C U T epsilon^(2-sigma), and Doob gives J14. A full stable second moment or a first velocity moment is not used.

Lifting the reference path coupling by conditional actual-path laws preserves both changed-law marginals, even though the small-jump martingale depends on the reference path. The union-bound version of Chebyshev gives J15. On the reference matching event and its small-error complement, compact exit is impossible by the chosen compact enlargement.

## 4. The changed law's source is proved anew

On that fixed compact, the original equation gives |Y W_j|<=Lambda A_j/2+h_j. The new jump kernel is bounded above by (U+B_g)nu. Pairing its even marks therefore bounds its W action by the same complete A_j. The original barrier's full absolute curvature is O(alpha), so its price is independent of epsilon. Its material derivative is O(alpha) on the fixed source compact. All bounded receivers lie in the constant-cutoff region for sufficiently large j.

These facts prove J16 with constants chosen before M0 and epsilon. They do not transport the old height expectation through the likelihood.

At the cost stop, the accumulated nonnegative dt integral is continuous and has reached at most the declared cap. Stopped Dynkin with the literal globally nonnegative H_i gives J18, including the actual height at the crossing jump. The event that the cost cap is reached before the original own-height/box stop is a path event whose original probability is at most D_j/(p_* eta). Applying the likelihood inequality gives J19. If stopping events coincide, their union still covers the event used in the argument; no probability is lost by the classification.

## 5. The order of choices avoids a circular loss

The reference channel and its common terminal mass are selected first. They fix the source compact and constants C_0,C_1. M0 can then be chosen to pay the changed law's height-exit estimate. Only after M0 is fixed is the native core separation used to select the path tolerance r, and epsilon is chosen after r.

The resulting likelihood constant may be very large. It multiplies only the hypothesized vanishing normalized original curvature cost. It never multiplies the old law's O(1/M0) height-exit estimate. Thus small epsilon does not force a new enlargement of M0, and the circularity excluded in the candidate is genuinely absent.

If neither coupled changed-law path has stopped or incurred a large small-jump error, their common reference endpoint puts the two actual endpoints closer than the fixed native core gap. Both would be live in opposite cores, which is impossible. The union bound yields J21 and hence a positive lower bound of the displayed J22 order after retaining the finite-stage errors.

## 6. Dual consequence and its exact limit

FHK's annular residual estimate bounds the original live absolute curvature by C_band/tau plus the separate exterior debt. The latter is removed first at fixed alpha. Combining with the positive normalized curvature lower bound excludes alpha*tau tending to infinity and gives the stated structural upper bound.

Together with FCM this leaves a fixed positive range of rescaled multipliers. The proof has no mechanism that excludes that range, and no such conclusion is asserted. The actual source carrier, different comparison law, fixed-core condition, and true exits remain explicit throughout.
