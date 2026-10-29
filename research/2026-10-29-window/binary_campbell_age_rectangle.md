# The original receiver cohorts have an exact two-age entropy balance

Date: 2026-10-29. Author: `/root/binary_current`.

**Status:** written actual-law interface and quantitative necessary
budget; author reconstructed; independent review requested. The original
mixed-current upper bound and the exact target remain unresolved.

This note continues every selected receiver under the FULL ORIGINAL
process. It does not suppress future selected jumps and does not invoke
a subsolution realization with a replacement coefficient. Birth time
and physical age are retained in the observation. This avoids the
additional killing/prediction term of a last-reset decomposition.

## CAR1. A finite fresh-velocity source and its conservative cohorts

Work on [0,T] with the original tagged sharp-family law from ORT,
or with an actual LSP limit. Both tag probabilities are at least p_*>0
and the phase beta moment is uniformly bounded. Choose R0 large enough
that

    P(I=i,|V_t|<=R0)>=p_*/2,       i=0,1,

for every deterministic t. Let chi_R be a smooth function equal to
one on B_R0 and supported in B_(2R0), with values in [0,1].
Use CBR3's smooth probability density r_ell and choose q>0 so small
that the finite receiving subkernel

    J_z(dv')=q chi_R(v)r_ell(v')dv'                 (CAR1.1)

is dominated by the ORIGINAL jump measure at every phase point.
CBR3 gives an explicit such q using the cutoff 2R0. Mark this
channel, but do not remove any jumps. Its count has rate at most q.

