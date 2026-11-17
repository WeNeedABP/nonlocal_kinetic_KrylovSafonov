# Last physical large mark: intrinsic conditional velocity spread under raw-position noise

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **KCS26**, version 2.
Status: complete candidate proof; independent audit requested.
The spatial-density and native two-color communication conclusions remain OPEN.

At the constructed smooth actual natural stages, this proves a uniform
conditional velocity covariance floor at intrinsic spatial observation
scale. It uses the exact last physical mark larger than r, retains the
entire receiving tail, and covers the no-large-mark remainder by a
one-annular-jump component from the SAME parent. No physically truncated
law is substituted for the actual law.

## 1. Exact actual setting and statement

Keep the globally extended ordinary conservative natural law of NLA,

    X'=V,
    Q(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v),
    g(v)=c<v>^(-d-sigma),   0<sigma<2,
    lambda<=q<=Lambda,      q(v,w)=q(v,-w).             (KCS1)

Here Q is the multiplier relative to
nu_d(dw)=|w|^(-d-sigma)dw. The canonical natural drift and every
receiving mark remain. Work at the already constructed smooth
Markov stage, where the finite-large-jump decomposition below is
legitimate. Its constants do not depend on individual row derivatives.

Assume the actual second velocity moment is finite, uniformly on the
fixed strip for the later integrated statements. NML supplies this
from eta births when d+2sigma>2, or after a fixed-dimensional lift
and a complete native rebuild. No projection of a transformed law
is used.

Observe only

    Y=X_t+epsilon Z,
    k_epsilon(z)=c_b epsilon^(-d)<z/epsilon>^(-b),
    b>d fixed,

with independent Student noise. Let m_epsilon(t,y) be its density
and Sigma_epsilon(t,y)=Cov(V_t|Y=y). Fix a positive elapsed-time
buffer from the actual starting/birth time.

There are structural c_*,c_t>0 and epsilon_*>0 such that, whenever

    r=epsilon^(1/(1+sigma))<=1/4,
    h=c_t r^sigma,
    [t-h,t] lies in the actual continuation strip,

one has at EVERY output y

    BOX:
    Sigma_epsilon(t,y)>=c_* r^2 Id
                      =c_* epsilon^(2/(1+sigma))Id.   (KCS2)

All parent states, birth fibers and receiving tails are retained.
The proof below specifies how c_t is chosen.

## 2. The exact small-process/large-mark decomposition

For 0<r<=1/4 put

    Lambda_r(t,x,v)=int_(|w|>r) Q(t,x,v,w)nu_d(dw).

The Student ground estimates give

    c r^(-sigma)<=Lambda_r<=C r^(-sigma).             (KCS3)

The lower bound uses only r<|w|<2r, where g(v+w)/g(v) is uniformly
comparable to one. The upper bound uses the uniform small-row bound
and the complete natural large outgoing rate.

Removing marks larger than r in the GENERATOR DECOMPOSITION leaves
the canonical small-process drift

    b_r(t,x,v)
      =int_(|w|<=r) w q(t,x,v,w)
                        [g(v+w)/g(v)-1]nu_d(dw),
    |b_r|<=C r^(2-sigma).                            (KCS4)

This follows by canceling the original even multiplier on symmetric
annuli. It does not pretend that Q is even. The small compensated
jump part has jumps of size at most r and quadratic variation rate
at most C r^(2-sigma).

Let P_r be this conservative small-mark process, including X'=V and
b_r. Let S_r be its killed semigroup with killing Lambda_r:

    S_r F(z)=E_z^(P_r)[exp(-int Lambda_r) F(Z_end)].   (KCS5)

This is the EXACT no->r-jump part of the original full process.
The large jump kernel, in receiving variables, is

    J_r(t,x,v;du)
       =q(t,x,v,u-v)g(u)/g(v)
                     |u-v|^(-d-sigma)1_(|u-v|>r)du. (KCS6)

For the actual full law on [t-h,t], the positive last-jump identity is

    mu_t=mu_(t-h) S_r(t-h,t)
               +int_(t-h)^t mu_s J_r(s) S_r(s,t)ds.  (KCS7)

The first term is the no-large-mark remainder; the integral counts
the last physical >r jump, with the ACTUAL parent law mu_s before
that jump. Lambda_r is state dependent and is retained inside S_r.
There is no replacement by a constant-survival law.

At the smooth stage KCS7 follows from the finite large-jump
decomposition/Levy system, or Duhamel with the bounded-rate kernel
J_r and killed small semigroup. It counts every path exactly once
according to its last >r jump. Auxiliary P_r is used only to represent
this exact decomposition.

