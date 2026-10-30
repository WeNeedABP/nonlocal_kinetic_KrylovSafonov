# All-dimensional Gaussian-tilt bridges under one fixed stable clock

Date: 2026-10-30. Author: `/root`.
Status: complete frozen-row representation and finite-clock-cutoff
replica estimate; independent reconstruction requested. Infinite-activity
same-law identification and physical-time spatial communication are not
asserted.

This extends the scalar shared-clock mechanism in
`../../tail_transport_subordination_check_20261025b.md` (TTS, Git blob
`ea56b94fa344e4688c1fb3a08c8bfaac0879e117`) to arbitrary velocity
dimension and arbitrary measurable angular dependence. It uses bounded
Gaussian tilts instead of a Lipschitz spatial transport map. A separate
one-dimensional tail transport acts only on the positive clock size.

## GTC1. A uniformly elliptic martingale with a bounded Gaussian-tilt endpoint

Let `f:R^d -> [m,M]` be measurable and even, with `0<m<=M<infinity`.
On standard d-dimensional Brownian path space on [0,1], define

    dQ/dP=f(B_1)/E_P f(B_1).

The endpoint under Q is the normalized f-tilt of N(0,I). Define

    h(u,x)=E[f(x+sqrt(1-u)G)],       0<=u<1,
    b(u,x)=grad log h(u,x),
    F(u,x)=E_Q[B_1|B_u=x]
          =x+(1-u)grad log h(u,x).                            (GTC1)

The conditional law in the middle expression is the Gaussian
N(x,(1-u)I) tilted by f and normalized by h(u,x). Its density ratio to
that Gaussian lies between m/M and M/m. For every vector e, minimizing
the squared deviation over its center gives the LOWER covariance bound

    Var_Q(e.B_1|B_u=x)
       >=(m/M)(1-u)|e|^2.

For the upper bound, use the un-tilted Gaussian mean x as a trial center:

    Var_Q(e.B_1|B_u=x)
       <=(M/m)(1-u)|e|^2.

Differentiating the Gaussian conditional mean gives the exact Jacobian

    J(u,x):=D_x F(u,x)
       =Cov_Q(B_1|B_u=x)/(1-u),
    (m/M)I<=J(u,x)<=(M/m)I.                                  (GTC2)

All these derivatives exist for u<1 by Gaussian convolution of bounded
f. In particular J is symmetric and uniformly positive definite.
Evenness gives `F(u,0)=0` and hence `F(0,0)=0`.

Under Q the process

    W_u=B_u-integral_0^u b(r,B_r)dr

is Brownian, and the conditional-mean martingale

    M_u=F(u,B_u)

has dynamics

    dM_u=J(u,B_u)dW_u,
    M_0=0,             M_1=B_1.                              (GTC3)

Here the terminal value is understood by L2 convergence. To justify the
change of measure through time one, first work on [0,1-epsilon], where
h is smooth positive. The density process is
`h(u,B_u)/h(0,0)`. Its logarithm and Ito's formula under Q give

    (1/2)E_Q integral_0^u |b(r,B_r)|^2dr
       =E_Q log[h(u,B_u)/h(0,0)]<=log(M/m).

Monotone convergence pays the entire drift energy. The bounded
Jacobian in GTC2 and the L2-bounded endpoint conditional expectation
pay the martingale extension to one. The quotient of the two backward
heat solutions defining F is harmonic for the h-transformed generator,
so its Ito drift is zero. Thus GTC3 uses no unproved differentiability
of the terminal tilt and no martingale representation theorem with an
uncontrolled coefficient.

For endpoint Gaussian covariance `q I`, multiply this bridge by sqrt(q).
Its diffusion covariance matrix lies between
`(m/M)^2 q I` and `(M/m)^2 q I`. No spatial Lipschitz transport map in
dimension d is required.

## GTC2. Exact Gaussian mixture for the full stable row

Fix `0<sigma<2`, put `alpha=sigma/2`, and let

    g_q(w)=(2pi q)^(-d/2) exp[-|w|^2/(2q)],
    nu(dq)=c_(d,sigma) q^(-1-alpha)dq,
    c_(d,sigma)=pi^(d/2)/[2^alpha Gamma((d+sigma)/2)].

A direct substitution `r=|w|^2/(2q)` verifies

    integral_0^infinity g_q(w)nu(dq)=|w|^(-d-sigma), w!=0.
                                                               (GTC4)

At a frozen state/history let the original row multiplier satisfy

    k(w)=k(-w),          lambda<=k(w)<=Lambda.

Define its Gaussian average and tilted endpoint probability by

    a(q)=integral k(w)g_q(w)dw,
    P_q(dw)=k(w)g_q(w)dw/a(q).                                (GTC5)

