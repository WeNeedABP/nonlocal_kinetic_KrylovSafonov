# A slow source age pays the physical posterior refit and Brier source

Date: 2026-11-10 UTC. Author: `/root/repository_recovery`.
Abbreviation: SRC.
Status: **new native auxiliary estimate; spatial transport and copied
communication remain unresolved**.

This tests root's proposed cancellation of the recent-age birth/death
boundary. It proves a physical Brier cancellation without differentiating
the spatial posterior. It does not claim that the whole normal-current
boundary vanishes or that spatial occupation becomes strongly compact.

## 1. One common actual law and one common bounded spatial estimator

Use an actual conservative common Markov kinetic law with immutable bit I and
a genuine constant-rate reset

    a r(v')dv',       a>0,

whose receiving probability r is fixed and independent of the incoming
history. Retain the original observed birth coordinate throughout; it is
suppressed in the notation. All later jumps remain in the law. Let mu_t
be the phase population, m_t its spatial projection, and assume there is
one deterministic bounded estimator theta(t,x) in [0,1] with

    epsilon_m := E int_0^T |theta(t,X_t)-I|^2dt <= C D. (SRC1)

This premise is supplied by SBB3--5 for the natural transform and by
the identical argument for FGT's receiver. Namely take
theta=int r(v') clip(W_j)(t,x,v')dv'. Before true exit, the genuine
reset receiving squared error is bounded by twice its squared jump plus
twice the incoming phase squared error. CPB's FULL clipped jump bracket
and phase fidelity pay both after the bounded path-density change.
After exit the bounded estimator costs the true exit probability.
Jensen in r then gives SRC1 with D including that controlled error.

The important rate is the SQUARED spatial error O(D). No uniform
derivative of theta and no receiving-prior density estimate is assumed.
All statements below also hold abstractly whenever SRC1 is available.

## 2. Exact seeded source weight and its second moment

Let N count the genuine resets, with reset times S. Its rate a is
constant even in the filtration containing I. Define, for h>0,

    L_h(t)=exp(-t/h)+(a h)^(-1)
                         sum_(0<S<=t) exp(-(t-S)/h),
    nu_h(t)=E[L_h(t) delta_(Z_t,I)].                  (SRC2)

These are actual descendants of the same physical paths. The weight is
not treated as a predictable coefficient at an earlier time. The first
term is the exact seed. Constant intensity gives E L_h(t)=1 and the
same fixed mass for EACH color.

At every fixed t, the reset count process has the Poisson finite-
dimensional laws determined by its deterministic intensity. Applying
the deterministic-kernel Poisson second-moment identity gives

    E L_h(t)^2
       =1+(1-exp(-2t/h))/(2 a h).                    (SRC3)

For a subprobability cohort the right side is multiplied by its total
mass. Equivalently, SRC3 follows directly by applying the jump product
formula to dL_h=-L_h dt/h+dN/(a h) and solving the resulting second-
moment equation. It needs no independence between N and the physical
trajectory or the decoder.

Let n_h=pi_x nu_h. Cauchy--Schwarz on the SAME actual path-space/time
measure, using 0<=|theta-I|^2<=1, proves

    epsilon_n := int_0^T int |theta(t,x)-i|^2 dn_(h,i)(t,x)dt
        <=C_T (1+h^(-1/2)) sqrt(D).                 (SRC4)

For 0<h<=1 this is C h^(-1/2)sqrt(D). In particular no uncontrolled
correlation of a count with the native curvature budget is used.

## 3. The seed gives an actual comparison in the needed direction

For every color and every time,

    nu_(h,i)(t)>=exp(-t/h)mu_i(t),
    n_(h,i)(t)>=exp(-t/h)m_i(t).                     (SRC5)

This is a comparison of measures, not a statement about weak limits.
Thus it applies to arbitrary Borel estimators. Write

    beta_t=dm_(t,1)/dm_t,       B_(h,t)=dn_(h,t,1)/dn_(h,t).

All source values of B_h are defined m-almost everywhere by SRC5.
The conditional least-squares identity gives

    int (beta-B_h)^2 dm
      =sum_i int (i-B_h)^2 dm_i-r(m).

Apply the COMPONENTWISE bound SRC5 to the first term. This gives
the particularly simple pointwise-in-time estimate

    r(m_t)+int (beta_t-B_(h,t))^2 dm_t
                       <=exp(t/h) r(n_h(t)).        (SRC6)

Since r(n_h)<=the squared error of theta on n_h, integration and SRC4
yield the physical old-prior refit bound

    F_h :=int_0^T int (beta_t-B_(h,t))^2 dm_t dt
                  <=C exp(T/h) h^(-1/2)sqrt(D).     (SRC7)

One can alternatively prove a slightly weaker bound using theta as an
intermediate estimator. SRC6 is stronger because the seed comparison
holds for the colors separately. Neither proof differentiates beta.

## 4. The exact Brier birth/death source is paid on a slow diagonal

The product rule for L_h(t)phi(Z_t), including the simultaneous reset
jump of L_h and phi, gives the exact phase equation

    (partial_t-A^*)nu_h
          =h^(-1)(m_t tensor r-nu_h).               (SRC8)

The product term uses phi at the TRUE postreset receiver. It is exactly
why the source is m_t tensor r. The residual dynamics in A remain the
full actual continuation. Projecting onto position gives

    partial_t n_(h,i)+div G_(h,i)
                            =h^(-1)(m_i-n_(h,i)),   (SRC9)

where G_(h,i)=int v nu_(h,i)(dv). For the moment-current interpretation,
these fluxes need the corresponding moment integrability; FGT supplies
it at every fixed h using its higher moments and SRC3.

The homogeneous binary Brier perspective has the directional source
derivative

    S_h(t)=h^(-1)[sum_i int(i-B_h)^2 dm_i-r(n_h)]
          =h^(-1)[r(m)-r(n_h)+int(beta-B_h)^2dm].     (SRC10)

This is an algebraic derivative on colored finite measures. The seed
ensures that the source is dominated by the current population, so
there is no arbitrary off-population choice of posterior in SRC10.
It does not require a time or spatial derivative of B_h or beta.

By SRC6,

    int_0^T |S_h(t)|dt
       <=h^(-1)(exp(T/h)+1)int_0^T r(n_h(t))dt
       <=C exp(T/h) h^(-3/2)sqrt(D).                (SRC11)

Take D in (0,1) and choose

    h(D)=c/log(1/D),       c>2T,                    (SRC12)

once D is small enough that h<=1 and the buffered horizon allows these
ages. Then

    exp(T/h)sqrt(D)=D^(1/2-T/c),

and both F_h/h and the right side of SRC11 tend to zero. The ordinary
risks divided by h also tend to zero. Thus the physical source and its
old-prior Brier refit are paid, including their true inverse-age factors.

The legal native order is unchanged: at fixed alpha and h, first remove
the classical approximation/exit errors. Then take the native smallness
parameter D to zero with the slow age SRC12. The constants a,T and the
ground-state weight were fixed before this limit. No background time
evolution or unobserved future-count compensation has been introduced.

## 5. Exactly which derivative remains after this cancellation

For any common smooth spatial test theta, put

    L_n(theta)=sum_i int(theta-i)^2 dn_i.

The spatial equation SRC9 gives, with ordinary localization if needed,

    d L_n(theta)/dt
      =2 int(theta n-n_1) partial_t theta
        +2 int(theta G-G_1).grad theta
        +h^(-1)[L_m(theta)-L_n(theta)].             (SRC13)

The corresponding old-population formula has no final source term.
The native bounded estimator can make the source difference small,
and SRC11 pays the Bayes-perspective version without differentiating
that estimator. But SRC13 still contains the spatial transport score.
Small total-variation color-flux defects multiply derivatives of theta;
CPB provides no uniform spatial derivative bound for the receiving
average theta. Its paid T W_j is on the actual phase occupation, not
on a new spatial receiver or an independent copied prior.

Consequently SRC11 is not a bound for the full risk derivative.
The raw normal-current divergence of SRC9 still has O(1/h) birth and
death terms. Only its particular color/Brier pairing has been shown
small. Uniform normality of the positive full-rank source matrix does
not follow.

Applying a common independent spatial copy preserves SRC5, but does
NOT preserve the small physical risk used in SRC4: an arbitrary Borel
classifier need not survive that copy. Therefore SRC7 is not, without
additional work, a small refit estimate for copied Bayes profiles.

## 6. A precise auxiliary countertest with an exact all-time spatial bit

SNC's persistent singular line alone does not supply a nontrivial
all-time bit. The following different auxiliary process shows why the
source cancellation in SRC11, even when exact, does not by itself
prove communication from moment and normal-current information.

In one spatial dimension start with equal colors at (X,V)=(-1,0)
and (1,0), and let I=1_(X_0>0). At constant Poisson rate a reset V
to an independent standard Gaussian. Between resets set X'=V and

    V'=b(X,V),
    b(x,v)=v^2/x   if x v<0,
             0    if x v>=0,                        (SRC14)

on x nonzero. Starting with x v<0, the exact flow is

    X_t=x exp((v/x)t),        V_t=v exp((v/x)t).      (SRC15)

For x v>=0 it is free flight. Hence X never changes sign. Finite
Poisson interlacing gives one conservative common Markov family,
and I=1_(X_t>0) at every time. The reset receiver has full velocity
support. The physical and every seeded source-cohort spatial risks
are exactly zero, their posteriors agree, and S_h is exactly zero
for EVERY h.

All fixed-horizon velocity moments are finite: speed never increases
between resets and is bounded by the largest sampled Gaussian speed.
The integrated absolute deterministic drift is at most the sum of
the speeds at the beginnings of the inward segments, so its expected
value is finite. The full squared reset-jump sum is integrable too.
Thus the unweighted moment matrix has finite row divergences.

There are even smooth phase estimators with vanishing averaged
transport work in this example. Let f_epsilon(x)=phi(x/epsilon), with
smooth monotone phi equal to zero below -1 and one above 1. It is
independent of velocity, so its velocity jump curvature and jump
variation vanish. Every fixed sample path has a positive minimum of
|X| on a compact time interval. Also f_epsilon(X) has variation at
most one per inter-reset segment. Dominated convergence by N_T+1
therefore gives

    E sup_(t<=T)|f_epsilon(X_t)-I| ->0,
    E int_0^T |V_t partial_x f_epsilon(X_t)|dt ->0.   (SRC16)

This is NOT a native counterexample. Its velocity noise has finite
activity, and its deterministic acceleration is unbounded near x=0
even at bounded velocities. It violates the original zero-drift full
stable assumptions and FGT's specific local velocity bounds. The
smooth f_epsilon also does not satisfy CPB's pointwise original
extremal PDE comparison: its velocity curvature is zero while its
transport derivative is nonzero near the barrier. The example tests
only a proposed conclusion from source/Brier cancellation, integrated
moments, and averaged transport work after those stronger premises
have been discarded. It confirms that SRC11 alone cannot be promoted
to the target.

## 7. Relation to the archive and next action

RTC explicitly retained the exponentially degenerating seed comparison
and did not pay the old-prior refit on its faster polynomial age
diagonal. SRC uses the new constant-reset native squared spatial
estimator, an exact count second moment, and the slower logarithmic
age to pay that PARTICULAR physical refit and source pairing.

OAL, `../../2026-11-03-window/alternative_observed_age_likelihood_and_risk_refits.md`,
blob `530a226f46ec24772b35c84ff53b5ed40071585d`, was read in full.
Its componentwise comparison for specific spatial observations is a
different, stronger copied-prior interface. Its copy/current terms are
not imported here. SBB's current frozen source is
`constant_reset_spatial_deficit_ballistic_bridge.md`, blob
`731216ff3416bca86e13b6a56bb979001081a15d`; SRC does not assume its
unproved uniform semiconcavity premise.

The next mathematical test is a same-prior transport or copied-current
identity using SRC11 while retaining its remaining score and all faces.
An independent audit of SRC2--12, including the shared-path count
weight and the order of limits, should precede a closing use. The
original target remains unresolved.
