# Independent audit of the Galilean clock-variance tensor

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen provenance and verdict

The complete source `galilean_clock_variance_tensor_20261025c.md`,
authored by `/root/solution_overlap`, was independently read and
reconstructed at frozen Git blob
`066ae2b68d2c8aed1006de64561860ecbcc066ad`.
The complete FGR source was reread at
`e2d6723dab11f87cf9b7fcc5e4bf9878e3ce2981`, together with its independent
audit. SGC's integrated-receiving calculation had just been independently
reconstructed at `7540ebce62b34e188d41aa0c0a4dadaff125c4c8`.

The existing independent reviewer
`/root/phase_selection/audit_pas/audit_cantor` additionally checked the
precise parameter choice against the complete pinned SVB dependency,
blob `151c350cd656a8dbadee88bc50f1bc9d625b7c50`, fetched at upstream
commit `d6bad21a0c0023af9102b8f5b9270936961c94df`: SVB1 explicitly
chooses `max(1/2,sigma-1)<p_0<1` for sigma>1. Thus the new use of
`p=1+beta>sigma` follows from the actual cited choice, not from an
unstated inference that every possible sublinear barrier has this property.
No source or shared index was changed.

**Verdict: NO_GAP_FOUND**, unchanged, for the stated original-law
stopped-Dynkin setting and its legitimate pre-reset Cox/cap version.
The result is a structural upper bound on

    integral Q(y,u)^2 Var_Q(S | y,u) dy du,

and the corresponding ordinary-record expression. It is not an
affinity lower bound, a joint clock-density estimate, or the target
regularity theorem. In particular this review does not silently extend
FGR's shifted inverse occupation budget to an arbitrary added mechanism.

## GCT1: the bounded positive primitive flux

For sigma<=1, `p=1+beta>sigma` is automatic. For sigma>1, the pinned
SVB choice just recorded and beta>p_0 give the same strict inequality.
In all cases `1<p<2`. The clipped monotone h_beta is bounded and its
primitive is convex. On `|z|<=D` and `0<w<=L`, both z+w and z-w
remain in the region where the primitive equals `|z|^p/p`.

The second difference of this power is nonnegative and bounded by
`C_p w^p`, uniformly in z. Hence

    A_beta,v(z) <= C Lambda integral_0^L w^(p-1-sigma)dw < infinity.

This bound is uniform even at z=0 precisely because p>sigma. For the
lower bound, strict convexity makes the second difference positive for
every `|z|<=D`, `L/2<=w<=L`. These parameters range over a compact set
away from w=0, so the minimum is positive. The original lower stable
bound then gives `A_beta,v>=c_A>0`, independently of the actual source
state and its measurable kernel.

Holding that source state and kernel fixed, differentiation in z gives
the small-jump generator of h_beta in distributions. Since z=v-u,

    L_<L h_beta(v-u) = -partial_u A_beta,v(v-u).

Testing against a smooth receiving function and integrating by parts
therefore gives the positive sign in GCT1.3. A rigorous verification
first integrates the uniformly `C w^p` primitive second difference
against the derivative of the receiving test; p>sigma justifies the
Fubini step. No derivative of K with respect to its source state is
taken. Nor is a pointwise generator at v=u required.

The integrated h_beta observable is smooth in v: move distributional
derivatives onto the smooth compactly supported receiving test. Its
boundedness pays the entire original `|w|>=L` tail as a finite signed
source. Thus clipping does not delete large jumps or change the small
calculation where the power is used.

## GCT2: current identities, positive tensor and marginal mass

