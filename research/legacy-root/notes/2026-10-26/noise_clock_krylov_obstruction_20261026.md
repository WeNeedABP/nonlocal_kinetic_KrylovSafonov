# Noise observation alone does not give a general two-clock Krylov theorem

Date: 2026-10-26. Author: `/root/fresh_target_attack/parabolic_fiber`.
Status: complete auxiliary countermodel; whole-file separate reconstruction
reported NO_GAP_FOUND, with shared-discovery provenance below.
This is not a counterexample to the stable-kernel
target or to the special GCL lift.

## NKO1. Precise deterministic-clock countermodel

There is one fixed pair of deterministic clock speeds on [0,3],

    a=1 on [0,1] and [2,3],   a=0 on (1,2),
    b=1-a,

and smooth-in-v, piecewise-smooth-in-u coefficients A_N(u,v) with

    7/10 <= A_N <= 3/2,

such that the actual diffusions starting at the SAME deterministic point

    X_0=V_0=0,
    dX_u=b(u)V_u du,
    dV_u=sqrt[2a(u)A_N(u,V_u)] dW_u                  (NKO1.1)

have the following property. There exist fixed finite R_x,R_v,c>0 and
Borel sets

    D_N subset J x [-R_x,R_x] x [-R_v,R_v],
    J=[5/2,3],

with |D_N| tending to zero but

    E integral_J a(u) 1_(D_N)(u,X_u,V_u)du >=c        (NKO1.2)

for all sufficiently large N.

In particular no finite-p Krylov estimate, or uniform absolute-continuity
modulus for NOISE occupation, holds for the entire class of merely bounded
elliptic A with these disjoint clock speeds. The failure is measured against
ordinary operational `du dx dv`; it is not an artifact of pushing an atomic
conditional physical clock into `dr dx dv`.

There is also no covariance-degeneracy explanation on J. Put
`t(u)=integral_0^u b(r)dr`. The usual past reference controllability Gram is

    Sigma_u=integral_0^u a(r)
                 (t(u)-t(r),1)(t(u)-t(r),1)^T dr
            = [[1,1],[1,1+(u-2)]]   for u in J.     (NKO1.3)

Its determinant is u-2 in [1/2,1], its trace is at most 3, and hence
`(1/6)I <= Sigma_u <= 3I` throughout J. The fixed-terminal stochastic integral

    M_s^(u)=integral_0^s sqrt[2a(r)A_N(r,V_r)]
                              (t(u)-t(r),1)dW_r,  s<=u,

ends at `(X_u,V_u)`. Its bracket at s=u, with A_N inserted, is bounded
above and below by fixed multiples of this same Gram. This is not the
process bracket of `(X,V)`, whose X row vanishes. Thus even this fixed,
uniformly nondegenerate
integrated covariance does not rescue the proposed broad theorem.

## NKO2. Exact one-stage terminal-density amplification

Work first on the velocity torus R/(2pi Z), with Lebesgue density p>0,
smooth and of integral one. Fix delta=1/8. Choose a large integer n,
write tau=n^(-2), and set

    Q(v)=p(v)[1+delta cos(nv)],
    rho(s,v)=p(v)+s Q''(v),  0<=s<=tau,
    A(s,v)=Q(v)/rho(s,v).                           (NKO2.1)

These formulas give EXACTLY the forward equation

    partial_s rho=partial_vv(A rho).

Mass is exactly one because the integral of Q'' is zero. Let

    D_j=sup_v |p^(j)(v)|/p(v), j=1,2,
    e_n=(1+delta)D_2/n^2+2delta D_1/n.