Fix S,A>0 with S+A<=T. For every selected jump tau<=S, record its
birth time s=tau and the original future path (I,Z_(tau+a)), 0<=a<=A,
together with whatever original control history is needed. Define
the finite Campbell measure by summing these records in expectation.
Disintegrate it in s. Its initial tagged phase marginal is exactly

    rho_s(dx,dI,dv')
       =q E[chi_R(V_s)delta_(X_s,I)](dx,dI)r_ell(v')dv'. (CAR1.2)

This is the original receiver compensator. Its total mass r_s is
independent of cohort age and satisfies

    q p_*<=r_s<=q,
    rho_s(I=i)>=q p_*/2.                            (CAR1.3)

The normalized initial laws have uniformly bounded beta moments:
the receiving velocity has the fixed r_ell moment, and the departure
position is bounded in beta moment before division by the positive
lower mass in (CAR1.3).

For almost every birth time s, the normalized future cohort is a
conservative kinetic martingale law with the ORIGINAL even stable
characteristics after its birth. To verify this, apply the original
test-martingale identity between tau+a and tau+b at each selected
stopping time tau, multiply by a bounded cohort-past test and a
bounded function of tau, and sum the finite expected count. Optional
sampling and then disintegration in tau prove the claim. Retaining
the original past as an initial latent record is permitted; no
Markov property or restart uniqueness is needed.

Different cohorts may correspond to different births on the same
original path. This causes no new dynamics. It merely weights
original occupation by a finite selected-jump count. In particular,
the current below is always computed under its own actual cohort,
with its original latent coefficient.

## CAR2. Readability and the unclipped field survive the source bookkeeping

For an LSP law suppose I=chi(t,X_t) for dt times P-almost every
point. The same equality holds at almost every selected birth:
compensation samples the departure set with a bounded rate, and
position does not jump. It also holds for almost every cohort age,
because

    E sum_(tau<=S) integral_0^A
      1_(I!=chi(tau+a,X_(tau+a)))da
       <=E integral_0^T N_T
                       1_(I!=chi(t,X_t))dt=0.        (CAR2.1)

The last equality uses that the exceptional physical-time set has
zero length on almost every original path and N_T is finite there.
Thus the source bookkeeping does not lose the actual spatial tag.

For the finite-alpha family, ORT3 applies to the channel (CAR1.1):
its rate is bounded, and its fresh receiving density pays the
overshoot moment. If delta_s is the normalized initial clipped
deficit of cohort s, then

    integral_0^S r_s delta_s ds<=C alpha L_alpha.     (CAR2.2)

The EXACT original unclipped field is a martingale on each cohort,
by the optional-sampling argument in CAR1. Uniform cohort phase
moments and the global sharp-profile range estimate give uniform
O(alpha) mean overshoot and O(alpha^2) squared overshoot at every
age. Therefore

    sup_(a<=A) E_s|clip(M_(s+a))-I|<=delta_s+C alpha,
    E_s[M_(s+A)^2-M_s^2]<=C(delta_s+alpha).          (CAR2.3)

For the second inequality use M^2<=M+an O(alpha) mean overshoot
error at the terminal age, and M_s-M_s^2<=|clip(M_s)-I| plus the
same initial overshoot error. The linear martingale means cancel.
This pays the full martingale bracket, including any continuous
part, and hence the original jump energy. Integrating in birth time
with weight r_s gives O(alpha L_alpha) for these source-cohort budgets.

## CAR3. Exact two-age current identity and its triangle boundary

Keep birth time s observed. Under its unnormalized cohort of mass
r_s, use the same standard SFC future copy at observation horizon h.
Let D_s(a,h) be the posterior variance of I, in unnormalized form,
at physical age a. Let T_s(a,h) be the full signed passive binary
current for the original residual k-A_copy. The tag has no live-color
source. The exact identity is

    (partial_a-partial_h)D_s(a,h)=-T_s(a,h).         (CAR3.1)

For 0<epsilon<H<=A integrate over

    Triangle_(epsilon,H)={a>=0,h>=epsilon,a+h<=H}.

The vector (1,-1) is tangent to the diagonal a+h=H, so that edge
cancels exactly. The result is

    integral_Triangle T_s da dh
       =integral_epsilon^H D_s(0,h)dh
                -integral_0^(H-epsilon)D_s(a,epsilon)da. (CAR3.2)

All quantities for positive epsilon are ordinary integrable currents.
For a readable limiting cohort, bounded convergence makes the last
edge tend to zero. Thus the signed limit is

    lim_(epsilon down to 0) integral_Triangle T_s
                          =integral_0^H D_s(0,h)dh>0. (CAR3.3)

The strict positivity follows from the positive tag masses and the
positive reference density at every h>0. The initial uncertainty
edge has not disappeared merely because the INITIAL current has a
finite normalized curvature integral.

## CAR4. A log-risk strip makes the positive-age obligation explicit

Put d_s=D_s/r_s in (0,1/4]. For 0<a0<H<=A and epsilon<a0 define

    Strip_(epsilon;a0,H)
          ={a>=0,h>=epsilon,a0<=a+h<=H}.

Both sloping boundaries are tangent to (1,-1). Applying the same
calculation to log d_s gives the exact formula

    integral_Strip T_s(a,h)/D_s(a,h) da dh
       =integral_a0^H log d_s(0,h)dh
           -integral_(a0-epsilon)^(H-epsilon)
                                      log d_s(a,epsilon)da. (CAR4.1)

The initial term is finite and uniformly bounded below for these
cohorts: (CAR1.3), the uniform initial phase moment, and positivity
of the copy imply d_s(0,h)>=c_(a0,H)>0 on this fixed positive-h
interval. No assertion about log d_s(0,h) at h=0 is needed.

For a readable LSP cohort, the last term tends to minus infinity
on any fixed positive-length interior age subinterval, by Fatou
applied to -log d_s(a,epsilon). Consequently

    integral_Strip [T_s/D_s]_+ da dh ->infinity,

and the same holds for CBR's finer positive-before-mark current
R_s and curvature upper bound B_s. This conclusion holds for
arbitrarily small fixed a0,H>0. It is an integrated positive-age
statement; no unjustified pointwise-in-age integrability claim is made.

By contrast CBR2 gives on the literal initial receiver edge

    integral_0^H B_s(0,h)dh<=C log(1+H/ell^sigma),    (CAR4.2)

uniformly in s and in the spatial tag geometry. Equations
(CAR4.1)--(CAR4.2) precisely isolate the missing propagation step:
a readable tag would require loss of this integrability inside
every positive-age strip despite the finite fresh-source edge.

## CAR5. A quantitative finite-alpha version remains on the original law

The same conclusion has a useful prelimit formulation. Let
E_alpha(h) be the original bounded-classifier loss integrated over
physical time from ORT4; for h=exp(-s0),

    E_alpha(h)<=C[(L_alpha/s0)^theta0+exp(-c s0)],
    L_alpha<=s0<=p/alpha.                            (CAR5.1)

Use this ORIGINAL classifier as an estimator on each cohort. Its
combined cohort loss is at most

    E integral_0^T N_T loss(t,Z_t+Y_h)dt.

Apply ORT2 on the product probability space with an independent
uniform physical time and the independent reference noise. The
count exponential bound is unchanged. Therefore

    integral_0^S integral_0^A D_s(a,h)da ds
                  <=C E_alpha(h) L(E_alpha(h)),      (CAR5.2)

where L(epsilon)=1+log(1/epsilon)/log(e+log(1/epsilon)), with
harmless fixed-horizon constants and the convention epsilon=0.
This is not an unproved domination of a conditioned posterior by
the original posterior: it uses a common bounded estimator and
the exact finite-count multiplicity of the Campbell measure.

Let Etilde_alpha denote the right side of (CAR5.2). Integrate
(CAR4.1) in s and use Jensen on its last edge. The lower mass bound
r_s>=q p_* permits replacement of D_s by d_s in that estimate.
Uniform coarse overlap on the initial edge gives

    integral_0^S integral_Strip R_s(a,h)da dh ds
       >=S(H-a0) log(1/Etilde_alpha(epsilon))-C.      (CAR5.3)

For example epsilon_alpha=exp(-L_alpha^2) has
Etilde_alpha(epsilon_alpha)->0. More explicitly one may use
Etilde_alpha<=C L_alpha^(-theta0)(1+log L_alpha), so the
right side of (CAR5.3) grows at least as a positive multiple of
log L_alpha, up to lower-order logarithms. At the same time

    alpha^gamma log(1/epsilon_alpha)->0

for every fixed gamma>0. Thus the required divergent INTERIOR
mixed budget persists even at a cutoff affordable for all such
small one-color current errors.

Likewise, (CAR3.2), the uniform lower initial uncertainty on
h in [H/2,H], and (CAR5.2) give a positive order-one lower bound
for the integrated signed mixed current on the age triangle for
all sufficiently small alpha. Revealing the binary tag makes each
immutable-label branch current zero; it does not pay this mixture
current or remove its initial uncertainty edge.

## CAR6. Why no automatic source-to-interior upper bound follows

The finite fresh-source curvature estimate concerns age a=0.
The exact age equation controls only the directed derivative
partial_a-partial_h of the risk. It contains no estimate for the
age derivative of posterior curvature. Consequently integrating
it does not turn (CAR4.2) into an upper bound on (CAR5.3).

A last-selected-jump decomposition would add another term rather
than remove this problem: its age cohorts have a negative receiver
gain term, which contributes MINUS the nonnegative receiver
prediction loss evaluated with the OLD cohort posterior. That
cross-posterior loss is not the new receiver's own Bayes risk.
It must be paid separately if such a decomposition is used.

The present conservative Campbell construction avoids that extra
term and retains exactly the original tagged evolution. A closure
must now bound the positive-age curvature/reveal current using
the original sharp field, its paid source energy, or another
genuine property of the common-state dynamics. No such upper
bound is claimed here.

## Exact dependencies

- `binary_original_receiver_count_trace.md`, blob
  `6f4bb53e0c99b94fac3487e471218befbbbdd5ee`, ORT1--5.
- `binary_curvature_budget_and_fresh_receiver.md`, blob
  `5dd3b3572b229db29b7b87e036d95964a0d24507`, CBR1--3.
- `../../standard_unrevealed_future_copy_balance_20261027a.md`, blob
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`, SFC1--3.
- `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
  blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, original
  martingale and range/moment bounds.

No NSR realization, replacement kernel, survival-normalized law,
or Markov uniqueness assumption is used in this note.
