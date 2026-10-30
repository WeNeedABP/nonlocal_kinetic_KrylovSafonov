# A fixed rational velocity observation pays bridge tails, not clock leverage

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete fine-kernel comparison and frozen-prior diagnostic;
independent audit requested. No actual-law rectangle estimate is asserted.

Inputs: SDK's bounded Gaussian tilt dilation, DBP's upper clock cutoff,
HPR's coefficient potential, and PHR/WOR's matched frequency construction.
Write alpha=sigma/2 in (0,1) and nu(dq)=c q^(-1-alpha)dq. All current
marks satisfy q<=q_max. This note tests ONE fixed heavy-tailed velocity
observation, rather than changing its radius with the terminal lag.

## RFV1. Uniform two-sided comparison of the current bridge kernel

Fix R>0 and the finite-variance rational probability density

    p_R(v)=c_(d,R) (R^2+|v|^2)^(-(d+3)/2).

Let Y be an SDK current increment at fraction u, and let G be an
independent Gaussian of covariance theta q(1-u)I, where
0<=theta<=theta_max. Thus Y has a bounded Gaussian tilt of variance
Q u with c q<=Q<=C q. Set Z=Y+G. Uniformly in the row, q<=q_max,
u in [0,1], and theta in the stated interval, all fixed polynomial
moments of Z are bounded by structural constants depending also on
q_max and theta_max.

Put k=(d+3)/2. The elementary quadratic-weight inequalities give

    2^(-k)(1+|z|^2/R^2)^(-k)
       <=p_R(v-z)/p_R(v)
       <=2^k(1+|z|^2/R^2)^k.                             (RFV1)

Integrating the upper bound uses the uniform 2k-th moment. For the
lower bound use Jensen on x->x^(-k):

    E(1+|Z|^2/R^2)^(-k)
       >=(1+E|Z|^2/R^2)^(-k).

Therefore there are 0<c_*<=C_*<infinity, independent of q,u and row,
such that

    c_* p_R <=p_R*Law(Y+G)<=C_* p_R.                    (RFV2)

Both fraction endpoints are included. No tail cutoff on the actual
velocity increment is needed, and no constant diverges when q goes
to zero. The constant depends on the fixed observation scale R;
this is not a uniform R->0 assertion.

## RFV2. The predictable relative-power fine edge

Use one actual incoming-history measure pi(dj), incoming state
(x_j,v_j), and nonnegative PREDICTABLE old/recent weights A_j,B_j.
Apply the same base observation to every component. Let m_0,n_0 use
the pure velocity kernel p_R, and let m_1,n_1 additionally contain
the current increment and remaining Gaussian from RFV1. The row may
depend arbitrarily on j and q. Pointwise integration of RFV2 gives

    c_* m_0<=m_1<=C_* m_0,
    c_* n_0<=n_1<=C_* n_0.                              (RFV3)

Consequently, for any fixed p>1,

    c_*^p C_*^(1-p) integral n_0^p m_0^(1-p)
       <=integral n_1^p m_1^(1-p)
       <=C_*^p c_*^(1-p) integral n_0^p m_0^(1-p).       (RFV4)

The same bound controls any fine potential bounded by a structural
constant times this relative power, including squares of bounded
conditional matrix labels. It does NOT prove the two-row coefficient
gradient estimate needed before such a potential can be used.

For actual predictable non-A populations, the operational factor is
q du. Since

    integral_(0,q_max] q nu(dq)<infinity,                 (RFV5)

a Palm average of RFV4 has no small-q loss at this fine endpoint,
provided the incoming entropy on its right belongs to the SAME prior
and conditioning convention. In particular the bridge's Gaussian
tail and its u=0 or u=1 fraction limits are not an obstruction here.

There are two precise limitations. First, arbitrary endpoint-weighted
Doob populations have a posterior h_(j,u) inside the Y integral;
RFV3 for their recent density does not follow from its component mean
alone. WIC/NAC retain that additional current and entropy. Second,
when the calculation is conditional on the complete clock, the
incoming prior in RFV4 is conditional on that SAME clock. Averaging
its convex entropy does not give an upper bound by the entropy of
the unconditioned physical mixture. One must retain the clock label
or supply the actual averaging identity; no Jensen inequality in the
opposite direction is used here.

## RFV3. The off-diagonal Gaussian leverage still costs 1/q

Work in d=1. Put the current physical time at zero, the terminal time
at lag h, and use current fraction u in [1/4,1/2]. Let a=q(1-u), and
write for the intervening non-A clock

    S_h=sum_(0<r<h) q_r,
    T_h=sum_(0<r<h) q_r(1-r/h),
    R_h=sum_(0<r<h) q_r(1-r/h)^2.

In terminal coordinates (U,V)=(X+hV,V), the remaining Gaussian Gram is

    C=[[h^2(a+R_h), h(a+T_h)],
       [h(a+T_h), a+S_h]].                              (RFV6)

The current velocity direction is L=(h,1). Restrict the intervening
clock to an event with S_h<=C q and with a clock atom of size comparable
to q in a fixed middle subinterval of (0,h). Then

    S_h+R_h-2T_h=sum q_r(r/h)^2 >=c q,
    det C >=h^2 a sum q_r(r/h)^2 >=c h^2 q^2,
    det C <=C h^2 q^2.

The exact inverse quadratic form has numerator
`h^2(S_h+R_h-2T_h)`, so

    c/q<=L^T C^(-1)L<=C/q.                              (RFV7)

