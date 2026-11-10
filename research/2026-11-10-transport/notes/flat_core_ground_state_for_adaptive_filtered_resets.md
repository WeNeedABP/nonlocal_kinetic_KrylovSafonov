# A flat-core ground state for adaptive filtered resets

Date: 2026-11-10 UTC. Authors: /root and /root/old_prior_current.
Abbreviation: **FCG**.
Status: limited native change-of-law theorem; independent audit requested.
Version 2 makes the inherited admissible original birth class explicit.
Version 1, blob 2c36a31bc3db7ce3f7bbf4bf4fbbd5cec0d9b0a5, is preserved at
../versions/flat_core_ground_state_for_adaptive_filtered_resets_v1.md.
The transformed filtered receiver and its changing proposal intensity remain
explicit. No heterogeneous-current estimate or communication theorem is proved.

A ground state equal to one on the whole bounded reset receiver has a
nonnegative filtered-reset potential. Its lower potential bound is therefore
independent of the reset rate. The resulting bounded path likelihood restores
linear spatial fidelity and an endpoint velocity moment above one. The
transformed proposal count is NOT Poisson; inverse-intensity shot weights,
rather than the old constant-rate weights, retain HST's source comparison.

## 1. Fix the bounded receiver before changing the rate

Use the actual adaptive-reset law of CAV/NPC on [0,T]. Its generator is

    A=v.grad_x+L_b+J,
    J=M(P-Id),       M>=1 finite.                           (FCG1)

P is the full proposal receiver, including null proposals. Every nonnull
receiver belongs to one FIXED ball B_R. The even base row remains in RRP's
fixed elliptic perturbation class. The initial law is a genuine product

    mu_0(dx,dv,di)=xi_i(dx) eta(v)dv,

where eta is fixed and positive and is chosen in NPC/PFA's admissible
original birth class, including their required initial moment and native
range hypotheses (for example the fixed Student birth used there). The
total initial mass is normalized to one. Arbitrary positive eta without
those inherited original native inputs is not asserted. The same proof works fiberwise for a finite common birth measure.
A common bounded spatial birth restriction is allowed, retaining both
colors when needed.

All constants below can depend on R, T, the fixed birth velocity density
and the structural parameters. They do NOT depend on the finite M, h,
alpha or the classical derivatives. No uniformity in a growing R is claimed.

Let m=d+sigma>1. Choose a smooth positive g=g_R satisfying

    0<g<=1,       g=1 on B_R,
    g(v) comparable to <v>^(-m),
    bounded logarithmic first and second derivatives.       (FCG2)

A smooth flat interpolation to a fixed natural Student tail has these
properties. It also has the absolute centered bound

    int |g(v+w)+g(v-w)-2g(v)| nu(dw) <= C_R g(v).             (FCG3)

Here nu is the fixed native normalization of |w|^(-d-sigma)dw.

For completeness, outside a fixed large ball, split |w|<=|v|/2 from its
complement. In the first region, tail derivatives bound the centered
difference by C g(v)|w|^2/|v|^2. In the second, the incoming term contributes
C g(v)|v|^(-sigma); each receiving term is bounded by
C |v|^(-d-sigma) int g(y)dy, which is C g(v). On the remaining compact
set smoothness, boundedness, and positivity prove the same bound.
Thus FCG3 uses no regularity of the base coefficients.

In particular

    |L_b g|/g <= C_R.                                      (FCG4)

Every nonnull filtered receiver has g(y)=1. Hence

    Jg>=0,
    U:=(L_b g+Jg)/g >= -C_R.                               (FCG5)

U need not be bounded above, and generally depends on M and the state.
Its lower bound is the only potential bound used below.

## 2. Conservative common law and a bounded product-start density

At a fixed starting state v, the process

    g(V_t)/g(v) exp[-int_0^t U(s,Z_s)ds]                    (FCG6)

