# Coherent Gaussian moment matrices and the correctly signed rank rectangle

Date: 2026-10-30. Author: `/root/clock_replica_regularization`.
Status: full-row Gaussian matrix reaction, coherent current/scale
identities, entropy production and a joint-blur cone estimate. The
ordered zero-base-heat trace is not closed. The sign of the heat
characteristic is displayed explicitly.

The matrix algebra uses RPA and CTR in this directory. This note uses
a spatial torus for the global integrations; an actual whole-space
kinetic path can be projected to a torus, retaining its own predictable
row. No Markovization or global velocity moment is needed for that
projection. A spatially singular base occupation remains singular
under periodization, since a countable union of translated null
carriers is null. Any application to its singular fibers must use PSH
for the projected actual law.

## CGR1. A Gaussian matrix has an isotropic positive gain

Set `D=d+1`, let g be the standard d-dimensional Gaussian density,
and define

    psi(z)=(1,z)g(z)^(1/2),
    Q(z)=psi(z)psi(z)^T,
    w(z)=(1+|z|)^(-d-sigma).

For every frozen increment-even stable-comparable row there are
structural constants C_0,c_1,C_1>0 such that

    c_1 w(z)I_D<=LQ(z)+C_0Q(z)<=C_1 w(z)I_D.            (CGR1)

Here the upper inequality is Loewner order. To prove the lower bound
on a fixed compact z region, apply the carré-du-champ identity to
`h_c=c.psi`. The covariance of psi(y) under Lebesgue measure on a
fixed ball is strictly positive definite: no nonzero linear
combination `(c_0+c_v.y)exp(-|y|^2/4)` is constant on an open ball.
The lower kernel bound on the corresponding bounded receiving set
therefore gives `Gamma h_c>=c|c|^2`, uniformly on that compact region.
The bounded C2 norm gives `|Lh_c|<=C|c|`. Young's inequality in
`L(h_c^2)=2h_cLh_c+Gamma h_c` supplies the needed constant C_0.

For large |z|, split the generator at jump size one. The small-jump
part of LQ has norm bounded by a polynomial in |z| times
`exp(-(|z|-1)^2/2)`. In the large-jump gain retain a fixed receiving
ball around the origin. Its integrated matrix Q is positive definite,
and the stable kernel there is bounded below by c w(z). Both the
large-jump loss Q(z) and the small-jump error are exponentially small,
so they are absorbed for sufficiently large |z|.

For the upper bound, the compact region is immediate. At large |z|,
split the large-jump receiving integral into |y|<=|z|/2 and its
complement. The first part is at most C w(z) integral Q(y)dy;
the second is exponentially small because the jump norm is greater
than one. This proves `||LQ||<=Cw` and completes CGR1.

The same weight controls every Gaussian polynomial needed below:

    g(z)<=C w(z),
    sum_i z_i^2 Q(z)<=C w(z)I_D,
    integral w(z)dz<infinity.                            (CGR2)

All constants in these statements are independent of the frozen
row. No source--receiver symmetry or coefficient derivative is used.

## CGR2. One actual law, raw features, and exact current

Let mu_t be an actual conservative kinetic probability law on the
spatial torus times velocity space, with its bounded-test forward
identity and an admissible predictable row. Let H_epsilon be periodic
spatial heat with generator Delta, and let

    g_r(a-v)=r^(-d)g((a-v)/r).

Define the RAW moment matrix

    M_(r,epsilon)(t,y,a)
       =integral (1,v)(1,v)^T
               H_epsilon(y-x)g_r(a-v)mu_t(dx,dv),
    m=(M_(r,epsilon))_00.

At each fixed r,a these are bounded smooth velocity tests. Gaussian
decay pays the polynomial raw features even without a velocity moment.
The physical current is exactly

    F_i=a_i M+r^2 partial_(a_i)M.                        (CGR3)

Thus

    partial_t M+a.grad_y M
                 +r^2 sum_i partial_(y_i)partial_(a_i)M=S,
    partial_r M=r Delta_a M,
    partial_epsilon M=Delta_y M.                         (CGR4)

The source S is the actual velocity generator applied to the raw
matrix test, followed by spatial heat. The scale derivative in CGR4
acts on ONE fixed raw feature measure; it does not replace a
scale-dependent coefficient label by a fixed one.

