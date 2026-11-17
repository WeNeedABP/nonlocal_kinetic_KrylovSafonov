# Gaussian small-mark powers: a same-prior gain and a scale-potential obstruction

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **GSP27**, version 2 (provenance-only update).
Status: complete auxiliary estimates and static potential countertest;
Version 1 was independently audited NO_GAP_FOUND by `/root/joint_current`.
Version 2 only identifies additional inherited Gaussian inequalities and
records the supporting calculation; no mathematical statement is changed.
No unblurred occupation or Holder theorem is asserted.

The root proposed using Gaussian observation in free-transport
coordinates to remove SMR's Stein transport current. The calculation
below obtains an additional factor p-1 in the absolute-power Taylor
remainder, with no pointwise relative Gaussian bound. It also gives a
concrete admissible shell example for which the scale-dependent
coefficient potentials cannot have the Hao--Zhang one-edge telescope.
The spatial focal projection has a further changing-prior obstruction.

## 1. One prior and one Gaussian observation

Let mu be a nonzero finite positive measure on R^N. It may be the
pushforward of a larger actual history space. For a positive-definite
matrix C, let p_C be the Gaussian density with ACTUAL covariance C:

    p_C(z)=(2 pi)^(-N/2)det(C)^(-1/2)
                              exp[-z.C^(-1)z/2].

Put f=mu*p_C and H_p=int f^p, p>=1. These quantities are finite for
each fixed C, since f is bounded and integrable. Let B:R^d->R^N be
the mark map and assume

    B^T C^(-1)B <= R^(-2) Id_d.                       (GSP1)

At each latent sender keep its ACTUAL even multiplier q(w), with
lambda<=q<=Lambda. The multiplier may depend on all retained history.
No observed equality of two different conditional rows is assumed.
The measure nu(dw)=|w|^(-d-sigma)dw is the full original stable measure.

For 0<delta<=1, define the actual small-mark matrix

    A_delta=(1/2)int_(|w|<=delta R) ww^T q(w)nu(dw).

Its observed numerator is `(B A_delta B^T mu)*p_C`. The exact observed
small-mark forward contribution is

    S_C(L_small^* mu)
       =D^2:((B A_delta B^T mu)*p_C)+F.              (GSP2)

Here all differentiations are in the observed variable y. For a history
space, the notation means integrating each kernel and its corresponding
latent q before taking the indicated observation.

## 2. Fourth-order remainder, including a divergence representative

Fix any c in (1,2), for example c=3/2. Gaussian differentiation and
the elementary inequality absorbing a bounded translated polynomial
into a slightly wider Gaussian give, for |C^(-1/2)u|<=1,

    |D_u^j p_C(z+t u)|
       <=C_(N,j,c)|C^(-1/2)u|^j p_(cC)(z),
                   j=0,...,4, |t|<=1.                (GSP3)

No bound by a constant times p_C at the same covariance is claimed.
The centered Taylor remainder is exactly

    p_C(z+u)+p_C(z-u)-2p_C(z)-D_u^2p_C(z)
      =(1/6)int_0^1(1-t)^3
            [D_u^4p_C(z+t u)+D_u^4p_C(z-t u)]dt.    (GSP4)

Use u=Bw and the factor 1/2 from even pairing. Each fourth derivative
is `div_y[u D_u^3p_C]`. Thus F=div G for an explicit integral of these
third-derivative vectors, and GSP1--4 give

    |F| <= K f_c,
    |C^(-1/2)G| <= K f_c,
    f_c=mu*p_(cC),
    K=C_(N,d,sigma,c) Lambda delta^(4-sigma) R^(-sigma). (GSP5)

Both F and G are integrable. In particular int F=0. The same-prior
absolute estimate immediately gives

    int f^(p-1)|F| <= K H_p,                          (GSP6)

because f_c=f*p_((c-1)C) and convolution contracts Lp. The derivative
representation provides the stronger signed estimate below.

