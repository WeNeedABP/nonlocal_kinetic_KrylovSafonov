# SFM35 — Exact small-mark matrices, Stein transport, and the kinetic Gaussian clock

20 November 2026. Author: /root/duality_alternative.
Written auxiliary identities and diagnostics; independent audit requested.
The unrestricted target remains open.

Prior work checked completely: SMR, flux_small_mark_matrix_entropy_reduction.md,
7ff14ed2226a827b81cd874b761d5b66d2e3f97a; PRF,
25c02c2cf7231b903ba6a001ce7b90b949aace81; ASC28,
597b7a7e4caa00927dc96026bb6837629023bf57; and PMF34,
9118ee3414d7ab4a1ebade973c811acc6a8279bc.
SMR already extracts a finite latent small-mark moment matrix with an
absorbable fourth-order Student-observation remainder and retains its
Stein transport current. The present point is the EXACT segment flux,
Gaussian same-mass lower and weighted L2 bounds, and its exact positive
annular variation. It does not reclassify SMR as an untried approach.

## SFM1. One original law and an exact positive truncated flux

Let mu be a finite nonnegative original source measure, retaining time,
position and predictable history as parameters. Its mass is M0. At each
source its original row k(w) is even and lambda<=k<=Lambda. Put
nu(dw)=|w|^(-d-sigma)dw and beta=2-sigma>0. For a cutoff r>0 define
the positive matrix measure J_r in receiving velocity u by

    integral phi(u) J_r,ij(du)
      =integral mu(dz) integral_(|w|<=r) k_z(w) w_i w_j
               integral_0^1(1-theta)phi(v+theta w)dtheta nu(dw). (1)

For smooth compact tests the centered Taylor identity gives EXACTLY

    L_(k,|w|<=r)^* mu=partial_ui partial_uj J_r,ij.        (2)

Evenness cancels the linear term. All integrals are absolutely justified
by the finite second moment of the truncated stable kernel. No Riesz
potential changes the mass carrier, and no Taylor remainder is dropped.

For any translation-invariant velocity observation rho_e, put

    P_e=rho_e*mu,       M_(r,e)=rho_e*J_r.                (3)

Then the observed small-mark operator is div_v div_v M_(r,e). In all
following single-scale assertions r=e and M_e=M_(e,e).

The retained |w|>e part is the EXACT positive observed jump operator
L_(A_e,>e)^*P_e, with
A_e(y,w)=E[k(w)|observed y]. It remains even and in [lambda,Lambda];
its total jump rate is at most C e^(-sigma).
All original physical births, exits and source terms must also be
observed and retained when (2) is used in a kinetic equation.

## SFM2. Student observations give pointwise same-mass ellipticity

Take
rho_e(u)=C e^m(e²+|u|²)^(-(d+m)/2), m>max(sigma,4).
For |a|<=e, rho_e(u-a)/rho_e(u) lies between structural positive
constants. Therefore (1) gives

    c e^beta P_e I <= M_e <= C e^beta P_e I.              (4)

This is a finite positive matrix on the SAME observed mass P_e.
It holds for every order sigma in (0,2), all dimensions, and merely
measurable original rows. It differs from the full Riesz formula,
whose matrix acts on a different mass.

For a common bounded original field 0<=g<=1, write
P_g=rho_e*(g mu), b=P_g/P_e, and let M_g be (3) with g mu.
The posterior variance is

    V_e=integral P_e Var(g|observed y).                   (5)

The pointwise relative kernel bound yields

    integral |M_g-b M_e|²/P_e <=C e^(2beta) V_e.          (6)

Indeed, conditioned on the unshifted observation, the normalized
matrix segment multiplier is bounded; its covariance with g is
bounded by the conditional standard deviation of g.

When position is NOT blurred, VPR's source/receiver competitor g(t,x,y)
gives, on this same original measure,

    V_e<=C e^sigma E_g,
    E_g=integral mu(dz) integral
                  |g(t,x,v+w)-g(t,x,v)|² k_z(w)nu(dw).  (7)

Thus (6) is C e^(4-sigma)E_g. No source coefficient is shifted.

## SFM3. Gaussian upper bounds fail, but a weighted L2 budget survives

For the Gaussian rho_e of covariance e²I, evenness gives

    [rho_e(u-a)+rho_e(u+a)]/2
                  >=exp(-|a|²/(2e²))rho_e(u).