At fixed a,r let

    A_(a,r)=[[1,0],[a,rI_d]],
    M=A_(a,r) N A_(a,r)^T.

Then N is the Gaussian-weighted moment matrix of `(1,(v-a)/r)` and
N_00=m. The rescaled source has the exact form

    S=A_(a,r) r^(-sigma)(B-C_0N) A_(a,r)^T,
    c_1 b I_D<=B<=C_1 b I_D,                            (CGR5)

where

    b=integral H_epsilon(y-x)r^(-d)
                                 w((v-a)/r)mu_t(dx,dv).

Moreover `b>=c m` and `integral b dy da=integral w`, uniformly in
r,epsilon and physical time.

## CGR3. A finite center-integrated rank entropy

Choose `0<alpha<=1/(2D)` and use the concave homogeneous function

    f_alpha(M)=m^(1-D alpha)det(M)^alpha.

This differs from RPA's trace normalization: the linear normalizer
is the raw mass entry m=M_00, which is invariant under the velocity
translation congruence A_(a,r). In particular

    f_alpha(M)=r^(2d alpha) f_alpha(N).

Set

    E_alpha(r,epsilon,t)=r^(-2d alpha)integral f_alpha(M)dy da,
    R_alpha(r,epsilon,t)=1-E_alpha(r,epsilon,t).           (CGR6)

Then

    0<=E_alpha<=1,             0<=R_alpha<=1.             (CGR7)

To check this without any phase density or velocity moment, fix a
base fiber, draw V from its conditional law, and observe
`A=V+rG` with G standard Gaussian. Its posterior covariance gives

    f_alpha(N)=m det Cov((V-a)/r | A=a)^alpha.

AM--GM, Jensen with d alpha<=1, and the elementary conditional
variance inequality give

    integral m det Cov((V-a)/r | a)^alpha da
       <=mass_of_fiber [
             E tr Cov((V-A)/r | A)/d]^(d alpha)
       <=mass_of_fiber,

since `(V-A)/r=-G` has second moment d. Integrate the base fiber to
obtain CGR7.

For a raw base fiber, this center-integrated entropy detects exactly
affine-hyperplane confinement. Positive Gaussian weighting preserves
the affine span of its velocity law. Therefore, after first removing
base heat at fixed alpha,r, and then decreasing alpha, R_alpha tends
to the mass of base fibers whose velocity law lies in an affine
hyperplane. The same conditional-polar argument as RPA8 pays the
fixed-alpha heat limit. Center integration is justified by the bound
above, or by using one fixed larger exponent to dominate all smaller
alpha. In particular raw singular-base mass supplies a lower bound
for R_alpha(r,0,t), independently of r and alpha, once PSH applies.

For clarity, center tails in the fixed-alpha heat limit require no
raw velocity moment. On |a|>L, the same posterior-covariance estimate
and Hölder give

    integral_(|a|>L) f_alpha(N)dy da
       <=P(|V+rG|>L)^(1-d alpha).

The right side tends to zero uniformly in spatial heat, since that
heat does not change the global velocity marginal. On compact center
sets the raw feature trace is integrable because Gaussian decay pays
its polynomial factor. This supplies the uniform center truncation
needed for the fixed-alpha heat limit. For the subsequent alpha
limit use `m z^alpha<=m+m z^alpha_0` with one fixed
`alpha_0<1/d` and the same posterior estimate.

## CGR4. Exact scale dissipation and the physical transport term

Write `B_f=-D^2f_alpha`, a positive quadratic form. Define

    D_epsilon=r^(-2d alpha)
                  integral sum_i B_f(M)[partial_(y_i)M]^2,
    A_r=r^(2-2d alpha)
                  integral sum_i B_f(M)[partial_(a_i)M]^2.

The notation `B_f(M)[H]^2` means `B_f(M)[H,H]`. Common Gaussian
heat and CGR4 give the exact identities

    D_epsilon=-partial_epsilon R_alpha>=0,
    A_r=2d alpha E_alpha-r partial_r R_alpha>=0.          (CGR8)