is a local martingale by the jump product formula. On [0,T] it is bounded
by exp(C_R T)/g(v), so it is a true martingale. The integral in FCG6 is
finite on each original path: the original velocity path is cadlag and
therefore bounded on the finite interval, the base potential is bounded,
and the finite proposal rate bounds Jg/g on that path.

Set

    a_eta=int eta(v)g(v)dv>0,
    eta^g=eta g/a_eta.

Start the transformed continuation with the product velocity eta^g.
Relative to the entire original product-start path law, including all
actual jumps, null proposal records and true exits, its density is exactly

    D_t=g(V_t)/a_eta exp[-int_0^t U(s,Z_s)ds]
        <= C_(T,R) g(V_t) <= C_(T,R).                      (FCG7)

The initial g(v) cancels. FCG6 proves normalization, not merely a
subprobability construction. The multiplicative likelihood also factors
at stopping times. The specified common Markov augmentation, or its
retained predictable-control history, is used for both immutable tags.

The new law has the same finite cadlag paths, with X'=V. In particular it
does not create an explosion of physical or proposal jumps on a finite
prefix. No construction by an infinite-rate limit is used.

For every nonnegative measurable complete-path functional Zeta,

    E^g Zeta <= C_(T,R) E Zeta.                             (FCG8)

This includes nonnegative optional jump sums with their true postjump
values. It is legitimate for such sums to use the terminal density in
FCG8; no pre-jump density is being substituted at an exiting jump.

## 3. Actual kernels and the changed proposal clock

On physical velocity marks the transformed base and filtered kernels are

    b^g(v,dw)=b(v,dw) g(v+w)/g(v),
    J^g(v,dy)=J(v,dy) g(y)/g(v).                            (FCG9)

The actual drift compensation is the one determined by the ground-state
transform; it must not be dropped. The base has the natural small-mark
comparability and bounded large-mark rate from FCG3, but it is generally
not increment-even. The filtered rate can be unbounded in v.