Consequently the lower bound in (4) still holds. Its upper bound
does not: already for mu=delta_0 and constant k, the segment flux
divided by rho_e grows exponentially in an observed tail direction.

There is instead the uniform weighted estimate

    integral |M_e|²/P_e <=C e^(2beta) M0.                 (8)

To prove it, condition on the unshifted Gaussian observation and
normalize the finite mark measure |w|² 1_(|w|<=e)nu(dw).
Jensen reduces (8) to the Gaussian shift identity

    integral rho_e(u-a)rho_e(u-b)/rho_e(u)du
                                      =exp(a dot b/e²),   (9)

with |a|,|b|<=e. The row bound k<=Lambda and the finite theta integral
then give (8). Matrix norms may be Frobenius norms throughout.

The same conditioning, Cauchy--Schwarz, and (8) imply

    integral |M_g-b M_e|
                    <=C e^beta sqrt(M0 V_e).             (10)

For velocity-only observation, (7) is valid for Gaussians as well,
because rho_e(u)<=C e^sigma |u|^(-d-sigma). Hence the right side of
(10) is C e^(2-sigma/2)sqrt(M0 E_g).
A weighted L2 version of the COLOURED covariance is not asserted from
(8) alone.

The matching r=e matters. At a fixed positive mark cutoff r, Gaussian
observation width e->0 gives an upper bound exp(C r²/e²), and that
growth is real for mu=delta_0 and constant row. In (9), restrict both
shifts to a fixed same-direction outer subannulus and a theta interval
away from zero and one. The corresponding positive contribution is
at least c r^(2beta)exp(c r²/e²). Thus a fixed truncated flux cannot
be treated as a uniformly L2-bounded matrix label through arbitrarily
fine Gaussian observation.

All these Gaussian statements also hold for a nondegenerate full-phase
Gaussian covariance Sigma_e provided the squared Sigma_e-inverse length
of every vertical shift (0,w), |w|<=e, is uniformly bounded. For (10)
one must then use the posterior variance for THAT full-phase observation.
The velocity-only source estimate (7) does not pay an added spatial blur.

## SFM4. Exact Student Stein transport and its coloured covariance

For the Student kernel in SFM2,

    tau_e(u)=(e²+|u|²)/(d+m-2),
    grad_u(tau_e rho_e)=-u rho_e.                        (11)

Let
T_e(y)=integral tau_e(y-v)rho_e(y-v)mu(dz),
T_g analogously, and
J_e(y)=integral(v-y)rho_e(y-v)mu(dz).
Then

    J_e=grad_y T_e,                                     (12)
    YP_e=div_v² M_e+L_(A_e,>e)^*P_e
                           -grad_x dot grad_v T_e
                           +the actual observed source. (13)

For a colour the same identity uses T_g. Thus the common mixed flux
is T_e, not e²P_e.

The fourth noise moment gives
integral P_e Var(tau_e|observation)<=C e^4 M0.
Conditional covariance and Cauchy--Schwarz therefore prove

    integral |T_g-bT_e|<=C e² sqrt(M0 V_e)
                    <=C e^(2+sigma/2)sqrt(M0 E_g)        (14)

for velocity-only observation. This uses m>max(sigma,4).
If m>sigma+4, the stronger original-source weighted competitor

    integral mu(dz) integral rho_e(u)(e²+|u|²)²
                     |g(t,x,v)-g(t,x,v+u)|²du
                                     <=C e^(sigma+4)E_g (15)

also follows from the pointwise kernel comparison with nu.
Neither (14) nor (15) bounds the common ratio T_e/P_e uniformly.

The common-ratio obstruction persists for a correlated full-phase
Student observation. If
rho_Sigma(z) is proportional to
|Sigma|^(-1/2)(1+z^T Sigma^(-1)z)^(-(2d+m)/2), its Stein matrix is

    [(1+z^T Sigma^(-1)z)/(2d+m-2)] Sigma.

After convolution write its scalar factor as R_e. With h=e^sigma and

    Sigma=e² [[a h² I,b h I],[b h I,c I]],

the local principal matrix produced by transport and (1) is

    [[-b e²h R_e I, -(c/2)e² R_e I],
     [-(c/2)e² R_e I, M_e]].                             (16)