For theta=s n^2 in [0,1], direct differentiation gives

    rho/p=1-delta theta cos(nv)
       +theta[(1+delta cos(nv))p''/(n^2 p)
                            -2delta sin(nv)p'/(n p)].            (NKO2.2)

Choose n so that e_n<=1/8. Then `3/4<=rho/p<=5/4` and
`7/8<=Q/p<=9/8`, so rho is positive and

    7/10 <= A <= 3/2.                               (NKO2.3)

At the terminal time,

    |rho(tau,v)-p(v)[1-delta cos(nv)]|<=e_n p(v).    (NKO2.4)

Consequently, by increasing n further, this terminal density is an
arbitrarily accurate relative approximation to multiplying p by
`1-delta cos(nv)`. No asymptotic homogenization theorem is used.

For each finite construction, A is smooth and periodic in v and smooth
within its time stage. Its positive square root is spatially Lipschitz.
The actual scalar SDE therefore has the usual unique strong solution on
each stage; interlacing the finitely many time stages is literal. Its
forward law is rho by the displayed classical forward equation and the
standard uniqueness for these smooth periodic coefficients.

## NKO3. Finite lacunary cascade and explicit concentration sets

Start p_0=1/(2pi). Inductively apply NKO2, with integers n_j chosen so large
that

    n_j>4 sum_(i<j)n_i,
    tau_j=n_j^(-2)<=2^(-j-2),
    e_(n_j)<=(1-delta)epsilon_j,
    epsilon_j=2^(-j-4).

At each stage p_(j-1) is a positive smooth finite Fourier polynomial, so
its relative derivative bounds are finite and such an integer exists.
The total stage length is at most 1/4. The densities p_N at the end satisfy

    c_- R_N <= p_N <= c_+ R_N,
    R_N(v)=(1/(2pi)) product_(j=1)^N[1-delta cos(n_jv)],           (NKO3.1)

where

    c_-=product_(j>=1)(1-epsilon_j)>=15/16,
    c_+=product_(j>=1)(1+epsilon_j)<infinity.

The comparison follows by iterating NKO2.4. The lacunarity ensures that
R_N has integral one. More explicitly it rules out every nonzero frequency
relation with coefficients of magnitude at most three that is needed for
the following moment calculations.

Put `Z_N(v)=sum_(j=1)^N cos(n_jv)`. Under normalized Lebesgue measure U,

    E_U Z_N=0,  Var_U Z_N=N/2.

Under the probability density R_N,

    E_(R_N) cos(n_jv)=-delta/2,
    E_(R_N) cos^2(n_jv)=1/2,
    E_(R_N)[cos(n_iv)cos(n_jv)]=delta^2/4, i!=j.

Each identity follows by Fourier expansion; all unwanted nonzero
frequencies integrate to zero by the stated lacunarity. Therefore

    E_(R_N) Z_N=-delta N/2,
    Var_(R_N) Z_N=N(1/2-delta^2/4).

For the deterministic sets

    E_N={v mod 2pi : Z_N(v)<=-delta N/4},

Chebyshev gives

    U(E_N)<=8/(delta^2 N),
    R_N(E_N)>=1-8/(delta^2 N).                     (NKO3.2)

Thus the terminal densities p_N put a fixed positive mass on sets of
Lebesgue measure tending to zero. This proves failure of uniform
integrability directly, without invoking an infinite Riesz-product limit.

## NKO4. Common deterministic initial point and real-line realization

For each N place its finite cascade at the END of operational [0,1].
Before its first stage use coefficient A=1. The waiting length h_N is
`1-sum_(j<=N)tau_j`, hence belongs to [3/4,1]. Start the real-line SDE at
V_0=0 and extend all cascade coefficients periodically in v.

The wrapped density after the initial Brownian wait is

    w_h(v)=sum_(k in Z)(4pi h)^(-1/2)
                               exp[-(v+2pi k)^2/(4h)].

For v in [-pi,pi] and h in [3/4,1], its k=0 term is at least
`(4pi)^(-1/2)exp[-pi^2/3]`. Thus, with one fixed c_0>0,

    w_(h_N)>=c_0 p_0.

The transition operator of the fixed finite cascade is positivity
preserving and linear on initial measures. Its actual wrapped terminal
law therefore dominates c_0 p_N. In particular,

    P(V_1 mod 2pi in E_N)
       >=c_0 c_- [1-8/(delta^2 N)].                (NKO4.1)

This starts from the same deterministic velocity zero for every N.
There is no change of initial law hidden in the concentration construction.

The real-line velocity is a continuous martingale. Since A_N<=3/2,

    E V_1^2<=3.

Choose one sufficiently large R_x. For the real receiving sets

    B_N={v in [-R_x,R_x] : v mod 2pi in E_N},

the second-moment bound and NKO4.1 give `P(V_1 in B_N)>=c_1>0` for all
large N. Their Lebesgue measures tend to zero: the fixed interval
[-R_x,R_x] intersects only finitely many periods, each contributing at
most |E_N|. This is a genuine real-line, compact receiving-set statement.

## NKO5. Transport records the terminal concentration; noise then preserves it

Set A_N=1 after operational time 1. On [1,2] noise is off and transport
is on, so

    V_u=V_1,   X_u=(u-1)V_1.

On [2,3] transport is off and noise is on. Consequently

    X_u=V_1,   V_u=V_1+sqrt(2)(W_u-W_2).

For J=[5/2,3], every source position stays at the concentrated terminal
value V_1. Also `E V_u^2<=5` on [2,3]. Choose a fixed R_v so large that
`5/R_v^2<=c_1/2`. Then for every u in J and all large N,

    P(X_u in B_N, |V_u|<=R_v)>=c_1/2.

Take

    D_N=J x B_N x [-R_v,R_v].

Their volume tends to zero, while Tonelli gives NKO1.2 with c=c_1/4.
The reference Gram computation in NKO1.3 is immediate: the first noise
block contributes `(1,1)(1,1)^T`, the final block through u contributes
`(u-2)(0,1)(0,1)^T`, and the transport block contributes no noise.

Thus the failure occurs at positive physical age t(u)=1 and with a
uniformly nondegenerate past Gram, not just at the initial singular layer.

## NKO6. What this excludes, and what remains possible for GCL

The primary local paper of Hao--Zhang, *Harnack estimates for nondivergence
kinetic equations*, arXiv:2609.15534v1, was opened and its Section 2.1 read:
https://arxiv.org/html/2609.15534v1 . Its Theorem 2.7 uses simultaneous
transport and uniformly elliptic diffusion. The proof differentiates an
amplitude multiplying the full future Gaussian covariance, then uses its
deterministic scale-doubling property to telescope the logarithmic scale
integral; see (2.17)--(2.23). It does not state a theorem for arbitrary
disjoint clocks. NKO shows that merely replacing its observation measure
by a(u)du and retaining integrated Gram bounds cannot give such a theorem.

The countermodel does NOT have the actual GCL structure. A stable clock
has infinitely many noise events in every nonempty physical time interval;
it cannot contain the pure transport block used here. More particularly,
each GCL flat-physical-time interval interpolates ONE frozen odd
bi-Lipschitz tail map. Our first noise block freely changes A during its
concentration cascade. Its terminal transition is therefore not a single
uniformly bi-Lipschitz heat-martingale transform of one Gaussian endpoint.

Accordingly NKO does not refute a noise-occupation theorem using the full
stable-clock law, Palm averaging, and the special frozen-map structure.
Those are essential additional hypotheses to exploit. Neither conditional
clock laws nor NKO justify a naive replacement of operational noise measure
by physical Lebesgue time. The proposed original-kernel spatial-occupation
transfer and the full Holder problem remain open.

## Verification provenance

The author and `/root/fresh_target_attack/parabolic_fiber/actual_time_variation`
independently found exact finite forward-density amplification mechanisms.
The written version uses the author's simpler linear flux interpolation
NKO2. The other agent separately reconstructed that interpolation, the
ellipticity bounds, all lacunary first/second moments, the compact real-line
lift, and the clock countermodel, finding no gap. That agent supplied the
positive waiting-density argument for deterministic V_0=0. It subsequently
read the whole file at `4ffff2b0fd923930be0c9111b621f4d190223c85`, rechecked
all constants and scope statements, opened the named Hao--Zhang primary
source, and reported NO_GAP_FOUND. Its optional bracket-notation
clarification is incorporated above. The parent agent also independently
reconstructed the complete argument and is recording a separate review.