On the augmented proposal record, the exact new total proposal intensity
and receiving probability are

    lambda^g=M P g/g,
    P^g(dz')=g(v') P(dz')/(P g).                            (FCG10)

All null events remain part of this record. Because P g>=g,

    lambda^g>=M.                                          (FCG11)

For an everywhere active normalized filter, P g=1 and lambda^g=M/g(v).
For an inactive proposal P is the identity and lambda^g=M. The transformed
clock is therefore not a homogeneous Poisson clock.

By FCG8 applied to the count,

    E^g N_T <= C_(T,R) M T,
    E^g int_0^T lambda^g_t dt < infinity.                  (FCG12)

The latter identity follows by localized actual compensation and monotone
convergence. Moreover E^g int (lambda^g)^(-1)dt<=T/M. These are the HST
integrability hypotheses for the new proposal clock.

## 4. Endpoint moments and restored linear spatial fidelity

Write A_t=1+N_t/M using the actual proposal record on the path.
NPC's original constant-rate law has all uniform normalized count moments.
From FCG7, for every fixed k>=0,

    sup_(t<=T) E^g[A_t^k <V_t>^m]
       <=C_(T,R,k) sup_v(<v>^m g(v)) E[A_t^k]
       <=C_(T,R,k).                                       (FCG13)

Thus the full endpoint m moment, including any fixed normalized count
power, is uniform in M. No first-moment claim is inferred from the
untransformed stable law.

If the spatial birth has finite m moment, Jensen and X'=V give

    sup_t E^g |X_t|^m
       <=C_m E^g|X_0|^m+C_(m,T) int_0^T E^g|V_s|^m ds
       <=C_(T,R).                                         (FCG14)

For each p<m, Holder and the count moments also give a uniform bound for
E^g[A_t^k |X_t|^p], choosing a sufficiently high count moment. No endpoint
COUNTED spatial m moment is asserted from this argument.

The original even base product receiver in NPC21 has
g_0(v) comparable to <v>^(-m). Hence g<=C_R g_0 globally. For the SAME
common spatial field theta_r=int r(y)f(t,x,y)dy, FCG7 and NPC21 imply

    E^g int_0^T A_t |theta_r(t,X_t)-I|dt
                                  <=C_(T,R) alpha+o_j(1).  (FCG15)

This is a LINEAR spatial error on the changed law. It uses endpoint
cancellation and the actual weighted receiving inequality on the adaptive
law. It does not claim that the fast filtered receiver itself is a product.

As usual, FCG15 first uses live fields. The bounded continued-field
replacement after the original true exit is paid by FCG8, normalized
count moments and the original exit probability. It vanishes at fixed
alpha,M,R before the later parameter diagonal.

## 5. Full actual clipped work: the filtered correction costs O(alpha)

FCG8 transfers NPC's count-weighted raw curvature, original transport,
base collision, clipped centered curvature, old actual drift variation,
and optional jump square. By compensation under the NEW law, the same
optional square gives the full ACTUAL transformed clipped bracket:

    E^g int A_(t-) d[M^{F,g}]_t <=C_(T,R) alpha+o_j(1).
                                                               (FCG16)

The filtered absolute jump sum is also a nonnegative path functional.
NPC's bound for J|Delta W| and FCG8 therefore give

    E^g sum_filtered A_(S-) |Delta F_S|
                                  <=C_(T,R) alpha+o_j(1),  (FCG17)

including a jump causing the true exit. Compensation identifies FCG17
with the actual J^g absolute-jump intensity, not the old J intensity.

The change in the clipped field drift is exactly

    (A^g-A)f = Gamma_b(g,f)/g + Gamma_J(g,f)/g.             (FCG18)

For the filtered part, g(y)=1 at every nonnull receiver, so

    Gamma_J(g,f)/g=(1-g(v)) J^g(Delta f).

Its integrated absolute value, with weight A, is O(alpha) by FCG17.
This avoids an M/g(v) bound on the intensity and retains the actual
receiving field.

For the base part, a direct estimate suffices without any entropy
bootstrap. FCG7 cancels the denominator g(v) before Cauchy--Schwarz:

    E^g int A |Gamma_b(g,f)|/g dt
       <=C E int A int b(v,dw)|Delta g| |Delta f|dt
       <=C [E int A int b |Delta f|^2 dt]^(1/2)
             [E int A int b |Delta g|^2 dt]^(1/2)
       <=C_(T,R) sqrt(alpha)+o_j(1).                       (FCG19)

The first factor is NPC's actual optional-square budget. The second is
uniform because g is bounded and Lipschitz, the base has the stable upper
bound, and E int A dt<=C_T on the original law.

Consequently the NEW full clipped drift satisfies

    E^g int A_(t-) d TV(B^{F,g})_t
                         <=C_(T,R) sqrt(alpha)+o_j(1).     (FCG20)

This is a square-root bound, not the sharper NMS entropy rate. No NMS
theorem for the enlarged filtered law has been imported. The old raw
work and the new full bracket remain O(alpha), while the full changed
clipped drift has the explicit rate in FCG20.

The identities can be proved first with the fixed-j clipping approximation
and localizations, then with the native convex clipping clocks. They retain
the full field at every true exit. They do not require a uniform classical
derivative bound.

## 6. Correct shot weights after the transform

Use HST's inverse-INTENSITY shots for the actual lambda^g, not NPC's old
constant-rate formula:

    L_h^g(t)=exp(-t/h)
       +sum_(0<S<=t) exp(-(t-S)/h)/(h lambda^g_S),
    W_h^g=1-h+h L_h^g,       0<h<=1.                        (FCG21)

Then E^g L_h^g=E^g W_h^g=1, also conditionally on the initial fiber, and

    W_h^g<=1+N_t/M=A_t.                                    (FCG22)

Thus FCG13, FCG15--17 and FCG20 all apply with W_h^g in place of A:
the ordinary/recent mixture has uniform endpoint m moment, O(alpha)
phase fidelity and old raw/clipped curvature work, linear spatial fidelity,
O(alpha) full actual bracket and O(sqrt(alpha)) actual clipped drift,
uniformly in finite M and h. Its shot jump is 1/lambda^g<=1/M, so the
postshot optional-square convention is paid by FCG17 just as in NPC15.

Its exact variance is

    v_h^g(t)=h^(-2) int_0^t exp[-2(t-s)/h]
                        E^g[(lambda^g_s)^(-1)]ds
             <=1/(2Mh).                                  (FCG23)

Let mu^g be the actual tagged law, nu_h^g its inverse-intensity descendant
cohort, and Xi_h^g=(1-h)mu^g+h nu_h^g. The complete augmented balances are

    (partial_t-(A^g)^*)nu_h^g=((P^g)^*mu^g-nu_h^g)/h,
    (partial_t-(A^g)^*)Xi_h^g=(P^g)^*mu^g-nu_h^g.            (FCG24)

The new receiving probability P^g in FCG10 is mandatory.
Replacing it by the old P or a product law would change the source.

HST now gives all-observation descendant chi-square/refit bounds with
v_h^g, and spatial-only source bounds sqrt(v_h^g)/h for the pure cohort.
For h=M^(-1/4), the three powers in NPC19 hold as upper bounds here too.
They coexist with the native package without exponential M cost.

For X+tau V the birth image is X+tau Y under P^g. Its difference from the
ordinary population is still SEPARATE. Neither FCG23 nor endpoint moments
pay that filtered ballistic birth term.

## 7. Available fine face and exact remaining issue

If the original normalized spatial modulus premise used in CBF is
available after its prescribed fixed-alpha classical limit, FCG15 and
FCG13 provide the same ingredients for CBF's averaged noisy-ballistic
fine-face argument on Xi_h^g. In particular its conditional C/z risk
bound on alpha z<=1+sigma has constants uniform in M and h for this
FIXED receiver ball. This is a statement about the fine face with its
observed birth and age coordinates; it is not a current inequality.

The transformed base contributes its ordinary heterogeneous sender.
The added filtered channel contributes a further actual sender, and
FCG24 contributes its own filtered source. These terms have not been
shown to be nonpositive or bounded by an integrable multiple of the risk.
The native field-work improvements do not erase them.

A next current argument may use FCG16 and FCG20 for live-field errors,
but it must derive its remaining generator and source terms on this
same law. High rate, endpoint moments and linear fidelity alone do not
imply communication. No target resolution is asserted.

## Exact evidence

- CAV v2: curvature_adapted_safe_resets_and_accepted_velocity_volume.md,
  6afb434009ce944069301ece1ae8c2814f8b583d; matching independent audit
  2c674764eddf509df6aa80abc248d6e363274304.
- NPC: normalized_proposal_count_and_adaptive_reset_mixture_work.md,
  6f887c1742cb9e966841b643d2a6ce4421b01519. Its independent audit is separate.
- PFA v2: pointwise_filtered_reset_acceleration_and_receiver_collapse.md,
  36da1038718b26d65ff5dad1977973196bf6fbf5; audit
  86d374c3cfbb9d0d9a2f898f46af47c1a2add81b.
- GSR: natural_ground_state_constant_reset_and_native_transfer.md,
  3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4; audit
  5eb47ecbf978f31a926521f7955d11aacd89755c. Only its explicitly
  reconstructed lower-potential martingale mechanism is used here.
- HST: high_rate_seeded_reset_total_variation_and_uniform_source_refit.md,
  4f6bd2a92baa18b9baa033985f7d40865440438a.
- CBF: correlated_ballistic_log_trace_and_polynomial_fine_floor.md,
  938529b7a5bb5f0cd8a5a514b8c591de0e652fa2; matching audit
  9f8af6b52c76020c67495b8534e8c2d90d712140.

Written and preserved through the functioning GitHub connector during
the local executor outage. No local numerical execution is claimed.
