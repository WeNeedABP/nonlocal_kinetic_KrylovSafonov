# Independent reconstruction: quantitative retained-source coverage

Date: 2026-11-01. Reviewer: `/root/lower_activity/coverage_audit`.

CANDIDATE_VERSION: `lower_activity_quantitative_retained_coverage.md`, Git blob `91ae9d52d9400319cdf600946c9369596c658524`. The reviewer first independently reconstructed the theorem packet, then read this complete written version.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent mathematical reconstruction from the stated hypotheses and the inherited RSC fresh-mark definition.
SCOPE_CHECKED_AND_NOT_CHECKED: quantitative spacetime inverse moments and source logarithms for an all-mark retained source; no transverse-only cohort estimate, physical-current contraction, or unrestricted Holder theorem.
VERDICT: NO_GAP_FOUND in the written auxiliary proof, subject to the explicit observation and source-domain qualifications below. This is not formal verification.

## 1. Precise statement reconstructed

Let the original jump compensator be

    k_t(w)|w|^(-d-sigma) dw dt,       0<sigma<2,

on a fixed ball, with predictable `lambda<=k<=Lambda`. Let a fixed compact finite receiver `q Gamma(w)dw` be dominated by this compensator; suppose `Gamma>=g0>0` on a smaller ball. Auxiliary fresh selection seeds do not enter the original path/control. Define

    p_t(w)=q Gamma(w)|w|^(d+sigma)/k_t(w),   0<=p<=1,
    A_t=1_S(t,X_t),
    J_h(t)=sum_(t-h<u<=t) A_u p_u,
    Q_T=sum_(u<=T) p_u,
    theta=sigma/(d+sigma).

The base path X is continuous and adapted, so A is predictable for a fixed Borel set S. All statements below concern `dt times probability` and `h<t<T`; they are not assertions at every deterministic time.

For `0<h<=min(1,T)` and `0<p<theta`,

    E integral_h^T A_t J_h(t)^(-p) dt <= C_p T h^(-p/theta).       (A1)

Let `C_h(t)` be RSC's actual sum of selected birth weights `W_(u-)/2` in `(t-h,t]` with base in S, and set

    c_h(t)=E[C_h(t) | complete original path/control].

Then

    E integral_h^T A_t (c_h(t)/h)^(-p)dt
                              <= C_p T h^(-pd/sigma).            (A2)

For the actual recent law with weight `C_h/h`, its density b_h relative to original occupation satisfies the same bound on S after every observation retaining the current time and S-membership. In particular it holds at exact `(t,x,v)`, exact `(t,x)`, or exact `(t,x)` with any additional velocity observation.

## 2. Essential lower-activity calculation

For Laplace parameter z define

    psi_t(z)=integral (1-exp(-z p_t(w))) k_t(w)|w|^(-d-sigma)dw.

On the smaller ball, `p_t(w)>=c |w|^(d+sigma)`. Integrating over the annulus whose lower radius is `z^(-1/(d+sigma))` shows, uniformly in history,

    psi_t(z)>=c1 z^theta             for z>=z0.                    (A3)

This is the precise use of the stable small-jump LOWER bound. For a finite-activity receiver restricted away from zero, psi is bounded and (A3) fails.

Partition `[0,T]` into intervals I of length at most h. For an interval starting at a, put

    F_t=exp(-z sum_(a<u<=t) A_u p_u).

Its predictable finite-variation compensator is

    -F_(t-) A_t psi_t(z)dt.

Finite cutoffs justify this identity first; boundedness of F, integrability of the p-sum, and monotone approximation remove them. Therefore

    integral_I E[A_t F_t]dt <= 1/(c1 z^theta).                     (A4)

At Lebesgue-almost every time t in I with t>h, `(a,t]` is contained in `(t-h,t]`, so `exp(-z J_h(t))<=F_t`. Summation gives

    E integral_h^T A_t exp(-z J_h(t))dt
       <= min(T, C(T/h+1) z^(-theta)),       z>=z0.                (A5)

No independence between A, the coefficient, and the jump history is used. In particular no conditioning on a future visit event is hidden in (A4).

The Mellin identity `x^(-p)=Gamma(p)^(-1) integral_0^infinity z^(p-1)exp(-zx)dz`, together with Tonelli, proves (A1). Split the integral at a constant multiple of `h^(-1/theta)`. The tail converges exactly for `p<theta`. This also implies `J_h>0` at occupation-almost every S-point, reproving RSC's qualitative conclusion.

## 3. Fresh-mark weights and posterior passage

Fresh-seed conditioning gives the exact product

    c_h(t)=(1/2) sum_(t-h<u<=t) A_u p_u
                                   product_(r<u)(1-p_r/2).

Since `-log(1-p/2)<=p` on `[0,1]`,

    c_h(t)>=(1/2) exp(-Q_T) J_h(t).                                (A6)

The original compensator satisfies `integral p_t(w)k_t(w)nu(dw)<=q`. For every a>0, `exp(ap)-1<=(exp(a)-1)p`; the exponential jump formula, localized if necessary, gives

    E exp(a Q_T)<=exp(qT(exp(a)-1)).                               (A7)

Thus Q_T has every exponential moment, uniformly over the original predictable rows. Choose r>1 with pr<theta. Holder's inequality for the measure `A_t dt dP`, (A1) at pr, and (A7) prove (A2). The exponent is

    p-p/theta=-pd/sigma.