Then `lambda<=a(q)<=Lambda`, P_q is centered and symmetric, and

    k(w)|w|^(-d-sigma)dw
                 =integral_0^infinity P_q(dw) a(q)nu(dq).    (GTC6)

GTC1 gives a uniformly elliptic continuous martingale bridge for EACH
P_q, with constants depending only on lambda/Lambda and q. The apparent
state dependence of the clock intensity a(q) is removed next, rather
than treated as if the clock were already independent of the state.

## GTC3. Tail transport of clock size, with a fixed common intensity

Write

    H_0(q)=nu([q,infinity))=(c_(d,sigma)/alpha)q^(-alpha),
    H_k(u)=integral_u^infinity a(r)nu(dr),
    Q_k(q)=H_k^(-1)(H_0(q)).                                  (GTC7)

These tails are continuous and strictly decreasing from infinity to
zero. Their comparison gives

    lambda^(1/alpha)q<=Q_k(q)<=Lambda^(1/alpha)q.               (GTC8)

The map pushes the ONE fixed clock measure forward exactly:

    (Q_k)_#nu=a(u)nu(du).                                    (GTC9)

It is locally absolutely continuous, with

    Q_k'(q)=Q_k(q)^(1+alpha)/[a(Q_k(q))q^(1+alpha)]

almost everywhere. Thus it is globally bi-Lipschitz with structural
constants, though only GTC8--9 are needed for the estimates below.
All state/history dependence is measurable or predictable when that of
k is: the inverse tail can be specified by a countable infimum over
positive rational u.

At a mark q of this fixed clock, sample an endpoint

    J_k(q) with law P_(Q_k(q)).

Combining GTC6 and GTC9 proves the exact original marginal identity

    integral Law(J_k(q))nu(dq)
                           =k(w)|w|^(-d-sigma)dw.             (GTC10)

At this frozen q the endpoint has a continuous mean-zero martingale
bridge whose covariance matrix satisfies

    l^2 q I<=A_u<=L^2 q I,       0<=u<1,                     (GTC11)

where one valid choice is

    l^2=(lambda/Lambda)^2 lambda^(1/alpha),
    L^2=(Lambda/lambda)^2 Lambda^(1/alpha).

The clock itself has not acquired any state-dependent rate. The state
changes the transformed size Q_k(q) and the bounded endpoint tilt only.

## GTC4. A simultaneous N-particle jump kernel in every dimension

Let particles i=1,...,N have arbitrary frozen admissible rows k_i.
At each common mark q, sample their endpoints independently according
to `P_(i,Q_i(q))`. The joint Levy kernel is

    M(dJ_1,...,dJ_N)
          =integral product_i P_(i,Q_i(q))(dJ_i) nu(dq).      (GTC12)

Every d-dimensional marginal is EXACTLY its original stable row by
GTC10. The joint kernel is invariant under each individual sign reversal
J_i -> -J_i. It is a Levy kernel because, with a structural C,

    integral (1 wedge sum_i |J_i|^2) M(dJ)
                    <=integral (1 wedge C N d q)nu(dq)<infinity.

The canonical symmetric-truncation drift is zero. Replacing a joint
velocity truncation by the single-particle truncation in a marginal
test changes only an integrable odd term, so it creates no drift.

The interpolating martingales used to estimate a jump are independent
under the product of the frozen tilted Brownian path measures. Their
block covariance matrix is diagonal, and every block satisfies GTC11.
This interpolation is an auxiliary calculation DURING ONE JUMP; it is
not identified with an added physical Brownian component.

## GTC5. Uniform inverse moments of replica velocity spread

Let P be the orthogonal projection in R^(Nd) removing the particle mean,
and put

    m_dim=d(N-1),
    U=P(V_1,...,V_N),
    R_epsilon=(epsilon^2+|U|^2)^(1/2),
    Y_epsilon=R_epsilon^(-beta),         beta>0.

Assume

    m_dim l^2>=2(beta+2)L^2.                                 (GTC13)

Along the independent frozen bridges at common q, Ito's formula gives
the drift

    -(beta/2)R^(-beta-2)tr(P A_u P)
       +(beta(beta+2)/2)R^(-beta-4)U^T P A_u P U.

The trace is at least `m_dim l^2 q` and the quadratic form at most
`L^2 q |U|^2`. Hence the drift is at most

    -(beta m_dim l^2/4) q R^(-beta-2).                         (GTC14)

The bridge is centered, and its projected second moment satisfies

    E R_u^2<=R_initial^2+m_dim L^2 q u.

Jensen's inequality for the negative power, followed by integration
over the bridge time, proves the endpoint decrement

    E Y_after-Y_before
       <=-(beta m_dim l^2/4) q
                    (R_initial^2+m_dim L^2 q)^(-(beta+2)/2).  (GTC15)

