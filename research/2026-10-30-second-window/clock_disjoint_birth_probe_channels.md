# Disjoint actual birth and terminal-probe clock channels

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete auxiliary construction, with independent audit requested.
It repairs a Palm-weight contamination and supplies a compatible moment
reduction. It does not estimate the signed incoming posterior current.

Inputs: SLC's same-law common clock, SDK/SDR/UMR's endpoint-preserving
Stein bridges, TSE's compact hyperplane carrier, and DGC's discounted
cohorts. The optional birth interpolation uses EWB. This note uses no
physical Brownian replacement and no source-receiver symmetry.

## DBP1. A clock cutoff preserves the bridge kernels and supplies moments

Start with an existing full-row law and its SLC marked representation,
on a fixed finite horizon `[0,T]`. Write `alpha=sigma/2` and

    nu(dq)=c q^(-1-alpha)dq,
    P_(t,q)(dw)=k_t(w)g_(Q_t(q))(w)dw/a_t(Q_t(q)),
    c_0 q<=Q_t(q)<=C_0 q,
    lambda/Lambda<=k_t(w)/a_t(Q_t(q))<=Lambda/lambda.

The clock has compensator `dt nu(dq)` relative to the full permitted
history, and the endpoint law is even. Fix `q_max<infinity` and put
`lambda_big=nu((q_max,infinity))`. The likelihood

    L_T=exp(T lambda_big) 1_{N([0,T]x(q_max,infinity))=0}       (DBP1)

is a bounded martingale terminal value, of conditional expectation one
given the initial sigma field. Under the probability `L_T dP`, the
clock compensator is `dt 1_(q<=q_max)nu(dq)` and all retained endpoint
kernels `P_(t,q)` are unchanged. This follows either from the elementary
Poisson independent-band formula in SLC or from the compensated counting
product. In particular the initial law is unchanged. The new law is
ABSOLUTELY CONTINUOUS with respect to the original law; it is not asserted
to be equivalent. Every exact immutable physical-path bit survives.

This is a cutoff in the COMMON CLOCK, not a cutoff in the physical
increment. A physical cutoff `|w|<=R` would destroy the bounded-below
Gaussian endpoint tilt. DBP1 retains that tilt, the original endpoint,
and SDK's uniformly elliptic bridge at each remaining atom. Its physical
jump measure is a positive submeasure of the original one. Therefore
it retains the original stable upper bound, is increment even, and has
zero symmetric drift. Its small-q activity is still infinite.

The second-moment rate is at most

    C integral_0^(q_max) q nu(dq)<infinity.                 (DBP2)

Thus the physical velocity is a square-integrable martingale after a
bounded initial restriction, with a global maximal second-moment bound;
the same is true for position since `X_t=X_0+integral_0^t V_s ds`.
As in GMS, a fixed bounded initial restriction may first be chosen to
retain positive mass in both colors, if that is needed by the application.

In fact all exponential velocity moments are available. Evenness and
the Gaussian upper comparison give, for every fixed `eta in R^d`,

    integral (exp(eta.w)-1) P_(t,q)(dw)
      =integral (cosh(eta.w)-1) P_(t,q)(dw)
      <=(Lambda/lambda)[exp(Q_t(q)|eta|^2/2)-1]
      <=C |eta|^2 q exp(C |eta|^2 q_max).                 (DBP3)

After q integration, the right side is a deterministic finite constant
`K_eta`. The exponential semimartingale formula, first with finite
small-q truncation and stopping and then by Fatou/localization, yields

    E[exp(eta.(V_t-V_s)) | F_s]<=exp(K_eta(t-s)).          (DBP4)

For a direct removal of the stopping, apply the same estimate with
`2 eta`; it supplies uniform integrability. The conditional version
holds at bounded stopping times by the same calculation. Doob's L2
inequality for the positive submartingale `exp(eta.(V_t-V_0))`, with
DBP4 at `2 eta`, then pays its expected maximum. Summing over finitely
many sign vectors bounds `exp(r sup_(t<=T)|V_t|)` for every finite r
when V_0 is bounded. Position has the corresponding bounds on a finite
horizon. This supplies the moment/exhaustion role of GMS without changing
the endpoint bridge kernels. Constants may depend on the fixed cutoff,
initial restriction, horizon, and exponential parameter.