The physical current has no unspecified remainder. Its entropy
contribution is the signed mixed matrix Hessian

    r^(2-2d alpha) integral sum_i
                    B_f(M)[partial_(y_i)M,partial_(a_i)M].

Consequently its absolute value is at most

    r sqrt(D_epsilon A_r).                             (CGR9)

The periodic y transport with constant velocity a cancels for each
a before center integration. This avoids introducing an unneeded
global |a| or |v| moment.

These identities are first read on compact positive parameter
rectangles, after time mollification and ordinary finite integration
cutoffs. Concavity and homogeneity provide a direct global
justification: Gaussian convolution increases the finite integral
of f_alpha, whose bound is CGR7 after normalization. Its heat
dissipation identities follow by monotone convex-entropy
regularization. The integrals of D_epsilon in epsilon and of A_r
in dr/r are finite on such rectangles by CGR7--8. Cauchy--Schwarz
then pays the mixed term there. Removing the cutoffs retains the
nonnegative source production by Fatou. Physical time endpoints are
chosen as Lebesgue trace times. None of these steps requires a
zero-heat/zero-r diagonal or an absolutely continuous original law.

Positive definiteness on these interior rectangles can be obtained
from the actual endpoint bounds, without adding an uncontrolled
raw-trace temperature. OBC's velocity slab estimate implies that the
unconditional velocity law at every positive physical time is not
carried by any affine hyperplane. Both periodic spatial heat and the
velocity Gaussian are strictly positive. If M_(r,epsilon)(t,y,a)
had a nonzero kernel vector, its nonnegative defining integral would
force the entire unconditional velocity law onto the associated
affine hyperplane, a contradiction. Thus M is positive definite at
positive time, r and epsilon. Time mollification preserves this
property. Work first with positive interior physical endpoints and
only then take any required endpoint limit.

## CGR5. Source coercivity in this mass normalization

At a positive matrix N let

    P=N/m,       P_00=1,
    z=det(P)^alpha=f_alpha(N)/m,
    S_P=tr(P^(-1)).

For `Phi(N)=m-f_alpha(N)`, the source derivative is exactly

    D Phi(N)[B]
       =[1-(1-D alpha)z]B_00
                                  -alpha m z tr(N^(-1)B).
                                                               (CGR10)

Although Phi may have either sign at an individual center, its
center integral R_alpha is nonnegative. Uniformly for
`c_1bI<=B<=C_1bI`,

    D Phi[B]<=C alpha b-c alpha b z S_P.                 (CGR11)

To verify this, first consider z<=1. Put L=-log det P>=0. Since
P_00=1, its largest eigenvalue is at least one. AM--GM on the other
d eigenvalues gives

    S_P>=d exp(L/d),
    zS_P>=d exp[(1/d-alpha)L].

For alpha<=1/(2D), this exponential absorbs the positive
`alpha(L+D)` term in CGR10 outside a bounded L interval; the bounded
interval costs only C alpha b. If 1<=z<=2, the positive coefficient
in CGR10 is at most 2D alpha. If z>=2, that coefficient is
nonpositive because D alpha<=1/2. These cases prove CGR11.

The same argument and `S_P>=1` imply

    alpha z S_P>=c[(1-z)_++alpha].                       (CGR12)

Define the nonnegative source production

    P_alpha=alpha integral b z S_P dy da.

Since b>=c m and the positive part of the center defect dominates
its signed center integral, CGR12 gives

    P_alpha>=c R_alpha+c alpha.                         (CGR13)

The scalar loss in CGR5 contributes the favorable term
`-C_0 r^(-sigma)R_alpha`. Combining source, exact current and CGR13
therefore proves, with structural c,C>0,

    partial_t R_alpha+c r^(-sigma)R_alpha
       <=C alpha r^(-sigma)+r sqrt(D_epsilon A_r).        (CGR14)

One may instead retain a positive multiple of
`r^(-sigma)P_alpha` on the left. This is an actual full-row entropy
inequality on one coherent Gaussian family.

## CGR6. The positive source also pays backward velocity heat

In normalized features put

    J_i=integral z_i Q(z) against the same heated law,
    K_i=integral z_i^2 Q(z) against that law.