At matched lags h~q^alpha the stated clock event has probability
bounded below uniformly as q decreases to zero. A direct Poisson
proof uses one q-scale mark in the middle subinterval, no marks
above a small multiple of q outside the chosen event, and a small
total of the remaining marks. The fixed upper q cutoff and removal
of the finite A channel do not affect this small-scale lower bound.

Adding independent terminal velocity noise with density p_R does
not add any noise to U. It makes no change to RFV6--7, which is the
Gaussian metric used by the amplitude-potential dissipation estimate.
Thus the fine comparison RFV4 does not replace the off-diagonal
leverage by a bounded constant.

## RFV4. The matched-band potential loss survives the rational observation

For completeness the PHR frozen-prior diagnostic persists with this
fixed p_R. Take X Haar on the spatial circle and V_pre=0 at EVERY
hypothetical current time. This is deliberately not an evolving law.
Use the admissible Gaussian clock rows

    a_q(x)=1+epsilon cos(n_j x) for q in I_j,
    a_q(x)=1 otherwise,

with disjoint narrow q bands around q_j, and

    h_j=q_j^alpha,     n_j h_j sqrt(q_j)=1.

PHR2 verifies that these rows give one fixed stable-comparability
tuple. At current fraction u, the actual increment is Gaussian with
variance a_q(X)q u. Observe the terminal pair (U,V) through the
Gaussian theta C of RFV6 and independently through p_R in its
terminal velocity coordinate. Let m_theta be its density and Q_theta
the density weighted by the centered coefficient a_q(X)-1. Set

    V_p(theta)=integral Q_theta^2/m_theta^(2-p), 1<=p<2.  (RFV8)

This is a genuine common-Gaussian convex potential in theta, so its
amplitude loss is nonnegative. At epsilon=0, the Gaussian perturbation
(Z_U,Z_V) around (X,0) has covariance

    D_theta=q u (h,1)(h,1)^T+theta C.

On RFV3's clock event and the matched q/h bands,
`D_(theta,VV)=O(q)` and

    D_(theta,UU)=h^2[q u+theta(a+R_h)].                  (RFV9)

Haar convolution gives
`m_theta^0=p_R*g_(D_(theta,VV))`. The first variation of Q is

    Q_theta/epsilon
      =Re(exp(i n_j U)
             E[exp(-i n_j Z_U)p_R(v-Z_V)])+O(epsilon p_R(v)).

The rational density has a bounded score and polynomial moderation.
Its shift difference therefore obeys

    |p_R(v-z)-p_R(v)|
       <=C_R |z|(1+|z|/R)^(d+3) p_R(v).

Since Z_V has variance O(q), uniformly on the displayed event,

    E[exp(-i n_j Z_U)p_R(v-Z_V)]
      =p_R(v) exp(-n_j^2 D_(theta,UU)/2)
                                             +O(sqrt(q) p_R(v)).

The same estimate gives m_theta^0=p_R[1+O(sqrt(q))]. Gaussian
parameter differentiation in the bounded relative current-variance
perturbation supplies uniform higher epsilon derivatives; its
whitened scores have bounded Gaussian moments, and RFV1 pays their
convolution with p_R. It follows that

    V_p(theta)=(epsilon^2/2) integral p_R(v)^p dv
                  exp(-n_j^2 D_(theta,UU))
                       +O(epsilon^2 sqrt(q))+O(epsilon^3). (RFV10)

All errors are uniform for u, theta and p in fixed compact ranges.
For theta_1>theta_0>0, the exponent increase in RFV10 is bounded
below by a positive constant on the matched bands. Choose epsilon
small and then j large. This proves

    V_p(theta_0)-V_p(theta_1)>=c epsilon^2.               (RFV11)

Combining RFV7 and RFV11, each band contributes a fixed positive
amount to the nonnegative auxiliary rectangle

    integral dh E integral nu(dq) integral_0^1 q du
       [V_p(theta_0)-V_p(theta_1)] L^T C^(-1)L,

because its three scaling factors are h_j, q_j^(-alpha), and q/q_j.
The sum over j diverges. In contrast every fine observed power and
coefficient potential is uniformly bounded by RFV2, and its fine
operational Palm integral is finite by RFV5.

This is a diagnostic for a geometry-only transfer of the rectangle.
It is NOT an actual-law counterexample, and does not settle the
relative two-row coefficient-gradient problem. It isolates the
remaining loss: the 1/q leverage and the changing spatial projection
still require the actual evolution or a signed telescope. The current
bridge's velocity tail is already paid by a fixed p_R.

## RFV5. Terminal-lag orientation is a separate bookkeeping obligation

In Galilean coordinates a physical terminal p_R observation lies on
the rank-d direction L_t=(-t I,I). When the terminal time changes,
this heavy-tailed direction rotates. Convolution of p_R on L_t with
a nondegenerate Gaussian is not in general pointwise comparable to
the same construction on a different L_(t'): along a large ray in
L_t, the first kernel has polynomial tails, whereas the component
transverse to L_(t') forces Gaussian decay in the second.

Thus RFV2's fine-edge comparison does not itself supply HPR12's
amplitude-versus-lag comparison. Keeping the heavy-tailed direction
fixed instead changes the corresponding physical-transport identity
and requires retaining its observation current. Either choice is
legitimate when its exact term is carried; neither provides a free
terminal-lag telescope.
