# Independent audit: fixed-test weak transport of the harmonic receiver average

Date: 2026-11-13 UTC. Auditor: /root.
Exact source: HWT v1 e0c75d92c3274517b99dfc30d701f093e1a222b4,
notes/fixed_test_weak_transport_of_harmonic_receiver_average.md.
Exact inputs checked: HRP v1 88bfb2c9942fcfa94a5e80361bd0f81c1bd87b71 and independent audit b3e12cfb58d8330647660f00154678128490837b; BTR-H v1 45286c29866f9e90c407c830de4563570dc5a5e6; BTR-U v2 49bf86b86b85dc08703200a2a3753f6cdb52e1de; the NLA/GSR same-reward, product-start and bounded-potential interfaces.

**Verdict: NO_GAP_FOUND in the stated fixed-test, pre-reward, horizon-integrated scope.**
This is a written reconstruction, not formal verification. The result is a signed weak-current payment; it does not sign the physical spatial-label current or resolve the original target.

## 1. Same field and exact product identity

At each fixed native classical stage U has the individual derivative regularity used by NLA. Its velocity average against the fixed probability eta is legitimate at that stage. No derivative estimate uniform over native stages is needed in the final bounds.

For r=1,2 put e_r=U^r-barU^r. Since all fields take values in [0,1], |e_2|<=2|e_1|, so HRP's linear ordinary-time and source value fidelity pay both. The identities
A_S U=0, A_S(U^2)=Gamma_S U, and Gamma_S(U^r)<=r^2 Gamma_S U
hold before the one fixed future reward. Since barU is independent of physical velocity, A_S barU^r=T barU^r and its physical jump bracket with any test is zero.

Applying the actual forward product formula with its literal source gives
\[
 [E^S(e_r\chi)]_a^b
 =\int E^S[\chi(A_SU^r-T\bar U^r)+e_rA_S\chi
                    +\Gamma_S(U^r,\chi)]+\mathrm{Src}(e_r\chi).
\]
Rearrangement verifies every sign in HWT3, including the positive source term and the negative endpoint potential. The cross term contains U^r because the velocity-constant average has no physical jump.

The first bulk term uses the L1 value error, the r=2 generator term uses full native energy, and the cross term uses Cauchy--Schwarz against the FULL jump forms. A fixed bounded test energy gives C_chi sqrt(d_j). No receiver curvature estimate is inserted.

## 2. The original-law conversion retains its path factor

For each true birth S the product-start likelihood is
s(V_t)/a_S times exp(-A_t), with A_t=int_S^t V_S and |A_t|<=C.
Thus H=(a_S/b_0)exp(A_t)chi/s gives exactly the original weighted expectation. The two-sided bounded-potential formula, rather than only one domination direction, is needed.

I checked the ground identity directly:
\[
 A_S(\chi/s)=s^{-1}(T+L_q)\chi-\mathcal V_S\chi/s.
\]
The derivative of exp(A_t) adds the opposite potential term. This proves HWT7's drift. A_t is continuous finite variation, so the jump bracket is precisely the stated exp(2A_t) multiple of Gamma_QS(chi/s). Neither a hidden phase-only density nor a changed natural continuation is used.

These calculations hold fiberwise in the original birth coordinate. Integrating the actual source measure gives the same formula for the source population. The test's path factor is reset at its true birth, and the corresponding source evaluation remains present.

## 3. Uniform test bounds on a fixed dictionary

For chi=G and chi=G Phi(F,D), the explicit time derivative and kinetic transport cancel along the ballistic coordinates. A fixed time cutoff adds its ordinary bounded derivative.

A fixed dictionary member and its first two physical velocity derivatives have at most polynomial growth in F,D. The factors h(F), g(v)/s(v), and the fixed auxiliary Y moments absorb that growth. This proves the stated polynomial-in-Y bounds for the test ratio and its small-jump derivatives, uniformly in the hidden phase and Gaussian sample.

The original small generator is paired using the increment-even q; its second-moment integral is finite because sigma<2. For the complete large original drift,
|chi(v+w)|<=g(v+w)<=C s(v+w).
The full Student convolution estimate bounds the receiving integral by C s(v), and the outgoing original large rate is bounded. The division by s(v) in HWT7 is therefore legal with a structural constant.

For the natural jump bracket, chi/s is globally bounded by the same fixed auxiliary polynomial and has a uniformly bounded first velocity derivative. The small natural row is bounded and its second moment finite; the COMPLETE natural large rate is bounded. Hence the full bracket bound in HWT9 follows without coefficient derivatives or omitted tails.

All auxiliary polynomial moments are finite. Since U and e_r are independent of those auxiliary samples after the physical parent is fixed, HWT1 pays the drift-error term, and native energy plus the fixed-test bracket pays the cross term.

## 4. Endpoints and the actual source

At a single arbitrary time the available L1 error is not asserted to be small. HWT preserves that distinction.

At a fixed positive floor tau_f, however, the fine endpoint t=T-tau_f changes with T with unit Jacobian. The SAME population and SAME U are used for every T. The uniform bound on H therefore converts the horizon-integrated endpoint into HRP's ordinary-time integral. This proves HWT10. Zero initial population gives a zero initial potential; if a true birth edge is used, the aggregate source fidelity pays it.

The source-to-fine physical intervals have bounded integration multiplicity as T varies. The same arguments thus prove HWT11 for the actual original G-weighted transport terms. No uncontrolled moving endpoint or single-time receiver estimate has been added.

## 5. Selector restriction is material and correctly handled

HWT is a SIGNED bound for a fixed test. An arbitrarily switching active dictionary member would differentiate the test and could add an unpaid variation. Uniform estimates over fixed members do not, by themselves, remove that issue.

The source explicitly uses the valid alternative: choose a best dictionary member at the fine endpoint for each T and fixed floor, and keep it fixed along that entire physical characteristic. No time derivative of the selection then appears. Measurable T dependence causes no derivative in the characteristic calculation.

BTR-U's compact observed-density and tightness argument applies to any bounded target, including barU, and hence supplies the endpoint approximation. Its one finite dictionary is fixed before the native limit. The original source lower bound holds for every member; HRP pays its aggregate U/barU/bit comparison. Zero initial population remains zero for every member. These statements do not require a time-active minimizer.

If several fixed floors are averaged, the same construction is repeated at each floor. Constants and finite integration multiplicities must be fixed before native passage, as stated. An unspecified diagonal refinement is not licensed.

## 6. Exact scope

The established conclusion is a vanishing SIGNED pairing of T barU and T(barU^2) against the specified fixed smooth tests, with the correct Feynman--Kac weight, true source, and horizon-integrated endpoints. It is not a bound for absolute transport variation, a limiting classical PDE, or a spatial modulus.

The hidden coefficient/color correlation in the complete physical current remains. HWT does not remove PRC's conditional row covariance, HRP's finite-model refit term, or HRP-N's spatial residual quadratic-form obligation. No complete target proof follows.