## 3. Two exact same-prior Gaussian inequalities

First, set d_c=c/(2-c)>1. Direct Gaussian algebra gives

    p_(cC)^2/p_C = A_c p_(d_c C),
    A_c=[c(2-c)]^(-N/2).

Cauchy--Schwarz against the SAME positive latent measure mu yields

    f_c^2 <= A_c f f_(d_c).

Consequently, for every p>=1,

    int f^(p-2) f_c^2 <= A_c int f^(p-1) f_(d_c)
                                       <= A_c H_p.  (GSP7)

The last step is Holder followed by Lp contraction; at p=1 it is just
mass conservation. This is not a comparison involving an unrelated
numerator prior and a negative power of a denominator prior. Those
relative-power comparisons can fail, as the inherited Gaussian edge
diagnostic already shows.

Second, the Gaussian-mixture posterior identity is

    D^2 log f(y)=-C^(-1)
           +C^(-1)Cov_mu[Z|Y=y]C^(-1) >=-C^(-1).

The conditional moments here are finite at every y; no unconditional
latent moment is required. Integrating `div(f^p C grad log f)` gives

    int f^p |C^(1/2)grad log f|^2 <= (N/p) H_p.      (GSP8)

For rigor, use compact output cutoffs first. The lower Hessian bound
and Cauchy--Schwarz give a finite preliminary Fisher bound. The cutoff
error then tends to zero by this bound and integrability of f^p,
yielding GSP8 with its displayed constant.

Now integrate F=div G once by parts, and use GSP5, GSP7 and GSP8:

    |int f^(p-1)F|
      <=(p-1) K int f^(p-2)|C^(1/2)grad f| f_c
      <=(p-1)K (N A_c/p)^(1/2) H_p.                 (GSP9)

Thus, uniformly for 1<p<=2,

    BOX:
    |int f^(p-1)F|
       <= C(p-1) Lambda delta^(4-sigma) R^(-sigma) H_p. (GSP10)

All boundary terms vanish by the same estimates. This is the useful
p-1 gain. Zero total mass by itself would not prove it; the divergence
representative and the two same-prior Gaussian inequalities do.

## 4. The entire remaining row is retained

There is also a simple absolute-power estimate for any finite symmetric
mark region E. For a fixed w put u=Bw,

    g_w=(q(w)mu)*p_C=b_w f,       lambda<=b_w<=Lambda.

Its centered contribution to the power pairing is exactly

    J_w=-(1/2)int [f(y+u)^(p-1)-f(y)^(p-1)]
                         [g_w(y+u)-g_w(y)]dy.        (GSP11)

For 1<p<=2, its positive part satisfies

    J_w <= C(p-1)(Lambda-lambda)^2/lambda H_p.       (GSP12)

Indeed, if a=f(y+u)>=b=f(y), positivity requires the second bracket
to be negative. It is then bounded by `Lambda b-lambda a`, while

    a^(p-1)-b^(p-1) <=(p-1)(a-b)b^(p-2).

Writing z=(a-b)/b, maximize
`z[(Lambda-lambda)-lambda z]` over z>=0. The maximum is
`(Lambda-lambda)^2/(4lambda)`. The other ordering is identical.
This proof uses original increment evenness; it never turns that
property into receiving symmetry.

Applying GSP12 on |w|>R pays the WHOLE receiving tail with a bound
C(p-1)R^(-sigma)H_p. On |w|<=R, use the second-order centered difference
as a divergence of a first-derivative vector; the same GSP7--8 argument
gives the same bound. Hence the full original observed collision obeys

    int f^(p-1) S_C(L_q^*mu)
       <=C_(N,d,sigma,lambda,Lambda)(p-1)R^(-sigma)H_p. (GSP13)

This is a clock, not a negative dissipation assertion. The coefficient
in GSP13 has not been turned into a covariance-difference potential.
It therefore cannot be silently telescoped over dr/r.

