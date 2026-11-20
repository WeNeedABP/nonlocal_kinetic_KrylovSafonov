# Audit of fixed-height killing and the fixed-age current gate

Date: 20 November 2026. Auditor: `/root/duality_bridge`.

Candidate: `notes/challenge_fixed_height_killing_and_fixed_age_dual.md`, exact Git blob **7b81965cc5ec5ba73192298b41fda9f6c459033a** (**FHK34**).

Verdict: **NO_GAP_FOUND in the stated killed-law, source-budget, and fixed-band scope.** This does not establish the remaining strict dual inequality or the target theorem.

## Inputs checked

The full candidate was read. The complete FUC34 **c50776d3fe1dff006b6444cd5a4b4e6f7cd96149** was reread at this use. The actual source realization and native pair hypotheses were checked against the previously fully read GST34 **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**, GOT34 **083ad87e3b54e5e919023d5fbe7c5ce364a01a7a**, QFF34 **949ea65754b77b3dd9e5481fa1a77b6ed45585e1**, HLC34 **645992ae10a2919df54b5c4b88b09a5caf52d58b**, SWQ34 **3cdaf5671739f34a4c31858ff7b01737618599a9**, and the corrected UNW34 **aee5cd5dae00e0bbf3cce3dd8be775817bd58e06**. The threshold condition is explicitly M0>=max(1,c0).

The candidate does not reuse a source constraint after changing its live carrier. Its new cohort-specific killing is declared before the optimization and source proof. That distinction is essential and is retained throughout.

## 1. Different killing rules and one physical row

At fixed classical stage the domains D_i(t) are deterministic. The baseline propagator killed on D_i is a legitimate sub-Markov propagator. A finite proposal that leaves D_i is recorded at its actual receiver and removed from component i. The gain map remains positive and bounded by the same proposal rate, because the receiving indicator is fixed and bounded by one.

The coefficient selected from the pair of candidate marginals is nevertheless one function q(t,z,w), with no immutable-label input. Freezing the fixed-point flow therefore gives a single common conservative state process. Applying the two declared stopping rules to its two initial cohorts recovers the live marginals by the corresponding linear killed renewal equations. It is not asserted that the differently killed pair is itself propagated by one conservative common transition semigroup.

For the global GST realization, the closed convex support condition M_i(t,D_i(t)^c)=0 is compatible with the positive compact-map proof. The free-kernel representation retains both immigration and positive actual exit measures. The masses of these measures stay bounded at each finite stage. Height exits within the original box do not add a new tail at infinity; the existing upper-row jump bound controls the other exit receivers. This is the same measure-based compactness input as GST and does not require an unproved continuity theorem for the moving domain boundary.

## 2. Source budget at the newly declared stop

The own-height field inequality is imposed only at live sources, where the actual row is selected. Stopped Dynkin then includes the true crossing value. Global nonnegativity of H_i permits the following lower bound for a height exit by T_w:

    int_0^T_* H_I(t wedge tau_I,Z_(t wedge tau_I))dt
       >=M0(T_*-T_w) 1_{height exit by T_w before box exit}.

Combined with the re-established GST occupation budget, this gives K7. A source allowance costs d_alpha/alpha before division by M0(T_*-T_w), as stated. The GOT deterministic-time version gives K5 directly. Neither estimate is borrowed from the old unstopped or differently stopped law.

The box-exit error can still be removed first by the structural upper-row bound, since the new stopping only reduces the live sources. The possible large overshoot at the height-exit receiver is not replaced by M0; the proof uses the inequality H_exit>=M0 and the full stopped source identity.

## 3. Removal in the quadratic overlap ledger

The weak live equation has a positive exit measure Xi_i, and the full physical generator first retains its genuine receiving gain. Subtracting Xi_i removes precisely that gain when it exits. Continuous transport or time-boundary exits are also included in Xi_i.

The overlap M(a0,a1)=int a0a1/(a0+a1) is increasing in both coordinates and each first variation lies in [0,1]. Thus removing a positive observation mass decreases M by a quantity between zero and the removed mass. At atoms the finite difference is obtained by integrating along the positive removal segment. It need not equal the derivative at one endpoint.

This gives the sign and the bound for D_exit in K9--10. Integration over the shrinking wedge attaches to each actual exit only an age interval of length at most H, hence the total debit is at most H times the removed probability. No common-killing hypothesis is needed for this estimate.

The signs in K9 agree with the FUC/SWQ balance: the removal source is negative in the differential equation, so its nonnegative debit lies on the right of the integrated identity.

## 4. Initial face, separation, and small ages

The initial atoms and observer are fixed before choosing M0. For all sufficiently large classical stages the initial own heights lie below M0, so the initial overlap lower bound is unchanged by killing. Choosing M0 so that the O(1/M0) exit debit is below a fixed fraction of that initial face is therefore not tied to the later separation scale.

The native global pair barrier separates the entire live supports once both own heights are below M0. The same full-tail classifier as QFF then gives K12, without a bad-height mass term. Its constant depends on the now fixed M0 and may be exponentially large; this only determines how small the auxiliary fine age must be.

FUC's lower bound C_r>=-C M/h and K12 imply

    int_{h<h0}(C_r)_- <= C C_M0 T_w(h0+h0^(1+sigma)).

This tends to zero with h0 at the fixed M0. Consequently the required negative full current can be localized to one fixed positive band before declaring the optimized objective. All constants used to select that band are uniform over the permitted rows and their re-established source budget. This avoids selecting a band after optimizing a different objective.

The same bound makes the negative current uniformly integrable at age zero. The exact wedge balance then bounds the positive current and positive actions separately. Thus the small-age limit is not a cancellation between two unexamined divergent integrals. At finite stages one may first retain all source, exit, and approximation debts, take the auxiliary age cutoff to zero on that fixed law, and then carry out the already declared classical/native limits.

## 5. The large-multiplier consequence is correctly local to its carrier

On the disjoint live supports the live source posterior is 0 or 1, so |1-2r_1|=1. For R=c_band-tau b_H and tau>0,

    tau chi |delta^2 W|<=|c_band|+|R|

on the controlled annulus. The complete fixed-band kernel envelope bounds int|c_band|nu by C log(H/h0), and the exterior absolute-curvature debt remains separate. This gives K18 exactly.

The admissible increment interval for u contains [-lambda/2,lambda/2]. With the one-half generator convention, its support functional is at least (lambda/4)int|R|. The nonnegative source-allowance term does not weaken this lower bound. A near-minimizing multiplier thus has bounded integrated annular residual because the fixed-band objective and its original-row reference term have bounded envelopes.

If those multipliers diverge, K18 and the original source equation imply vanishing L1 material derivative on the actual live source carrier, after the exterior approximation debt is removed. This does not give the same estimate at unvisited receiving spatial fibres or on deterministic connecting flights. The candidate explicitly preserves that limitation.

## Conclusion

The fixed-height experiment legitimately removes the rare-height part of the fine-age gate and converts the remaining optimized-current question into one at fixed positive ages. The source budget, true exits, and common state-only row are retained. A quantitative communication argument from the fixed-band dual residual remains open.