It is nonpositive at EVERY clock size q. On
`R_initial^2/m_dim<=q<=2R_initial^2/m_dim`, it is at most
`-b_beta R_initial^(-beta)` with

    b_beta=(beta l^2/4)(1+2L^2)^(-(beta+2)/2)>0.

Integrating this band of the fixed stable clock gives the full joint
generator inequality

    L_joint Y_epsilon
       <=-c_* m_dim^alpha R_epsilon^(-beta-sigma),            (GTC16)

where

    c_*=b_beta (c_(d,sigma)/alpha)(1-2^(-alpha))>0.

Small q is integrable by the centered second-difference bound O(q),
and large q is integrable by boundedness of Y_epsilon at fixed epsilon.
No infinite large-jump second moment is used.

## GTC6. Exact finite-cutoff realization and uniform generator error

For a clock cutoff delta>0, retain q>=delta. Its intensity
`(c_(d,sigma)/alpha)delta^(-alpha)` is finite and independent of every
particle state. The kinetic process is constructed recursively: between
events use `X_i'=V_i`, and at each event transform q by Q_i and draw the
private tilted Gaussian endpoint. One explicit measurable endpoint
sampler proposes a Gaussian with covariance Q_i I and accepts with
probability k_i(w)/Lambda; its acceptance probability is at least
lambda/Lambda. Thus neither a state-dependent Poisson rate nor an
unproved measurable family of Brownian bridge solutions is needed for
the finite actual process.

For a scalar C_b^2 velocity test phi, the removed q range has generator
error

    |(L_i-L_i^delta)phi|
       <=[c_(d,sigma) d L^2/(2(1-alpha))]
                           ||D^2 phi||_op,infinity delta^(1-alpha).
                                                               (GTC17)

The proof is Taylor's formula, the centered endpoint, and its second
moment bound `E|J_i(q)|^2<=d L^2 q`, integrated over (0,delta).
For a joint test replace d by Nd. This is uniform in all frozen states.

At the endpoint level the cutoff is soft: the exact marginal measure is

    k_i(w) integral_(Q_i(delta))^infinity g_u(w)nu(du) dw,

not a hard cutoff in |w|. This follows directly from GTC9 and must be
retained in any martingale-problem identification.

Since every omitted q contribution in GTC15 is nonpositive, GTC16 holds
for the cutoff generator whenever

    epsilon^2>=m_dim delta.                                  (GTC18)

Bounded-test Dynkin and Jensen then yield, for any initial law,

    E R_epsilon(t)^(-beta)
       <=[c_* m_dim^alpha (sigma/beta)t]^(-beta/sigma),
    t>0, epsilon^2>=m_dim delta.                              (GTC19)

At fixed delta one cannot send epsilon to zero: the event with no common
clock event can preserve zero spread. The diagonal condition is essential.
If the centered velocity laws converge weakly at a given positive time
along delta_j ->0, the usual bounded continuous truncation of the inverse
power, followed by monotone convergence, passes GTC19 to that weak limit.
This statement by itself does not identify the limit's generator.

## GTC7. Conditional independence and the remaining actual-law interface

Suppose each particle uses the same deterministic own-state or own-history
rule, their initial states are iid, and all private sampling seeds are
independent. Conditional on the COMPLETE finite-cutoff common clock and
its marks, the trajectories are iid: each is the same recursive function
of its own initial state/private seeds and that fixed clock. This is an
exact finite-cutoff assertion, not a uniform conditional smoothing bound.

An infinite-activity limit requires tightness and original-generator
identification. The uniform error GTC17 helps with smooth tests, but
does not by itself pass a merely measurable coefficient through weak
state convergence. The inherited continuous classical-row construction
is a possible compatible place to perform that identification, with all
its hypotheses checked separately. Nor is conditional iid given the
complete clock automatically closed under arbitrary weak limits; an
additional common latent limit variable may be needed.

Finally, uniform ellipticity INSIDE the continuous interpolation does
not turn the physical process into a kinetic Brownian diffusion. Position
is frozen during the auxiliary bridge, and physical position still
integrates only the actual cadlag endpoint velocity over physical time.
Operational Brownian occupation estimates cannot be substituted for
that physical-time measure. GTC19 controls velocity replica spread;
it does not supply conditional spread at a common position, spatial
uniform integrability, same-law scalar identification, or the Holder
estimate.

The gained statement is an exact full-dimensional, full-row common-clock
representation with uniform local martingale bridge bounds and actual
finite-cutoff replica estimates. It removes the angular Lipschitz-map
restriction from this particular construction while retaining its
physical-time and infinite-activity obligations.