For an observation O retaining A_t, the density is `b_h(O)=E[c_h/h | O]`. Convexity of `x -> x^(-p)` and conditional Jensen give the asserted posterior estimate. If the reference is the `2-W` old population, its density relative to original occupation lies between one and two; the inverse-moment integral changes by at most `2^(p+1)`.

The retained-S observation qualification matters. One cannot simply restrict Jensen to S after an observation which forgets whether the original point was in S. Spatial Gaussian convolution requires the separate source argument below.

## 4. Source-log consequence, including common spatial blur

Fix an interior time band so that h is smaller than its left endpoint. Suppose the fixed receiving source after velocity observation obeys

    S_R<=C_R 1_S m_R,

where m_R is the old population under that same observation. This is the inherited bounded-increment rational-moderation source domination, not receiving-phase domination before velocity observation. Let the source mass on the band be L>0.

At exact base observation, normalize `S_R/L` and `1_S m_R`. The former has bounded relative entropy to the latter. Apply the entropy variational inequality to `p log_-(b_h)`, using (A2). It follows that

    integral S_R log_-(b_h)
                   <= (d/sigma)L log(1/h)+C.                      (A8)

The constant depends on the fixed source, receiver, horizon, p and structural parameters, but not on h. A coarser `C(1+log(1/h))` form follows immediately. The coefficient in (A8) is not multiplied by the moderation constant because the normalized entropy variational inequality is used instead of direct source domination.

Here is a valid common-spatial-blur passage. Write `a_e=(1_S m_R)*gamma_e`, `b_e=(1_S n_R)*gamma_e`, while m_e,n_e are the complete observed populations. Then

    n_e/m_e >= (b_e/a_e)(a_e/m_e),     S_(R,e)<=C_R a_e.

The inverse-power perspective is convex, so

    integral a_e (b_e/a_e)^(-p)
           <= integral_S m_R (n_R/m_R)^(-p).

Normalize `S_(R,e)` and `a_e` and use the entropy variational inequality again. The extra classifier logarithm is uniformly paid: for P equal to normalized source, the relative-entropy chain identity and nonnegativity imply

    E_P log(m_e/a_e) <= log(C_R M/L),

where M is the complete old mass on the fixed band. Consequently (A8) holds uniformly in e for the complete ratio `n_e/m_e`. This proves fixed-h uniform integrability of its source negative logarithm; it does not establish a spatial-current trace or a uniform bound after division by h.

## 5. Remaining limitations checked

1. The proof applies to ALL selected marks retained by a predictable base mask S. The actual cohort is unchanged; only the auxiliary seed expectation is used.
2. If an additional endpoint acceptance demands a fixed nonzero normal increment, its mark probability vanishes near w=0. The corresponding killing exponent no longer grows like `z^theta`. Neither (A3) nor the recent inverse-moment conclusion transfers to that transverse-only cohort by domination in the required direction.
3. Common-field geometry may constrain such transverse source births, but no argument here supplies a lower bound on their accumulated accepted probability at current S-points. This is an additional mathematical obligation.
4. The O(log(1/h)) source cost is compatible with entropy divergence as h tends to zero. It does not yield the strict coefficient `kappa<1` in the requested physical-current estimate.
5. The complete non-A clock label is not automatically an allowed posterior observation in this argument: its construction can reveal the fresh selection seeds. The proof is on the ordinary actual law and retains exactly the seed-independent observations stated above. A new labeled proof would be required before using this as an RDG6 estimate.
6. The exact unrestricted Holder target is unchanged and unresolved.

MOST_FRAGILE_STEP_RECONSTRUCTED: the lower killing exponent (A3), blockwise predictable compensator identity (A4), and restriction-compatible posterior Jensen. These were derived without a frozen-prior comparison or a conditional Poisson independence assertion.
SOURCE_AND_HYPOTHESIS_CHECKS: inherited RSC fresh marking convention; all other displayed estimates proved directly above. No external theorem beyond elementary conditional Jensen, Holder, the exponential jump compensator formula, and Tonelli/Mellin integration is load-bearing.

## 6. Written-source audit addendum

The complete LRC1--7 source was read after the independent calculation. Its equations LRC1--8 match (A3)--(A7) and the posterior passage above, including the exponent `d/sigma`. Its coarser source estimate LRC11 is valid; (A8) supplies a strengthened leading coefficient on every fixed source band of positive mass.

The LRC11 uniform-integrability sentence can also be justified explicitly. The first logarithmic factor is paid by a smaller inverse-power exponent. For the classifier factor, if `z=log(m_e/a_e)>J>1`, then

    integral S_(R,e) z 1_(z>J)
                  <= C_R M J exp(-J).

Indeed `a_e/m_e=exp(-z)` and `z exp(-z)` is decreasing for z>1. This gives uniform tails independently of the spatial width. The source domain throughout is `h<t<T`; to discuss a source independent of h, restrict once to an interior band and subsequently take h below its left endpoint.

LRC6 correctly identifies the missing lower-killing premise for transverse acceptance. It does not claim that arbitrary original small jumps can be reclassified as accepted transverse births. LRC7 correctly retains the full-clock-label limitation and the unresolved strict physical-current coefficient.