The original-even law formulation is essential. For a natural row,
one may first use a separately justified exact reciprocal ground
change, such as RGL/GLG, on the same existing actual law. That change
does not preserve every native weight or every numerical moment budget
automatically. No natural drift is dropped inside GSP2--13.

## 5. Exact transport-compatible covariance at the stable scale

For an existing original kinetic law put

    Z_s=(X_s-sV_s,V_s),        L_s=(-s Id_d,Id_d)^T.

Its physical free transport vanishes exactly; a mark is L_s w. Set

    a=(2-sigma)/sigma>0,       r=T-s,
    C_(s,T)=int_s^T (T-u)^a L_u L_u^T du.             (GSP14)

Then

    -partial_s C_(s,T)=r^a L_s L_s^T,
    L_s^T C_(s,T)^(-1)L_s=2(a+2)r^(-2/sigma) Id_d.   (GSP15)

To verify the second identity, shear by `(y,v)->(y+sv,v)`. The scalar
two-by-two covariance becomes

    r^(a+1)/(a+1) *
      [[2r^2/((a+2)(a+3)), -r/(a+2)],
       [-r/(a+2),          1]].                       (GSP16)

Its inverse lower-right entry is `2(a+2)r^(-a-1)`.
This weighted future covariance, rather than `r^a` times the ordinary
Brownian future covariance, avoids an additional full-rank derivative
which the instantaneous rank-d small-mark matrix cannot dominate.

For the observation covariance theta C_(s,T), the physical Gaussian
derivative subtracts `(theta/2)r^a L_s L_s^T` from the small diffusion.
If the physical cutoff is |w|<=delta r^(1/sigma), then its diffusion
matrix is comparable to `delta^(2-sigma) r^a Id_d`. Thus an auxiliary
theta interval comparable to delta^(2-sigma), with a sufficiently small
structural prefactor, preserves a positive diffusion gap.

The theta dependence in the remainder must be retained. At that cutoff,
the fourth-order power error is bounded by

    C(p-1) Lambda delta^(4-sigma) theta^(-2) r^(-1) H_p,

provided delta/sqrt(theta) is bounded; the Gaussian shift estimate
then has a uniform constant. With theta comparable to delta^(2-sigma)
this is `C(p-1)delta^sigma H_p/r`, not the unmodified coefficient
delta^(4-sigma). It is still small for a fixed sufficiently small delta.

The finite normalized matrix entering the auxiliary potential is

    B_R(s,history)=R^(sigma-2)
           (1/2)int_(|w|<=delta R) ww^T q_s(w)nu(dw),
    R=r^(1/sigma).                                    (GSP17)

Unlike the local Brownian coefficient, this latent matrix changes when
the observation lag r changes. The next section shows that this issue
cannot be repaired by citing covariance monotonicity alone.

## 6. A concrete failure of the varying-matrix logarithmic telescope

First work on the normalized two-dimensional torus with coordinates
(y,v), one velocity dimension, uniform prior mu, and periodized Gaussian
observation. This is a static potential test, not a target process.
Fix an integer L>=4, R_j=L^(-j), k_j=L^j, and pairwise disjoint mark bands

    W_j={delta R_j/2<|w|<delta R_j},       j>=1.

Choose a0>epsilon>0 and define ONE Borel increment-even multiplier

    q(v,w)=a0+epsilon cos(k_j v)       on W_j,
    q(v,w)=a0                         elsewhere.      (GSP18)

Its fixed ellipticity bounds are a0-epsilon and a0+epsilon. Every mark
belongs to at most one active band. For
`R_j<=R<=(1+eta)R_j`, with a fixed 0<eta<1/2, all W_l, l>=j, are
included in the cutoff and no earlier band is. Thus GSP17 is exactly

    B_R(v)=a0 delta^(2-sigma)/(2-sigma)
             +epsilon c_delta sum_(l>=j)
                         (R_l/R)^(2-sigma) cos(k_l v),
    c_delta=delta^(2-sigma)[1-2^(-(2-sigma))]/(2-sigma). (GSP19)