In backward time, the transport derivative supplies
`-(v-u)h_beta(v-u)=-|v-u|^p`. The small-jump calculation applied to
`H(u)F(X-uS,u)` supplies

    A_beta,V(V-u) [H'F + H F_u - S H F_y].

This gives the first current in GCT2.1, including its signs. Applying
the same formula with the common clock gate multiplied by S gives
the second current. The derivative of this clock weight, the survival
hazard, H' term, actual stopping endpoints and original tail are all
bounded finite sources. The survival need not be the pressure hazard:
FGR's proof uses only its upper hazard bound and `0<=xi<=1`.

FGR provides joint BV for M and M_S. Indeed its deterministic gates
are a and S a, with
`TV(S a)<=S_max TV(a)+||a||_1`. The receiving parameter is external
to the underlying path law and total survival hazard, as required
for the FGR/GJB parameter differentiation.

The matrix of joint phase measures is the integral of

    (S,-1) tensor (S,-1)

against the positive clock-phase Q measure, and hence is positive
semidefinite. Its row divergences in coordinates (y,u) are exactly

    partial_y Q_S2-partial_u Q_S = R_1-partial_y M_S,
    -partial_y Q_S+partial_u Q = -R_0+partial_y M.

Both are finite measures with structural variation. This calculation
uses no sign for the separate mixed pressure/flux determinant in SGC.

The raw receiving measure P is absolutely continuous in phase by the
path area formula: `(r,u)->(X_r-uS_r,u)` has Jacobian magnitude
`|V_r-u|`, whose zero set is dr du-null. Its source weights are
integrable, and X is Lipschitz before the bounded-source stop.
The joint clock-phase inequality `c_A P<=Q<=C_A P` then gives phase
absolute continuity of Q and its bounded-clock moments. Integrating
over y at fixed u gives

    integral Q(y,u)dy <= C_A T H(u)
                      <= C_A T ||H||_infinity,

using the inherited `0<=a<=1`. This is a uniform marginal bound;
it is not a uniform phase-density bound.

## GCT3: direct interaction estimate

Convolve the entire tensor with the same nonnegative compactly
supported smooth approximate identity in (y,u). Positivity is
preserved. Write the result as `[[S,m],[m,q]]`, reserving these
letters here for the smooth entries. The bounded clock range gives
`|m|<=S_max q`, `0<=S<=S_max^2 q`, and convolution preserves
`sup_u integral q dy<=C_mass`. The convolved divergences have
uniform L1 norms and satisfy

    q_u+m_y=F_0,       m_u+S_y=F_1.

Set `P(u,y)=integral_(-infinity)^y q(u,z)dz` and
`I(u)=integral P m dy`. Then `P_y=q` and, since m vanishes at
spatial infinity, `P_u=F_0^cum-m`. Direct differentiation gives

    I' = integral (F_0^cum-m)m + P(F_1-S_y) dy
       = integral (qS-m^2) + F_0^cum m + P F_1 dy.

The boundary term in the y integration vanishes because S has compact
support. Although P can be constant rather than zero far to the right,
it is bounded by C_mass and is multiplied there by zero S or m.
Compact support in u gives zero endpoint values for I when integrating
over the whole real u axis.

For each u, `sup_y |F_0^cum|<=integral |F_0|dy` and
`integral |m|dy<=S_max C_mass`. Thus the two errors have total
absolute value at most

    C_mass (S_max ||F_0||_1+||F_1||_1).

Since the tensor is positive, its determinant is nonnegative. The
integrated identity therefore bounds the determinant uniformly at
every smoothing scale. At common Lebesgue points of the original
L1 entries, the smoothing converges entrywise. Fatou applied to the
nonnegative determinants gives GCT3.3 without requiring separate
L2 bounds for Q or its moments.

Finally disintegrate the joint clock-phase measure against phase
Lebesgue measure. For almost every z=(y,u), let Q_z be the finite
clock fiber, whose mass is Q(y,u). Then

    Q Q_S2-Q_S^2
      = (1/2) integral integral (s-t)^2 Q_z(ds)Q_z(dt)
      = Q(y,u)^2 Var_Q(S | y,u).

The joint measure domination gives `Q_z>=c_A P_z` for almost every
z. The nonnegative double-integral formula therefore gives
`det T_Q>=c_A^2 det T_P` directly. No comparison of normalized
conditional variances alone is invoked. Scaling P to the actual
ordinary rate-q record multiplies its determinant by q^2.

## Exact limitation

The estimate is an upper budget on phase density squared times
conditional clock variance. It permits narrow clocks at high phase
density and does not compare the clocks of two labeled laws. Distinct
singular clock measures can satisfy such finite budgets. Neither this
tensor nor phase uniform integrability removes the joint clock from
SWG's solution label or removes SWG's gradient-error norm. No repair
is requested.