The matrix Cauchy--Schwarz inequality gives
`J_i N^(-1)J_i<=K_i`, and CGR2 gives `sum_i K_i<=CbI`.
For q_i=(J_i)_00/m, the exact RPA Hessian calculation applies with
the mass normalizer m in place of trace:

    B_f(N)[J_i,J_i]
       =alpha f_alpha(N)[tr(K_(0,i)^2)
                                  -alpha(tr K_(0,i))^2],
    K_(0,i)=N^(-1/2)(J_i-q_iN)N^(-1/2).

Using `q_i^2<= (K_i)_00/m` and `tr N^(-1)>=1/m` proves

    sum_i B_f(N)[J_i,J_i]
                              <=C alpha b f_alpha(N)tr N^(-1).

The raw identity `partial_(a_i)M=r^(-1)A_(a,r)J_i A_(a,r)^T`
and congruence covariance of f_alpha consequently give

    A_r<=C P_alpha.                                    (CGR15)

Thus a decreasing velocity scale with
`|r'(t)|<=c r^(1-sigma)` can be paid by part of the actual positive
source. This is a genuine backward-velocity-heat allowance. It does
not by itself supply a backward spatial-heat allowance for CGR9.

## CGR7. Correctly signed characteristics and the joint-blur cone

Fix a physical interval I=(t_0,t_1) and write

    U(r,epsilon)=integral_I R_alpha(r,epsilon,t)dt,
    Ebar=|I|-U,
    Dbar=-U_epsilon,
    Abar=2d alpha Ebar-rU_r.

Time integration of CGR14, the endpoint bound CGR7, and
Cauchy--Schwarz give

    cU<=C alpha |I|+r^sigma
                           +r^(1+sigma)sqrt(Dbar Abar). (CGR16)

For any delta>0, Young's inequality yields

    delta r U_r+(1/(4delta))r^(2+2sigma)U_epsilon+cU
                <=(C+2d delta)alpha |I|+r^sigma.         (CGR17)

The sign before U_epsilon is PLUS. Indeed Dbar=-U_epsilon, and
the negative term on Young's right side changes sign when moved
to the left. An opposite sign would incorrectly create the missing
ordered trace estimate.

Put p=2+2sigma. The characteristic reaching (r_0,epsilon_0) is

    epsilon(r)=epsilon_0+(r^p-r_0^p)/(4delta^2 p).

It stays in nonnegative heat down to r=0 only when

    epsilon_0>=r_0^p/(4delta^2 p).                      (CGR18)

Multiplication by r^(c/delta) removes the bounded lower-r face and
gives the valid cone estimate

    U(r_0,epsilon_0)
       <=[(C+2d delta)/c]alpha |I|
                              +r_0^sigma/(c+delta sigma),

subject to CGR18. At a fixed r_0 this is not uniform as
epsilon_0 decreases to zero. Choosing delta to accommodate smaller
heat increases the coefficient of alpha.

## CGR8. What logarithmic scale averaging does prove

On a fixed cone `epsilon=kappa r^p`, differentiation of U along the
cone and CGR8 give the exact identity

    Abar+p epsilon Dbar
       =2d alpha Ebar-d/d(log r) U(r,kappa r^p).         (CGR19)

Both terms on the left are nonnegative. Integrating dr/r over
`r_min<r<r_max` gives an upper bound
`2d alpha |I|log(r_max/r_min)+|I|`. Thus their logarithmic Cesaro
mean is O(alpha). On the same cone, CGR9 is bounded by a structural
multiple (depending on kappa) of `Abar+epsilon Dbar`; retaining
P_alpha in the physical inequality therefore gives an O(alpha)
logarithmic Cesaro bound for the source production there as well.

These are genuine coherent-family estimates, using the stable lower
bound and the exact current. They concern the joint cone. They do
not control the heat integral from epsilon=0 up to that cone.
A singular raw rank layer can remain below every fixed cone
amplitude. The scalar boundary-layer diagnostic being recorded by
the pressure agent shows that CGR8 and CGR14 alone permit that
possibility, even coherently in alpha.

The remaining task is to exploit additional Gaussian matrix
compatibility or the signed full-covariance evolution to control the
ordered raw-base trace. No unrestricted Holder theorem, spatial
absolute continuity theorem, or admissible counterexample follows
from the cone estimate alone.
