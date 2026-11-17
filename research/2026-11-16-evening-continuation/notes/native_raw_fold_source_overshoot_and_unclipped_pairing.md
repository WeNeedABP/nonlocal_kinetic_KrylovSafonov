# Raw-fold source overshoot and the unclipped parent pairing

Date: 2026-11-17 UTC. Author: `/root/native_information`.
Identifier: **RFO26**, version 2.
Status: complete sharp-source refinement; independent audit requested.
The source commutator and good-sender curvature scope remain explicit.

FPT26 retained the outer clipping compensators because it used a
bounded clipped field. The actual two-anchor sharp range envelope
pays the RAW source overshoot as well. Consequently the raw affine
fold loss may be used directly on the same product source, with
uniform source-risk and old-parent-test errors. This removes the
need to introduce outer clipping Bregmans in that comparison. It
does not extend GSM's coercivity to its gray or outside-box senders.

## 1. Exact inherited sharp family and moment scope

Keep NLA's same normalized genuine first-source family, actual
ordinary parents mu_i, immutable bit I, and original birth S.
The source is B_i=m_i tensor eta with m_i=pi_x mu_i. Its total
mass on the fixed physical strip is structurally bounded. The old
product-born original law starts with compact X and the fixed
Student velocity density r; its selected finite mass has a fixed
positive normalization. There is no receiver cutoff or later
survival conditioning.

Choose 0<beta<min(1,sigma). Original increment-even maximal
estimates give uniform beta moments of X and V on the strip.
The natural whole-prefix density is bounded above by NLA7, so
the natural parents have the same uniform X beta moment. In
particular

    sup_t int (1+|x|^beta)m_i(t,dx)<=C.                (RFO1)

This bound also holds after integration over the unchanged S
marginal. The receiver laws eta and g/int g both have finite
beta moments. We shall use both, without identifying them.

CPB supplies classical W_j on [0,H], radii R_j increasing to
infinity, global bound M_j<=C_H(1+R_j)^alpha, and uniform
approximation to the SAME ancient U_alpha on the growing phase
box with error e_j->0 at fixed alpha. AHB3 gives, pointwise,

    dist(U_alpha(t,x,v),[0,1])
       <=C_H alpha [1+log R(t,x,v)] R(t,x,v)^alpha,
    R(t,x,v)<=C_H[1+|x|^(1/(1+sigma))+|v|],           (RFO2)

where R>=2 also covers the fixed true anchors. The constants are
structural on the prescribed strip. No normalized anchor has been
replaced by a synthetic endpoint.

## 2. Every fixed finite source overshoot moment is paid

Let 1<=p<infinity be fixed. Decrease alpha so that p alpha<beta/4.
Under either receiver probability eta(v)dv or g(v)dv/int g,
RFO1 gives E R^beta<=C. The elementary logarithmic estimate

    [1+log R]^p R^(p alpha)<=C_(p,beta) R^beta

therefore shows that the pth moment of the right side of RFO2
is at most C_p alpha^p.

On |x|,|v|<=2R_j, transfer this bound to W_j with the uniform
approximation error. Outside this box, use its actual global
bound and the same source moment:

    E[(1+M_j)^p 1_(|X|>2R_j or |v|>2R_j)]
                         <=C R_j^(p alpha-beta).       (RFO3)

This tends to zero at fixed alpha. Thus, for BOTH receiver laws,

    int dt int m_i(t,dx) int receiver(dv)
                 dist(W_j(t,x,v),[0,1])^p
                      <=C_p alpha^p+o_j(1).           (RFO4)

The same bound holds at any prescribed physical time at which the
parent is defined, using RFO1. It is the clipped near-bit source
error, rather than this overshoot, which is only known in the
stated time-integrated convention.

The underlying estimates likewise pay the pth moment of the raw
stopped-parent overshoot, including its true box overshoot:
use the AHB maximal beta bound before exit and
M_j^p P(tau_box<=H)<=C R_j^(p alpha-beta) at the true receiving
state. A gray exit remains inside the same range envelope. After
the original stop the raw parent field is frozen.

## 3. Raw near-bit source errors, with the correct two weights

Put f_j=clip_[0,1] W_j and H_raw=min(W_j,1-W_j).
At every real number W and bit i,

    |W-i|<=|clip W-i|+dist(W,[0,1]),
    |min(W,1-W)|<=|clip W-i|+dist(W,[0,1]).           (RFO5)

NLA9 supplies the exact time-integrated eta source budget for
|f_j-I|. Let delta=C alpha+o_j(1) include the displayed classical
errors, always with j removed at fixed alpha. RFO4--5 imply

    int_B (|W_j-I|+|H_raw|)<=C delta,
    int_B |W_j-I|^p<=C_p delta+C_p alpha^p+o_j(1).    (RFO6)

No L^p improvement of the clipped error has been presumed: its
pth power is bounded by its first power because it lies in [0,1].

For the heavier g receiver, first apply WMC12 ONLY to the bounded
clipped error. With a=sigma/(d+2sigma), Jensen over the finite
unchanged parent/time measure gives

    int dt int m_i(dx) int g(v)|f_j-i|dv<=C delta^a.

The raw overshoot has its separate RFO4 bound under g/int g.
Consequently

    int dt int m_i(dx) int g(v)
                       (|W_j-i|+|H_raw|)dv
                         <=C delta^a+C alpha+o_j(1).  (RFO7)

This is the norm needed by the COMPLETE large-tail ground
correction. It does not claim pointwise comparability of g and eta.

## 4. Raw stopped parent test and source-risk comparison

