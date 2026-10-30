# A fixed-coarse-Gaussian current criterion from discounted actual cohorts

Date: 2026-10-30. Author: `/root/same_law_clock`.
Status: complete auxiliary construction and necessary current divergence,
subject to independent audit. The required upper current estimate is open.

This reorganizes the source/age route with an actual exponentially
discounted recent population. It keeps a FIXED positive Gaussian velocity
observation and has no derivative in the age parameter. It uses the
already established GMS whole population and TSE fixed transverse source.

## DGC1. Actual discounted cohorts and their exact equation

Use the whole population

    mu_t=E[(2-W_t)delta_(Z_t)],       W_t=2^(-N_t),

with the full equation retained. Its selected original jump births have
weights `W_(r-)/2`. Let b_r denote that weight times the TSE acceptance
indicator (departure base in the fixed compact E, bounded incoming
velocity, and a fixed transverse receiving gap). The actual fixed
subsource is S_tr, of positive total spacetime mass L. It lies in a
compact interior time strip with positive margins from zero and T.

For each h>0 define

    Z_h(t)=sum_(accepted births r<=t) (b_r/h)exp(-(t-r)/h),
    n_h(t)=E[Z_h(t)delta_(Z_t)].                            (DGC1)

Each accepted birth is followed along its ORIGINAL future history.
There is no new continuation law. Since
`sum_(r<=t)b_r<=1-W_t<=2-W_t`,

    h n_h(t)<=mu_t.                                       (DGC2)

The weight decays at rate 1/h between accepted births. The exact
forward equation, in the history-preserving weak sense, is

    (partial_t+v.grad_x)n_h=L^*n_h+(S_tr-n_h)/h.            (DGC3)

The old whole population satisfies

    (partial_t+v.grad_x)mu=L^*mu+S_all,

where S_all is the complete positive old birth source. The displayed
collision notation means the actual row along each weighted history;
it does not assert that conditioning on state produces the same row
for every population. The collision bound below does not need that
extra assertion.

The integrated mass of n_h is at most L. Its deficit from L is at most
`L exp(-delta_T/h)`, where delta_T is the terminal margin of S_tr.
By right continuity after actual births and dominated convergence,

    dt n_h(t) -> S_tr                                     (DGC4)

narrowly as h decreases to zero. The initial population n_h(0) is zero.

## DGC2. The same fixed carrier has a linear escape bound

Let N_h be the base projection of `dt n_h(t)`. TSE's actual conditional
maximal estimate and fixed transverse receiver give zero occupation of
E on every sufficiently short good postbirth path. The bad probability
at age a is at most C a. Integrating against the exponential age density
therefore gives

    N_h(E)<=C h+C exp(-h_0/h).                             (DGC5)

The large-age tail uses only the fixed total source mass. The same
occupation interpretation as TSE is retained: no assertion about every
instantaneous hit of E is used.

## DGC3. Fixed Gaussian observation gives all finite source-ratio moments

Fix once and for all a velocity standard deviation R>0. Write G_R for
the centered Gaussian covariance `R^2 I`. Convolve only in velocity:

    m=G_R *_v mu,
    n=G_R *_v n_h,
    S=G_R *_v S_tr.

The selected source uses incoming velocities bounded by B and receiving
increments bounded by R_src. Its receiving velocities are therefore
bounded by `B+R_src`. Let m_B be the old base measure restricted to
incoming `|v|<=B`. The actual source construction gives

    lambda_tr<=A_0 m_B                                   (DGC6)

for the fixed source constant A_0. This is stronger than merely
`lambda_tr<=A_0` times the whole base measure.

Disintegrate against a common base measure. At the observed velocity y,

    m(z,y)>=m_B(z) inf_(|v|<=B)G_R(y-v),
    S(z,y)<=A_0 m_B(z)
                         sup_(|u|<=B+R_src)G_R(y-u).

Hence the source density ratio `a_S=dS/dm` exists and satisfies

    a_S(z,y)<=C_R exp(C_R|y|),        S-almost everywhere.  (DGC7)

The source itself is a Gaussian mixture with bounded centers. It follows
that, for every finite q>=1,

    integral a_S^q dm=integral a_S^(q-1)dS<=C_(q,R)L.      (DGC8)

No small-R uniformity is claimed. R is a fixed positive observation
width, which is sufficient for the base uniform-integrability
contradiction.

Let `p=1+epsilon`, `0<epsilon<1`, and `r=n/m`. Holder's inequality on
the part of m above E, with exponents `1/(1-epsilon)` and `1/epsilon`,
now gives

    integral S r^epsilon
       <=(integral_E a_S^(1/(1-epsilon))dm)^(1-epsilon)
                          (integral_E n)^epsilon
       <=C_(p,R)[N_h(E)]^epsilon
       <=C_(p,R)h^epsilon                               (DGC9)

for sufficiently small h. This proof uses no claim that the recent
conditional velocity law stays Gaussian. It uses only the fixed source
and the raw-base escape bound.

## DGC4. A direct Gaussian collision bound retaining the entire row

For every centered increment-even row with the stable upper bound,

    L_k G_R(z)>=-C_R G_R(z),       C_R=C(d,sigma,Lambda)R^(-sigma).
                                                               (DGC10)