## 3. Uniform scaled bounds on the small segments

For any P_r segment of length a<=h=c_t r^sigma, starting at (x,u),
write

    M_a^*=sup_(s<=a)|V_s-u|/r.

For every fixed finite exponent B, uniformly in all starting states,
times and selected smooth rows,

    E(1+M_a^*)^B<=C_B,
    P(M_a^*>delta)<=C c_t/delta^2                   (KCS8)

for fixed delta>0 and sufficiently small c_t relative to delta.
The scaled drift is at most C c_t r. The second estimate is the
compensated-martingale maximal inequality plus this drift.
For the first, normalized jumps are bounded by one and their
exponential compensator on this interval is bounded by
C_B a r^(-sigma)<=C_B c_t. Exponential maximal inequalities,
coordinate by coordinate, give all required polynomial supremum
moments. No tail from a large physical mark is lost: such marks
are represented separately in KCS7.

On the same segment,

    |X_a-x-a u|<=a r M_a^*.                           (KCS9)

The killed weight lies between exp(-C c_t) and one. The Student
kernel satisfies

    k_epsilon(z-delta_x)
       <=C_b k_epsilon(z)(1+|delta_x|/epsilon)^b.     (KCS10)

Since a r/epsilon<=c_t, KCS8--10 imply

    E^(P_r)[e^(-int Lambda_r)k_epsilon(y-X_a)]
                             <=C k_epsilon(y-x-a u). (KCS11)

On the good event M_a^*<=delta, the terminal kernel is bounded below
by c k_epsilon(y-x-a u), uniformly in y; its relative logarithmic
score is bounded by C_b/epsilon. KCS8 gives good-event probability
at least one half after choosing c_t small. These estimates concern
complete killed small segments, not a frozen coefficient path.

## 4. A full receiving-tail affine-variance lemma

Fix a parent (x,v), a last-jump time s, and remaining age a=t-s<=h.
Define the positive receiving weight

    rho(u)=J_r(s,x,v;du)/du
                         times k_epsilon(y-x-a u).    (KCS12)

It has finite positive mass. Under the actual second-moment regime
its affine square integrals are finite; a lower bound also makes
sense when a square integral is infinite.

There is a structural c_0>0, uniform for c_t<=1, such that every
xi in R^d and b_0 in R obeys

    int rho(u)(xi dot u-b_0)^2du
                  >=c_0 r^2|xi|^2 int rho(u)du.      (KCS13)

Here is a direct proof which retains the exterior hole and every
large receiving velocity. For u with |u-v|>r put
e_u=(u-v)/|u-v| and

    B_u=B_(r/4)(u+(r/2)e_u).