At fixed physical s=0 take the covariance C_(0,r) from GSP14, with
r=R^sigma. Its vv entry is R^2/(a+1). The observed density remains
f=1. For any p in (1,2), the scalar coefficient potential is simply

    V_R(theta)=int |B_R*p_(theta C_(0,r))|^2.

Orthogonality of the distinct integer modes gives the EXACT difference

    V_R(theta0)-V_R(theta1)
      =(epsilon^2 c_delta^2/2) sum_(l>=j)(R_l/R)^(4-2sigma)
         {exp[-theta0(R/R_l)^2/(a+1)]
                         -exp[-theta1(R/R_l)^2/(a+1)]}. (GSP20)

For fixed 0<theta0<theta1, its l=j term is bounded below by one positive
constant throughout every displayed R interval. These intervals are
disjoint. Since dr/r=sigma dR/R,

    int_(small lag)^(fixed lag)
             [V_R(theta0)-V_R(theta1)] dr/r
                   >=c * (number of included bands) ->infinity,       (GSP21)

while every corresponding absolute fine entropy H_p equals one.
Therefore the HZS conclusion that this integral is bounded by a
constant times ONE fine entropy edge is false for these varying matrices.

This is also a Euclidean finite-prior obstruction. Take a smooth
compactly supported probability density on R^2 which is constant on
[-2pi,2pi]^2, and retain GSP18. On the smaller box [-pi,pi]^2 its
Gaussian density and coefficient posterior differ from the periodic
expressions by O(exp(-c/R^2)), with first derivative error
O(R^(-1)exp(-c/R^2)). This follows by moving only the kernel tail outside
the constant-density box; the normalized matrices B_R are uniformly
bounded. The comparison is uniform on each R interval above.

To avoid a sign claim for a restricted pointwise potential difference,
use its exact positive heat dissipation. If
`b_theta=((B_R mu)*p_(theta C))/(mu*p_(theta C))`, then for 1<p<2,

    -partial_theta int f_theta^p b_theta^2
       >=(2-p)/p int f_theta^p |grad b_theta|_C^2.    (GSP22)

This is the completed-square Gaussian identity at a FIXED B_R. On the
smaller box the periodic leading mode has velocity derivative of size
k_j, with a fixed L2 lower bound by Fourier orthogonality. The covariance
has Schur complement in the velocity direction comparable to R^2,
so `|grad b|_C^2>=c R^2|partial_v b|^2`. The Gaussian tail errors tend to
zero. Thus GSP22 integrated from theta0 to theta1 again gives a fixed
positive lower bound per band, for all sufficiently large j.
Meanwhile Lp contraction gives `H_p<=||mu||_p^p` uniformly at every
fine covariance. This proves GSP21 with an actual finite Euclidean prior.

The example only refutes the proposed STATIC potential telescope with
the moving cutoff coefficient. It does not claim that this fixed prior
is stationary for the displayed kinetic generator, nor that the
physical entropy equation realizes the adverse static potential at
every time. Indeed the row in GSP18 is position independent, a proper
class with stronger positive regularity results already established.

## 7. The valid spatial projection and its additional unpaid current

Fix a terminal T and project to

    Y_s^T=P X_s+(T-s)P V_s,      PP^T=Id_m.

For this FIXED terminal T, physical transport cancels exactly and a
velocity mark is `(T-s)Pw`. Projecting GSP14 gives the covariance

    C_spatial(s,T)=r^(a+3)/(a+3) Id_m.                (GSP23)

GSP2--13 therefore apply in observed dimension N=m, on the same actual
law, with the same small-mark scaling and the corresponding normalized
projected matrix. No projected natural process is introduced.

However, the HZS logarithmic integration compares different T while
holding s fixed. The spatial latent prior is then
`Law(PX_s+rPV_s)`, which changes with r. Even if the cutoff matrix were
held fixed, those are different prior measures. At fixed s the exact
derivative of their Gaussian density contains

    -div_y E[PV_s p_(theta C_spatial)(y-PX_s-rPV_s)],