## DBP2. Independent disjoint flags on the retained actual clock

Attach independent flags to every retained clock atom, with values A,
B, and C and probabilities `pi_A>0`, `pi_B>0`, and `1-pi_A-pi_B>=0`.
The flags are independent of the entire original marked path. Reveal
the current flag at the left edge of its auxiliary interval. Choose
fixed compact positive clock bands

    I_A=[a_A,b_A],       I_B=[a_B,b_B],
    0<a_A<b_A<q_max,     0<a_B<b_B<q_max.                 (DBP5)

The bands may overlap: it is the FLAGS that make the two channels
disjoint. Call an atom an A atom when its flag is A and q is in I_A;
call it a B probe when its flag is B and q is in I_B. Both are finite
channels, of deterministic rates

    lambda_A=pi_A nu(I_A),       lambda_B=pi_B nu(I_B).

Let N_A count every A atom, whether or not it will be accepted as a
transverse birth, and set

    W_t=2^(-N_A(t)),
    mu_t=E[(2-W_t)delta_(X_t,V_t)].                       (DBP6)

The original state law rho satisfies `rho<=mu<=2rho`. The weight jumps
by `W_(r-)/2` at an A atom and never at a B probe. The exact whole-source
equation is obtained by the product formula, with the full source

    S_all(dt,dx,dv')
      =dt E[(W_t/2)delta_(X_t)(dx)
            pi_A integral_(I_A) P_(t,q)(d(v'-V_t))nu(dq)]. (DBP7)

In particular its base is `(lambda_A/2) E[W_t delta_(X_t)]dt`,
equivalent to the old base occupation and bounded above by
`(lambda_A/2) pi_x(mu_t)dt`. It has total mass at most one.
The physical collision operator in the whole equation is the actual
`2-W`-weighted conditional row. Subsequent cohort populations may have
different conditional history rows; none is silently identified.

## DBP3. One fixed positive transverse accepted subsource

Suppose the singular-source scenario supplies a compact positive-source
base carrier E in an interior time strip, with continuous n,b on E,

    H_z={v:n(z).v=b(z)},       |n(z)|=1,

and the old phase occupation supported on H_z over E. Since DBP7's base
is equivalent to the old base, E may be chosen with positive DBP7 source
mass. Fix `R_0>0` and `0<delta<R_0/4`. Choose finite B so the W-weighted
occupation of E with incoming `|V|<=B` is positive. At an A atom retain
the actual birth only if

    (r,X_r) in E,     |V_(r-)|<=B,
    |w|<R_0,         |n(r,X_r).w|>=delta.                 (DBP8)

Write the acceptance indicator as a_r and the birth weight as
`b_r=(W_(r-)/2)a_r`. Its actual source is

    S_tr(dt,dx,dv')
      =dt E[(W_t/2)1_E(t,X_t)1_(|V_t|<=B)delta_(X_t)(dx)
         pi_A integral_(I_A) integral P_(t,q)(dw)
           1_(|w|<R_0)1_(|n(t,X_t).w|>=delta)
                                       delta_(V_t+w)(dv')nu(dq)]. (DBP9)

Every q in I_A has `Q_t(q)` in one fixed compact positive variance
interval. Consequently its endpoint density has a positive uniform
lower bound on `|w|<=R_0` and a finite uniform upper bound everywhere.
It follows that DBP9 has strictly positive mass L. Its base obeys

    lambda_tr <=(lambda_A/2) m_B,
    m_B(dt,dx)=dt E[(2-W_t)1_(|V_t|<=B)delta_(X_t)(dx)].   (DBP10)

All accepted receivers satisfy

    |V^+|<=B+R_0,
    |n(r,X_r).V^+-b(r,X_r)|>=delta.                      (DBP11)

The second statement is a source-almost-everywhere statement: use the
old occupation hyperplane constraint and the predictable compensation
formula, not an assertion at every possible hitting time.

The normalized receiving moment matrix
`integral exp(-|v|^2)(1,v) tensor (1,v) B_tr,z(dv)` has a uniform
positive lower eigenvalue. To verify this, in the w integral keep the
ball of radius R_0/8 centered at `(R_0/2)n(z)`. It lies inside the
acceptance region, and its endpoint density has the fixed positive
lower bound just proved. For each incoming `|V|<=B`, the integral of
the square of any unit affine function over this translated ball has
a uniform positive minimum, by compactness of the centers and of the
unit affine coefficients. The Gaussian weight is bounded below because
the receivers are bounded. Dividing by the acceptance probability does
not hurt this bound: that probability is at most one. Mixtures over
histories and q preserve it. Thus this is a fixed full-rank actual
source, without a shrinking receiver or a prescribed convolution law.

## DBP4. Discounted cohorts, escape, and the physical equations

For h>0 set

    Z_h(t)=sum_(accepted A births r<=t) (b_r/h)exp(-(t-r)/h),
    n_h(t)=E[Z_h(t)delta_(X_t,V_t)].                       (DBP12)

The sum of accepted birth weights is at most `1-W_t`, so

    h Z_h(t)<=1-W_t<=2-W_t,       h n_h<=mu.              (DBP13)

Each accepted birth retains its original physical future. Its exact
history-preserving equation is DGC's

    (partial_t+v.grad_x)n_h=L^*n_h+(S_tr-n_h)/h.          (DBP14)

The whole denominator retains S_all. No same-row assertion between
mu and n_h is needed here. The stable upper bound retained by DBP1
gives TSE's conditional small-time velocity maximal estimate. Hence the
fixed receiver gap DBP11 and continuity of n,b on E give exactly

    N_h(E)<=C h+C exp(-h_0/h),       N_h=pi_(t,x)(dt n_h). (DBP15)

The proof is TSE's occupation argument: on the event that the receiving
velocity changes by at most delta/4 during a short age, occupying E
would contradict DBP11. The bad event has probability at most C times
that age; integrate against h^(-1)exp(-age/h). The hyperplane statement
is used only at almost every occupied age through DBP13.

The positive source mass and receiving moments, source ratio bound
DBP10, global moments DBP4, and ordered base-observation removal are
therefore available for the DGC fixed-Gaussian criterion for this clock-
truncated law. In particular all fixed finite Gaussian source-ratio
moments follow by the identical bounded incoming/receiving-center
calculation in DGC3. This assertion does not provide the upper bound on
DGC's signed mixed current.

## DBP5. Exact B-probe Palm identities with predictable preweights

Fill every retained jump using SDK/SDR/UMR, and retain OBC's notation
`S`, `tau`, `M`, and `Xhat`. At a B probe at physical time r, neither W
nor Z_h has a birth jump. Physical time and position are constant on
its filled interval, and the two weights may therefore be carried
throughout that interval as the predictable preweights

    A^old_r=2-W_(r-)=2-W_r,
    A^recent_r=Z_h(r-)=Z_h(r).                            (DBP16)

The equality for Z_h includes its physical exponential discount: there
is no physical time advance inside a filled interval. Define

    c_B=pi_B integral_(I_B) q nu(dq)>0.

For every nonnegative Borel f of time, position, and an optional
initial immutable bit I, the exact identities are

    E sum_(B probes (r,q)) integral_0^q
                A^old_r f(r,X_r,I) dl
        =c_B E integral_0^T (2-W_t)f(t,X_t,I)dt,

    E sum_(B probes (r,q)) integral_0^q
                A^recent_r f(r,X_r,I) dl
        =c_B E integral_0^T Z_h(t)f(t,X_t,I)dt.           (DBP17)

Indeed the left sides are sums of q times a predictable process at a
flagged clock atom. X is continuous, I is initially measurable, and
DBP16 uses left weights. The marked compensator gives DBP17. No
independence of the weight from the entire earlier history is needed.
Nonnegative approximation covers unbounded f and weights.

Equivalently define operational phase measures by these preweights and
the actual interior state `(tau,Xhat,M)`, restricted to B intervals.
Their base projections are exactly c_B times those of dt mu and dt n_h.
Their domination is `h n_h^B<=mu^B`, and DBP15 gives

    pi_(t,x)(n_h^B)(E)<=c_B[C h+C exp(-h_0/h)].           (DBP18)

DBP17 is a statement for BASE tests. Tests depending on M inside the
bridge need its actual conditional law; physical V cannot simply be
substituted for M. Likewise this is an averaged physical-clock identity,
not a pathwise deterministic-clock kinetic equation.

There is one useful exact extension to signed first currents. For either
of the two preweights A in DBP16 and every bounded Borel base test f,

    E sum_(B probes (r,q)) integral_0^q
               A_r M_(S_(r-)+l) f(r,X_r,I) dl
       =c_B E integral_0^T A_t V_t f(t,X_t,I)dt.          (DBP20)

Conditional on the permitted incoming history and q, the Stein bridge
is a centered martingale starting at V_pre, so its mean at each fraction
is V_pre. Apply this fact before the same marked compensation used in
DBP17. On the fixed B band,
`E[|M_(S_(r-)+l)| | prehistory,q]<=|V_pre|+C sqrt(q)`.
DBP4 and the fixed-h cap justify signed Fubini. The identity extends
to any signed-integrable base test by truncation. It is an equality
after integration over the FULL bridge velocity; it does not identify
nonlinear observation-weighted currents at an observed velocity.

If one used the SAME atom for births and probes and carried its right
cohort weight through the probe interval, an additional contribution
`E sum q (b_r/h) f(r,X_r)` would appear. It is of source order 1/h and
is not covered by DBP15. Disjoint flags remove exactly that term.

## DBP6. The A edges and optional EWB interpolation remain present

There are two consistent conventions at an A interval. One may carry
only the old preweights inside its open interval and place the new
whole/cohort sources at its right endpoint, with the actual receiver.
Those sources are then genuine endpoint measures and must occur in
every chronological integration by parts.

Alternatively interpolate the accepted endpoint weight through its
own Stein bridge using EWB. Conditional on the original prehistory,
q, and the A flag, put

    b(w)=1_E(r,X_r)1_(|V_pre|<=B)
                   1_(|w|<R_0)1_(|n(r,X_r).w|>=delta),
    m_b=integral b(w)P_(r,q)(dw).

The added recent-cohort bridge population is
`(W_pre/(2h)) E[b(w)|progressive bridge past]` times the actual bridge
law. At its left edge it has mass `(W_pre/(2h))m_b` concentrated at
the incoming velocity; at its right edge it is the EXACT accepted
receiver `(W_pre/(2h))b(w)P_(r,q)(dw)`. The corresponding added whole
population is `(W_pre/2)` times the unweighted bridge law. It is born
at the left edge with incoming velocity and reaches the whole actual
receiver at the right. The cap DBP13 continues to hold along these
interpolated A intervals because `0<=E[b|past]<=1`.

EWB gives the additional recent-population current K, with its actual
diffusion matrix C, and the invariant energy bound

    integral_(A interval) integral K^T C^(-1)K/dnu_birth
         <=(W_pre/(2h)) 2 Ent_(P_(r,q))(b)
         <= W_pre/(e h).                                (DBP19)

Here nu_birth is the NONNORMALIZED added birth population; the energy
is read as the convex perspective, with its usual zero convention.
Compensation over the finite A channel gives expected total at most
`lambda_A T/(e h)`. Mixing histories cannot increase this energy.
The whole-population birth has b=1 and no additional EWB drift current.
The unweighted diffusive motion is still present for both populations.

The new LEFT source is generally not transverse. Transversality belongs
to the RIGHT receiver DBP11. Thus EWB interpolation cannot replace the
physical transverse source by its left incoming source in TSE or DGC.
Both endpoints are part of the exact equation. The old-cohort currents,
the incoming velocity posterior, and the physical death term `-n_h/h`
are also retained. In operational variables the physical discount/death
acts through d tau, supported on the clock range, rather than through
Lebesgue operational time inside a bridge.

Finally, DBP19 is a raw current-energy bound. In a relative p-power
entropy estimate, the cap `n/m<=1/h` can produce an additional factor
`h^(-(p-1))`. It is therefore NOT a proof that DGC's mixed production
is at most C/h. Nor do the disjoint flags remove WCE's terminal-start
spatial trace, or justify multiplying a d tau balance by a weight that
vanishes on the clock range. Those are the remaining chronological
obligations after the precise Palm repair proved here.