This ball lies entirely outside |u'-v|>r. If u' is in B_u, then
|u'-u|<=3r/4 and |u'-v|/|u-v| is bounded above and below by structural
constants. The ground is comparable under such shifts, the original
q lies between lambda and Lambda, and the observation likelihood
changes by a bounded factor because a r/epsilon<=c_t<=1. Hence

    rho(u')>=c rho(u),    u' in B_u.                  (KCS14)

The affine square averaged over B_u is at least
c r^(d+2)|xi|^2, independently of its center and b_0. Integrate that
inequality against rho(u)du. In the reversed order of integration,
rho(u)<=C rho(u') by KCS14, and the possible u lie within distance
3r/4 of u', a set of volume at most C r^d. Thus

    c r^(d+2)|xi|^2 int rho
        <=C r^d int rho(u')(xi dot u'-b_0)^2du',

which proves KCS13. No derivative of q, receiving cutoff, or
pointwise covariance assumption appears in this argument.

## 5. Each exact last-large-mark component retains that spread

From the parent and age of Section 4, let n(y;dV_end) be the
unnormalized terminal velocity measure obtained by J_r followed
by the killed small segment, with the Student observation weight.
Let n(y) be its mass and n_0(y)=int rho(u)du.

KCS11 gives n(y)<=C n_0(y). On the good suffix event,
|V_end-u|<=delta r and the weighted kernel/killing factor has a
structural lower bound relative to the baseline kernel. Since

    (xi dot V_end-b_0)^2
       >=(1/2)(xi dot u-b_0)^2
                                      -delta^2 r^2|xi|^2,

KCS8 yields

    int (xi dot V_end-b_0)^2 n(y;dV_end)
       >=c[(1/4)int rho(u)(xi dot u-b_0)^2du
                                    -delta^2 r^2|xi|^2 n_0(y)].

First choose delta>0 so that delta^2 is smaller than a fixed fraction
of c_0 in KCS13. Then choose c_t so that the good probability in
KCS8 is at least one half and all preceding constants apply.
It follows that

    int (xi dot V_end-b_0)^2 n(y;dV_end)
                              >=c r^2|xi|^2 n(y).     (KCS15)

This holds for EVERY parent, last-jump time and affine constant.
Thus mixtures of the last-large-mark components also retain the
same conditional affine-variance floor. Their parent law in KCS7
is never refitted or replaced.

## 6. The no-large-mark remainder is covered by an actual annular piece

This step prevents a small last-jump component from being used as if
it occupied a fixed fraction of every output posterior.

Start at any SAME parent (x,v) at t-h and put

    K_free(y)=k_epsilon(y-x-hv).

By KCS11, its no->r-jump output is at most C K_free(y).

Now restrict the exact one-large-jump term to jump times in the
middle third [t-h+h/3,t-h+2h/3], physical marks r<|w|<2r, no other
>r mark, and good small prefix and suffix. This is a positive
SUBMEASURE of the original actual law. Each good small segment
has uniformly positive probability; both survival weights are at
least exp(-C c_t). The annular rate is at least c r^(-sigma)
at every prefix state, by KCS1.

If the prefix ends at (x_s,v_s) and the annular receiver is
u=v_s+w, the two good segments give

    |X_t-(x+hv)|
       <=|x_s-x-(s-(t-h))v|
          +(t-s)|v_s-v|+(t-s)|w|
                         +|X_t-x_s-(t-s)u|
       <=C h r=C c_t epsilon.                       (KCS16)

All terms containing the possibly unbounded parent velocity cancel.
Therefore the terminal Student kernel is at least c K_free(y)
on this exact subevent, for EVERY y.

Integrating the actual annular jump rate over the middle third
yields the lower output mass

    m_ann,parent(y)>=c h r^(-sigma)K_free(y)
                                      =c c_t K_free(y).         (KCS17)

This can also be read directly from
S_r(t-h,s) J_(r,2r)(s) S_r(s,t); it has no unspecified future
conditioning. The small-segment estimates are uniform at the
actual random prefix state, so their conditional application is
legitimate.

After integration over the SAME mu_(t-h), let m_0 be the no-large
output and m_big the entire last-large-jump output of KCS7. Since
the annular piece is contained in m_big,

    m_0(y)<=C m_ann(y)<=C m_big(y),
    m_epsilon(y)=m_0(y)+m_big(y)<=C m_big(y).          (KCS18)

The constant may depend on the chosen small structural c_t but is
independent of r, epsilon, y and all actual parent laws.

## 7. Conditional covariance and its direct consequences

Integrate KCS15 over the actual parents and last-jump times in KCS7.
For every affine constant b_0,

    E[(xi dot V_t-b_0)^2 k_epsilon(y-X_t)]
       >=c r^2|xi|^2 m_big(y)
       >=c' r^2|xi|^2 m_epsilon(y).

Divide by m_epsilon(y)>0 and minimize in b_0. This proves KCS2.

In particular, on a fixed elapsed-time-buffered physical strip,

    int m_epsilon tr(Sigma_epsilon^(-1))dy
                       <=C epsilon^(-2/(1+sigma)).   (KCS19)

No ridge is required at positive epsilon. The actual conditional
covariance is defined and uniformly positive there. Adding a
positive ridge preserves the lower bound but is not used to create it.

Apply NPB's ordinary full-natural positive determinant budget to
the UNRIDGED spatially convolved moment matrix. KCS2 gives

    int_I int m_epsilon^(1+1/d)
                         <=C epsilon^(-2/(1+sigma))  (KCS20)

on any fixed physical strip I separated from the initial/birth edge.
The true NPB endpoints and full natural drift remain in its constant.

For sigma>1, the usual positive-noise comparison for an actual
spatial ball followed by Holder yields

    mu(I times B_epsilon(x_0))
       <=C epsilon^[d(sigma-1)/((d+1)(sigma+1))].      (KCS21)

This is a SPATIAL small-ball estimate for time-retaining occupation
on a fixed physical strip. It is not a pointwise-in-time density or
a common-measure overlap theorem. At sigma=1 the power is zero;
for sigma<1 this particular determinant interpolation gives no
positive power. The inverse-pressure estimate KCS19 itself holds
for the whole stated sigma range.

For sigma>1, KCS19 also gives
epsilon int m_epsilon tr(Sigma_epsilon^(-1))dy ->0
with a positive power. This improves the critical epsilon^(-1)
bound in that order range. It is not a uniform zero-noise inverse-
pressure budget, and no absolute continuity follows from KCS20 alone.

## 8. Original colors and the immutable Brier-weighted velocity mixture

The proof is homogeneous in the actual initial mass and uniform in
its distribution. Therefore it applies separately to each sublaw
mu_i carrying an ORIGINAL birth-measurable immutable color I=i.
That color must be fixed before the continuation; no future-event
conditioning is allowed. Every nonzero sublaw follows the same full
row and has the same positive elapsed-time buffer.

Consequently, with the same observation, each color covariance obeys

    Sigma_i(t,y)>=c_*epsilon^(2/(1+sigma))Id.          (KCS22)

No lower bound on the total color mass is needed, since normalization
cancels from every positive-kernel and affine-variance inequality.

Let p=P(I=1|Y=y), let u_i be the color conditional velocity means,
and suppose 0<p<1. The normalized velocity law weighted by the
SQUARED IMMUTABLE ERROR (I-p)^2 has color weights p for color zero
and 1-p for color one. Its covariance is therefore exactly

    Sigma_B
       =p Sigma_0+(1-p)Sigma_1
           +p(1-p)(u_0-u_1) tensor (u_0-u_1)
       >=c_*epsilon^(2/(1+sigma))Id.                 (KCS23)

At p=0 or p=1 the Brier-weighted mass vanishes, so no normalized
statement is required. This corollary concerns the same original
colors and the scalar current posterior p. It does not replace
the weight by (U-p)^2, change the prior, or supply the signed
old-parent source term. A live-field transfer would need its own
explicit estimate.

## 9. Provenance, scope and remaining obligation

The same natural-law small-mark drift and full large-rate estimates
are inherited from NLA/GSR and were also reconstructed in NGR, BCV
and NVR. The process is always the constructed actual smooth law;
no independent rough-row existence or uniqueness theorem is asserted.

The complete inherited NGB note was read after the first freeze:
research/2026-10-30-window/scalar_noisy_position_arbitrary_hyperplane_bound.md,
4c9f15064d9f5327c4c54b5ef6d42d48163d9508, with independent audit
ad783134549d53c8547075a473b10928f28cbc21. NGB already proves an
arbitrary-observed-hyperplane small-slab bound at the SAME intrinsic
velocity scale epsilon^(1/(1+sigma)) for the ORIGINAL increment-even
law plus bounded resets, using a Gaussian position observation.
It further obtains a stopped covariance bad-set tail and spatial
smoothing estimates below its resulting integrability endpoint.
Those estimates already yield a positive sigma>1 spatial ball power
in that stopped scope.

Accordingly neither the intrinsic scale nor the general possibility
of a positive sigma>1 noisy-spatial estimate is claimed new here.
KCS's distinct scope is an EVERY-OUTPUT covariance floor for the
UNSTOPPED full natural row, proved by its exact last-large-mark
receiving tails and no-large remainder cover. It reaches the strong
NPB exponent 1+1/d and the sharper explicit power KCS21 in that
same full-natural setting. NGB's Gaussian observation and original
row are not silently relabeled as this Student/natural law.

Exact dependencies used here:
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  actual full natural law and canonical ground conventions.
- NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758:
  actual moments and fixed-dimensional rebuild restrictions.
- NPB26 v1, 1aff6da9550216b94bb85c7d022890844f31ba98:
  full-natural positive determinant budget, including actual
  physical endpoints and drift.

The author proposed the last->r decomposition while checking the
parent's last-true-reset pressure route. The parent independently
reconstructed the no-large remainder cover and receiving translation
argument; Fourier was asked to challenge those exact steps before
this freeze. The receiving-weight ball proof and killed small-segment
estimates above are written in full for independent audit.

The new candidate is the same-law conditional covariance floor KCS2.
Its present use supplies KCS19--21, not a complete Holder theorem.
Native two-color communication, signed source transport, and any
stronger unsmoothed density conclusion remain separate obligations.

Storage: GitHub blob only during the execution-server outage.
Root owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.

Version 2 preserves v1, reconciles the exact NGB antecedent and adds
the original-color/Brier-mixture corollary KCS22--23 suggested by
challenge_geometry. The last-mark proof and original bounds are
unchanged. The corollary has no live-field or source-sign extension.