Although M_e is comparable to e^beta P_e, (16) need not be positive.
For a point input, R_e/P_e grows quadratically in normalized observed
distance. The determinant on a fixed spatial/velocity direction has
a negative quadratic term in R_e/P_e and becomes negative in the
tails. This is an operator-level diagnostic, not a target counterexample.
Small coloured covariance does not repair this common principal matrix.

## SFM5. A genuine positive kinetic Gaussian matrix at a single scale

Use instead the full-phase Gaussian covariance

    Sigma_e=e² [[a h² I,b h I],[b h I,c I]],   h=e^sigma,
    a c>b²,  b<0, c>0.                                  (17)

Gaussian integration by parts gives the exact common transport current.
The smoothed kinetic equation is

    YP_e=div_(x,v)²(G_e P_e)+L_(A_e,>e)^*P_e
                                      +observed source, (18)

where

    G_e=[[ -b e²h I, -(c/2)e² I],
         [ -(c/2)e² I, M_e/P_e ]].                       (19)

No small common-drift approximation is made. Put
B_e=e^(-beta)M_e/P_e. The paired Gaussian estimate in SFM3 gives
B_e>=ell_0 I, with ell_0 structural once a,b,c are fixed.

The constants in (17) can be selected so that (19) is positive with
the correct kinetic scaling. For example, take c=1, b=-B and a>=2B².
Then the vertical inverse covariance is at most 2/e², so ell_0 has
a lower bound depending only on d,sigma,lambda, independent of B.
Choose B so that B ell_0>1/4, and enlarge a further if necessary.
This gives, with D_h=diag(h I,I),

    G_e >=kappa e^beta D_h².                             (20)

The spatial diffusion scale is e^beta h²=e^(2+sigma);
the cross scale is e^beta h=e²; and the velocity scale is e^beta.
Thus the natural auxiliary age is exactly h=e^sigma.

The Gaussian family itself can be an increasing auxiliary covariance.
Writing e=h^(1/sigma),

    H_h=(1/2)partial_h Sigma_e
       =e^beta D_h
          [[a(1+1/sigma) I,b(1/2+1/sigma) I],
           [b(1/2+1/sigma) I,(c/sigma) I]]
         D_h.                                           (21)

Enlarge a so that
4(1+sigma)ac>(2+sigma)²b². Then H_h is positive and, after adjusting
a structural constant, G_e>=kappa H_h.
This reconstructs the local Aleksandrov commutator mechanism at the
fractional small-mark scale. Its positive matrix uses only a lower
bound for B_e; its upper coefficient resource is the weighted estimate
(8), not a nonexistent pointwise upper bound.

The local primary source is Loher--Mooney--Mouhot--Niebel--Silvestre--Zhu,
arXiv:2610.13921v1, Section 7, equations (32)--(42):
https://arxiv.org/html/2610.13921v1#S7 .
That source treats a fixed finite local coefficient matrix. Equations
(17)--(21) above are independently derived for this truncated nonlocal
observation and do not invoke its theorem for the target class.

## SFM6. The exact auxiliary-scale difference from a passive local label

The original segment measure J_e in (1) is increasing in e in the
positive-semidefinite order. At almost every e its derivative is the
positive annular source with |w|=e. Consequently, for Gaussian
observation along (17),

    partial_h M_e=H_h:D² M_e + K_e(partial_h J_e),          (22)

where the last matrix is positive semidefinite.
The normalised numerator e^(-beta)M_e has in addition the explicit
term -(beta/(sigma h))e^(-beta)M_e.

Thus B_e is not a fixed original matrix label merely evolved by a
common heat flow. The annular production and the normalization debit
must both enter any two-solution coefficient entropy. They cannot be
discarded by referring to (8). The accompanying annular-variance note
derives a genuine source-paid cancellation for COLOURED flux posteriors;
the uncoloured coefficient entropy still has a logarithmic scale cost.

A second independent issue is fidelity: (20)--(21) use a spatial blur
of width comparable to e^(1+sigma). The source-paid covariance (7)
was proved with the original spatial coordinate retained. For the
joint observation the relevant conditional variance must be paid on
that joint carrier. Neither positivity nor (8) supplies that payment.

The supported result is therefore an exact finite-matrix representation
at one scale, a valid Gaussian kinetic coercivity calculation, and a
precise auxiliary-source/colour ledger. A uniform original communication
estimate or a Hölder exponent is not claimed.