Define the raw stopped parent processes

    F_raw(t)=W_j(t wedge tau_*,Z_(t wedge tau_*)),
    H_stop(t)=min(F_raw(t),1-F_raw(t)).

CPB/CWF/GSM pay the original raw drift variation and raw bracket
by C delta. The natural change of measure adds the same full
jump bracket with g as in FPT3. Hence their natural drifts have
expected variation <=C sqrt(delta). The raw fold has a nonnegative
concavity compensator; its expectation is paid by raw drift plus
the sharp negative overshoot, rather than by an assumed lower
bound H_stop>=0. Its jump square is bounded by the raw W square.

The exact FPT7 integration by parts therefore also holds with
f,F replaced by W_j,F_raw, or H_f,H replaced by H_raw,H_stop.
Every fixed j is bounded; all subsequent estimates remove its
individual bound by RFO4 and the inherited bracket estimate.

Choose q_*>1 with q_*<min(d+sigma,d+2sigma), and let
p=q_*/(q_*-1). This fixed p is allowed in RFO4 after alpha is
made small. Parent velocity has its endpoint-ground q_* moment,
and the independent eta receiver also has a q_* moment. Thus
Holder on the full source/time measure yields

    int E[(1+|p_old|+|v_new|)
                   |W_j(t,X_t,v_new)-F_raw(t)|]dt
       <=C delta^(1/p)+C alpha+o_j(1).                (RFO8)

The same estimate holds for the raw fold difference. The parent
near-bit pth moment is treated by its bounded clipped error plus
the stopped raw overshoot, exactly as in RFO6. Therefore FPT8
and its polynomial current-source-posterior test remain valid
for these RAW fields, with a positive structural native power.
The endpoint primitives remain exact; a time-integrated source
bound does not pay every arbitrarily chosen endpoint separately.

At the current immutable source optimizer Z, use the same A_Z,
B_Z of FPT9 and the actual raw affine loss

    ell_raw=B_Z+A_Z W_j-C H_raw.

At W_j=I this is the original nonnegative matrix Brier loss.
Its raw-source corrector satisfies

    D_raw=E_B[A_Z(W_j-I)-C H_raw],
    int |D_raw|dt<=C delta.                           (RFO9)

No positivity of ell_raw away from the bits is asserted. Its
coarse/fine comparisons use the absolute error RFO9 with the
appropriate pointwise or integrated convention. Deterministic
weights with polynomial derivatives are handled as in FPT; a
new unbounded A-clock would require its own weighted error bound.

## 5. Exact residual after eliminating outer clipping

The complete raw product rule has no outer clipping compensators:

    D_Q ell_raw
      =D_Q B_Z+W_j D_Q A_Z+Gamma_Q(A_Z,W_j)
                    +A_Z A_Q W_j-C A_Q H_raw.         (RFO10)

WMC9 pays its mixed Gamma against an arbitrarily small multiple
of the full eta-weighted absolute second curvature of W_j.
WMC11 and RFO7 treat the natural ground corrections for W_j
and H_raw, with their explicit positive-power remainder. These
are interpolation estimates; they do not themselves bound the
fresh curvature.

The SAME smooth GSM row has pointwise fold coercivity only on
its original good-sender/equation-box scope. If a mixed estimate
is applied to the full eta source, split the resulting curvature
as good plus bad. The good part can be absorbed wherever the
available reserve has not already been spent. The bad part is
an EXPLICIT remaining fresh gray/outside-box curvature, not an
error paid by the small mass of that set. Restricting eta to good
receivers would also invalidate the unmodified product/translation
argument in WMC; no such restriction is made here.

Finally retain the exact literal product commutator

    C_B[phi]=E_(mu tensor eta)[(p_old-v_new)grad_x phi-L_Q phi].

For phi=A_Z(W_j-I)-C H_raw,

    C_B[phi]=(d/dt)E_B phi-E_B D_Q phi.                (RFO11)

For nonsmooth H_raw, RFO10--11 use FPT21's convention: first
smooth the fold and retain a finite mark annulus, then pass the
COMPLETE signed identity. No separate finite fresh integral of
each raw-fold operator is asserted by this notation.

Thus removing clipping does not remove the negative receiver
generator in the source. Any raw fold reserve used in D_Q phi
appears with the opposite sign in this commutator. RFO8 pays
the old-parent signed transport test, not a new independent
estimate of the second term of RFO11. The exact OPJ flux and
the true receiving exit terms remain unchanged.

## 6. Exact sources and scope

- AHB, research/2026-10-30-window/current_ancient_horizon_curvature_budget.md,
  1f03dfed40ed048469ae409ca9921d6bc36be82c: complete sharp range
  envelope, stable beta moments and true overshoot mechanism.
- CPB, 9c264371414cff9e6206dfe9c9abb6c36147c00d: complete original
  classical recovery, growing-box bound and stopped raw bracket.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, and GSM v2,
  56bc611c05c4d75045a0b37a1f0ff2e354fced1a: unchanged first-source
  normalization, natural law, counted fidelity and gray-stop scope.
- FPT26 v2, 52a197b9a4504b19e272aa8375aeb26b85d99c35; WMC26 v1,
  0f49016f992df19e9c2fb30a751ba2455959d3b1.

This refinement uses the actual sharp two-anchor geometry, not
arbitrary bounded harmonic U. It removes one unnecessary clipping
obligation in the raw test, while keeping the target-facing source
and curvature obligations visible. Separate written review is required.

Version 2 preserves v1 and explicitly restricts the moment parameter
to p>=1, as used in RFO6, and restates FPT's complete-signed-identity
convention for the nonsmooth raw fold. No estimate is changed.