in addition to the ordinary Gaussian covariance derivative. The matrix
numerator has its corresponding weighted velocity current, and a
moving cutoff adds its shell derivative. Thus a spatial projection
does not preserve the fixed-prior covariance-order comparison needed
for the one-edge telescope. Erasing this derivative would reintroduce
the omitted kinetic transport in a different parameter.

A fixed cutoff independent of lag avoids the moving matrix but leaves
the rest of the full row as an explicit tail current. Its finite-rate
power cost, or its finer Gaussian-scale cost, grows when that cutoff
is sent to zero. No uniform unblurred estimate follows from that
alternative either. The full-phase target cannot be repaired by
asserting a uniform absolute phase Lp bound: inherited SSC already
constructs actual singular velocity laws in the admissible broad class.

## 8. Provenance and resulting action

Additional inheritance check after the v1 audit: GFT,
`research/2026-11-09-signed-current/notes/
gaussian_fixed_tensor_entropy_and_shear_geometry.md`, blob
`b23ab2b0d716549e79b4621a2edfae7258285b9a`, already combines same-prior
Gaussian square domination and Lp contraction for shifted tensor labels
in GFT3--7. BPF, `binary_polarization_matrix_potential_fine_face_gate.md`
in that same directory, blob
`36bbd00ea2d52419a69c013eb4575ab9efbee323`, already proves the
Gaussian-mixture weighted Fisher estimate in BPF23. Both sources were
read completely. Those mechanisms are inherited. The new remainder
argument here applies them to the third-derivative divergence in GSP5;
the explicit same-covariance quotient in GSP7 supplies exactly its
needed weighted L2 estimate. GSP does not claim a new general Gaussian
Fisher inequality or a new generic square-domination method.

The independent v1 audit is
`../audits/joint_current_audit_gaussian_small_mark_power_remainder.md`,
blob `01056ac67d5b66551148c054f3e310df07190ad6`; its target was
`b9d3eedd8703be1924558414cca6cd0a571dff5f`, preserved in `../versions/`.
The optional arithmetic check is
`../code/alternative_gaussian_scale_potential_probe.py`, with results
in `../results/alternative_gaussian_scale_potential_probe.json`. It
checks the two exact covariance factors and illustrates linear growth
of the finite-shell potential integral. It is not a path simulation.

SMR, `research/2026-10-30-second-window/
flux_small_mark_matrix_entropy_reduction.md`, blob
`7ff14ed2226a827b81cd874b761d5b66d2e3f97a`, was read completely.
It supplies the finite-matrix idea with a rational observation and
an explicit Stein transport remainder. GSP's same-prior Gaussian
quotient, Fisher bound, p-1 remainder, weighted covariance, and static
moving-matrix countertest are derived here.

The complete HPR reconstruction at
`research/2026-10-30-second-window/
age_hao_zhang_primary_rectangle_reconstruction.md`, blob
`21d444640e21f14562faea66169944a3793e6160`, was read. The primary
Hao--Zhang paper <https://arxiv.org/html/2609.15534v1> was also opened.
Its local proof keeps one physical coefficient fixed while varying a
Gaussian covariance; GSP21 addresses precisely the additional nonlocal
matrix dependence. The local theorem itself is not questioned.

GTO, blob `292a7918331e7506a0f2acca2da6bcd88c4a6a4c`, and GMN,
blob `7d4f0886f55050690972ddd86fe6b80ca4a895ea`, were read in full
to retain the earlier covariance-sign and score obstructions.

The useful positive output is GSP10, valid on one Gaussian observation,
and its exact projected version GSP23. A future spatial proof must pay
the changing cutoff matrix, the full tail current, and the projected
latent transport together. Neither a p-1 factor alone nor the absence
of a physical Stein commutator supplies that payment.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
