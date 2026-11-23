# Independent audit — RLE36 v2 common-receiver logarithmic spatial energy

21 November 2026. Reviewer: `/root/direct_proof`.

**CANDIDATE_VERSION:**
`notes/particle_common_receiver_logarithmic_spatial_energy.md`,
Git blob `61ef82b11e87c9b4edefaf3b185854f631b77df5`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Independent written reconstruction
of the complete candidate. The reviewer also read the complete current
BRR36 source (`ccdb94ff0fec0979e51eb7a9b05972db879b187a`), HGR35's
native separation calculation (`809ad71fadd6f63fecc7e025d53e942746e2c86e`),
PHI35's complete crossing diagnostic
(`97372d912895a23e8bc7b2695c1300508501670c`), and the previously reviewed
HSP35 v2 optional/all-time-trace interface. No formal verification is claimed.

**VERDICT: NO_GAP_FOUND in the stated conditional native-source scope.**
R3--R5 are retained as actual native hypotheses. This audit does not
construct the HSP law or its native fields, and does not strengthen an
ordinary-time trace to an exceptional spatial crossing.

## 1. Actual all-mark source and finite receiving height

BRR's selected rate is

    1_(X in K) c0 <V>^(-d-sigma) R^2/(R+H)^2.

It is bounded by c0. The factor depends only on the sender. Hence the
post-jump velocity marginal retains the unweighted probability rho,
while the actual post-jump height can have an arbitrary conditional
law depending on that velocity. This is exactly the factorization R1.
The height kernel is defined only almost everywhere on its true product
base; later couplings have dominated marginals, so exceptional versions
do not become a new assumption.

The sender cutoff decreases nonnegative birth mass and receiving-height
cost. BRR's all-mark estimate therefore supplies

    Q_i <=6R+(6A+2Rc0)|I|,

for probability parents. It pays original multiplicities rather than
counting only the first event. No lower rate bound is imported after
the spatial cutoff. This last point is material: a path outside K can
contribute no restricted source even when the uncut global rate is
positive.

This review uses BRR's actual limiting auxiliary H and HSP's native
lower trace. It does not assign these moments to finite-stage F_n
receivers or to a pre-relaxation mark. RLE explicitly retains that scope.

## 2. Shared velocity and the true height marginals

At almost every physical time r, the coupling R6 has only one factor
rho(u)du. Integrating out the other height and position gives

    (Pi_r)_(x_0,u,h_0)=m_1(r) beta_0(r,dx_0,du,dh_0),
    (Pi_r)_(x_1,u,h_1)=m_0(r) beta_1(r,dx_1,du,dh_1).

Thus the exact costs are R7, even if height and velocity are strongly
correlated. Since `m_i<=c0`, these marginals are dominated by c0 times
the actual receiver marginals. The almost-everywhere native own-height
trace R3 is therefore valid simultaneously on this joint coupling.

This is a coupling of measures at a common deterministic integration
time, not a claim that independent physical paths jump simultaneously.
No subsequent physical law is changed or synchronized.

## 3. Spatial logarithm from the native phase separation

For equal receiving velocities, R5 gives

    log(1/d_kin) >= (1/(1+sigma))log(1/|x_0-x_1|)-log C_K

when the spatial distance is small. R4 and the actual trace R3
therefore yield R8 after decreasing r_* and changing the structural
constant. For larger distances the positive-part logarithm is zero or
bounded and is absorbed by its explicit additive constant. At equal
positions the common velocity would give identical phase points with
both finite opposite native heights, which R4 excludes. This justifies
the extended-valued logarithm without deleting a diagonal charge.

The HGR35 source first establishes finite-stage separation for every
fixed height ceiling after the classical-first limit. RLE does not
claim that an arbitrary low trace automatically inherits it: R4 is
explicitly retained for the genuine native fields on the declared
compact. Its use here is conditional on that exact premise.

Integrating R8 against Pi_r and using the two marginals above gives

    energy <=C_K integral_I [m_0(r)m_1(r)
                   +m_1(r)q_0(r)+m_0(r)q_1(r)]dr,

where q_i(r) is the actual receiving-height density. Bounding m_i by
c0 proves R9 with precisely the displayed `c0^2|I|+c0(Q_0+Q_1)`.
No product of height expectations or independent-height assertion is used.

## 4. Scale summability

For every fixed spatial distance a>=0,

    integral_0^(r_*) 1_(a<e) de/e =log_+(r_*/a),

with the correct infinite value at a=0. Nonnegative Tonelli therefore
proves R10 exactly. The finite integral has a vanishing lower endpoint
tail. Monotonicity of C(e) in e then gives

    (log b) C(r_* b^(-n))
       <= integral_(r_* b^(-n))^(r_* b^(-(n-1))) C(e) de/e.

Summing proves R11. This is an independent-pair spatial energy; the
source does not silently insert a collision-density normalization.

## 5. Positive terminal weights and the pathwise clock

On a compact interior interval, finite cadlag V and H are bounded
pathwise. The candidate's fixed terminal event E_i keeps the required
source geometry legal. Its weight omega_i is zero outside E_i,
positive on E_i, and no larger than the predictable selected sender
rate at almost every ordinary time. Possible endpoint left limits
or the countably many jump times do not affect the dt comparison.
This proves the positive-measure domination R13.

Take independent original parents only for this integrability argument.
Tonelli and R13 give R14 from R9. If the time integral were infinite
on a positive-probability subset of E_0 times E_1, multiplication by the
strictly positive finite omega_0 omega_1 would still yield an infinite
expectation. Thus R15 follows without a lower deterministic weight or
any moment of sup H. The statement is only on the declared compact-path
event. Countable legal exhaustion preserves that local scope.

Terminal reweighting would not itself preserve the physical martingale
problem; RLE expressly uses omega only to establish an almost-sure
integrability fact about the original paths. No new weighted dynamics
are inferred.

## 6. What the estimate does not prove

A transverse crossing with relative position `r-r_0` has integrable
`log(1/|r-r_0|)` near r_0. PHI35 supplies a more detailed auxiliary
geometry with finite own path heights, logarithmic phase separation,
ordinary-time receiver heights and integrable full velocity curvature.
Neither is a target counterexample, but they correctly exclude the
proposed inference from R15 alone to absence of crossings.

RLE proves its actual common-receiver spatial energy and the same-law
pathwise logarithmic clock. It leaves the singular crossing/affine-normal
trace and the signed communication current unpaid. Those limitations
are correctly stated in the candidate.