Indeed

    [G_R(z+w)+G_R(z-w)]/(2G_R(z))
       =exp(-|w|^2/(2R^2))cosh(z.w/R^2)
       >=exp(-|w|^2/(2R^2)).

Integrating its negative part against the stable upper bound gives
DGC10. The corresponding Gaussian-convolved collision density c_f for
any positive weighted population f consequently has

    c_f>=-C_R f_R,
    integral c_f=0,
    integral(c_f)_+<=C_R mass(f).                         (DGC11)

The zero mass and absolute integrability follow by the centered
second-difference L1 estimate for a Gaussian. These statements remain
true after any common positive spatial convolution.

If `n<=M m`, the collision contribution to `H_p=integral m r^p` is

    p integral r^(p-1)c_n
      -(p-1)integral r^p c_m
       <=C_R[p M^(p-1)mass(n)+(p-1)H_p].                  (DGC12)

This bound is deliberately stated with its additive cap term. It does
not assert the stronger small-(p-1) multiplicative bound available for
the polynomial-tail observation. For DGC2 the cap is `M=1/h`, and the
additive term will be harmless after multiplying by h because p<2.

## DGC5. The exact fixed-Gaussian spatial current

Temporarily add a Gaussian spatial convolution with covariance `e I`,
e>0, to all three populations. Use the notation m_e,n_e,S_e and
`r_e=n_e/m_e`. Their physical spatial fluxes satisfy the exact Gaussian
identities

    J_e=y m_e+R^2 grad_y m_e,
    K_e=y n_e+R^2 grad_y n_e.

Thus the signed power-entropy transport production is

    P_(h,e)(t)
       =p(p-1)R^2 integral m_e r_e^(p-2)
                             grad_y r_e.grad_x r_e dx dy. (DGC13)

It is not nonnegative. This is the mixed covariance derivative in the
fixed-coarse-Gaussian rectangle, not an absolute commutator estimate.

At fixed h,e,R the cap, the Gaussian observation, and the GMS moments
justify the entropy chain rule by bounded truncation and spatial
cutoffs. Equivalently use the already established fixed-parameter
entropy chain with these Gaussian fluxes. All collision terms are
integrable by DGC11; the Gaussian score bounds and cap make the
regularized mixed current finite. The positive old source contributes
`-(p-1) integral S_all,e r_e^p`, which is nonpositive and may be dropped.
The initial entropy is zero and the terminal entropy is nonnegative.
Integrating the resulting inequality in physical time gives

    [p/h-(p-1)C_R] H_(h,e)
       <=P_(h,e)+(p/h) B_(h,e)+C_R p L h^(-(p-1)),         (DGC14)

where

    H_(h,e)=integral_0^T integral m_e r_e^p,
    P_(h,e)=integral_0^T P_(h,e)(t)dt,
    B_(h,e)=integral S_e r_e^(p-1).

No derivative in h and no artificial age boundary were introduced.

## DGC6. Ordered removal of spatial observation and the current gate

At fixed h,R, common spatial Gaussian observation approaches the exact
base observation. The bounded cap and conditional-expectation
approximation give

    H_(h,e) -> H_(h,0),
    B_(h,e) -> integral S r^(p-1),        e ->0.            (DGC15)

For the second limit, DGC8 gives `S<<m`; convergence in probability
under the old measure transfers to S, and the cap gives bounded
domination at this fixed h. This is an ordered fixed-parameter passage,
not a joint h/e limit.

Put

    P_h^*=liminf_(e->0) P_(h,e).

For small h, DGC9 and DGC14--15 imply

    H_(h,0)
       <=(2h/p) P_h^*
                  +C_(p,R)[h^(p-1)+h^(2-p)].              (DGC16)

The signed current is retained in this statement, and may have infinite
liminf. Both explicit error terms tend to zero because `1<p<2`.

On the other hand,

    H_(h,0) -> infinity       as h ->0.                    (DGC17)

This follows from the same base escape argument as RSE, now applied to
the discounted cohort. If a sequence of H_(h,0) were bounded, the
densities n/m would have a weakly convergent Lp subsequence with respect
to the ONE finite measure m. Narrow convergence DGC4 identifies its
measure limit with S. But the bounded base indicator `1_E` is an
admissible weak-Lp test: DGC5 makes its limit zero, whereas `S(E)=L>0`.
This is a contradiction. The fixed Gaussian observation leaves base
mass unchanged, so it does not alter that argument.

Consequently the singular-base scenario forces the precise divergence

    h P_h^* -> +infinity.                                 (DGC18)

A signed bound `P_h^*<=C/h` for these actual discounted cohorts at ONE
fixed Gaussian velocity width R would already contradict DGC18 and
exclude the singular base component. A bound uniform in R down to zero
is not required for this particular criterion.

## DGC7. Remaining obligation

The discounted construction gives actual populations, a fixed source,
the original whole denominator, an exact cap, an integrable positive
birth term, and a fixed-positive-velocity-observation current gate. It
also supplies a simple Gaussian collision estimate at that fixed width.

What is not proved is the upper bound on the signed mixed current in
DGC18. Its spatial observation must still be removed before taking h
to zero. The covariance-face transport equation may help estimate that
current, but positivity of a covariance cone or global endpoint
nonconcentration alone does not supply the missing boundary estimate.
No phase density, scalar identification, or unrestricted Holder result
is inferred here.
