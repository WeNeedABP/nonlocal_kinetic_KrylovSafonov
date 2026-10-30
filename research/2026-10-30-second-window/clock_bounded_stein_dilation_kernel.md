# A bounded positive Stein kernel for every even bounded Gaussian tilt

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: explicit all-dimensional kernel construction and exact dilation
identities, independently checked algebraically by `/root` and
`/root/bridge_intrinsic_energy`. Actual martingale realization and measurable
attachment are supplied separately; a forward density identity alone is
not used as a substitute for that construction.

This supplies a new bridge option for the same GTC endpoint laws. Its
coefficient-density divergence has an EXACT universal incoming-velocity
score, with no UFS remainder. The physical endpoint law and original
kinetic path are unchanged when the separately realized bridge is attached.

## SDK1. Parameters and a positive Gaussian component

Let g be the standard centered Gaussian density on R^d. Suppose

    p(z)=f(z)g(z),
    0<a<=f<=b<infinity,
    f(-z)=f(z), integral f g=1.

Necessarily a<=1<=b. The GTC normalized endpoint tilts satisfy such bounds
with structural a,b. In particular p is centered and has all moments.
Set

    epsilon=a/2,
    r=(p-epsilon g)/(1-epsilon),
    K=(b-epsilon)/(1-epsilon).

Then r is an even centered probability density, `0<=r<=K g`, and

    p=epsilon g+(1-epsilon)r.                             (SDK1)

The Gaussian component is retained to supply a uniform positive matrix
lower bound. A secant construction applied to p alone would not supply
that bound uniformly in the tails.

## SDK2. The positive secant matrix of a centered density

For any centered density r with finite second moment, define

    M_r(z)=(1/2) integral_0^1 integral_(R^d)
        D D^T r(z+(1-t)D)r(z-tD) dD dt.                   (SDK2)

The matrix is positive semidefinite. It is integrable in trace because

    integral tr M_r(z)dz=(1/2)E|Y-Y'|^2=E|Y|^2,

where Y,Y' are independent with density r. The linear change of variables
`z=(1-t)Y'+tY`, `D=Y-Y'` has Jacobian of absolute value one.

For every compact smooth scalar test phi, centeredness and independence give

    E[Y phi(Y)]
       =(1/2)E[(Y-Y')(phi(Y)-phi(Y'))]
       =(1/2) integral_0^1 E[D D^T grad phi(Y'+tD)]dt
       =integral M_r(z) grad phi(z)dz.                    (SDK3)

This is a VECTOR identity. Thus, distributionally,

    div M_r=-z r(z).                                     (SDK4)

If r is even, then M_r is even. No regularity or logarithmic concavity
of r was used.

## SDK3. A pointwise Gaussian upper bound for the secant matrix

Since `r<=K g`, the nonnegative matrix integrand gives

    M_r(z)<=K^2 M_g(z)                                   (SDK5)

in Loewner order. The Gaussian matrix can be calculated explicitly. For
independent standard Gaussian Y,Y', put

    v_t=t^2+(1-t)^2 in [1/2,1].

The conditional law of D=Y-Y' given Z_t=Y'+tD=z has mean
`(2t-1)z/v_t` and covariance `I/v_t`. Therefore

    M_g(z)=(1/2) integral_0^1 g_(v_t I)(z)
        [v_t^(-1)I+(2t-1)^2 v_t^(-2) z z^T]dt.           (SDK6)

Now

    g_(v_t I)(z)/g(z)
       <=2^(d/2) exp[-t(1-t)|z|^2],
    |z|^2 integral_0^1 exp[-t(1-t)|z|^2]dt<=4.             (SDK7)

For the second inequality, use symmetry around 1/2 and
`t(1-t)>=t/2` on `[0,1/2]`; at z=0 it is immediate. Since
`v_t^(-1)<=2` and `(2t-1)^2v_t^(-2)<=4`, SDK6--7 imply

    0<=M_g(z)<=C_d g(z) I,
    C_d=9*2^(d/2)                                       (SDK8)

as one admissible explicit constant. In particular SDK5 is a pointwise
bound even when r has no derivatives.

The tangential part of M_g/g can decay in the tails, so SDK8 alone is
not a uniform lower ellipticity assertion. The Gaussian component from
SDK1 is what repairs that issue.

## SDK4. The uniformly positive Stein kernel

Define

    M=epsilon g I+(1-epsilon)M_r,
    tau(z)=M(z)/p(z).                                    (SDK9)

The matrix is symmetric and even. SDK4 and the elementary Gaussian identity
`div(g I)=-z g` give

    div(tau p)=-z p.                                    (SDK10)

Moreover, pointwise up to a harmless choice of representatives,

    ell I<=tau<=L I,
    ell=epsilon/b>0,
    L=[epsilon+(1-epsilon)K^2 C_d]/a<infinity.             (SDK11)

These constants depend only on d,a,b. The lower bound uses
`M>=epsilon g I` and `p<=b g`; the upper bound uses SDK5--8 and
`p>=a g`. Thus this is an all-dimensional uniformly positive Stein
kernel, not only a covariance identity or a scalar one-dimensional
construction. The roughness of f does not enter its constants.

The usual integrated Stein identity follows from SDK10:

    integral z phi(z)p(z)dz=integral tau(z)grad phi(z)p(z)dz.

The matrix mean consequently equals the covariance of p, as can be seen
by cutoffs of the linear test functions. Both sides are finite by SDK11
and the Gaussian comparison.

## SDK5. Exact dilation densities and their forward equation

For u>0 set

    p_u(y)=u^(-d/2)p(y/sqrt(u)),
    A_u(y)=tau(y/sqrt(u)).

Scaling SDK10 gives the exact distributional identity

    div_y(A_u p_u)=-y p_u/u.                             (SDK12)

The dilation derivative is

    partial_u p_u=-(1/(2u))div_y(y p_u)
                 =(1/2)div_y^2(A_u p_u).                 (SDK13)

The initial measure is delta_0 as u decreases to zero. For clarity,
SDK13 can also be checked against a smooth compact test: differentiate
`E phi(sqrt(u)Y)` and apply SDK10 to its first derivatives. This
argument uses no derivatives of the measurable density p.

Thus p_u is a probability solution of a uniformly elliptic drift-free
forward equation, with exactly the desired endpoint p_1=p. Existence of
an actual continuous martingale with these marginals, and a suitable
measurable kernel of such laws, are separate obligations; the companion
realization argument addresses them using stationary reversible OU laws.

## SDK6. Stability under regularization and parameter coding

A convenient parameter space is the closed subset of the Polish space
`L1(g dz)` consisting of the even normalized functions f with
`a<=f<=b`. Representatives can be chosen jointly Borel by taking the
limsup of OU smoothings and clipping to `[a,b]`; this changes no density.
The secant formula is then a jointly Borel matrix kernel.

Let `f_n=P_(epsilon_n)^OU f`, epsilon_n decreasing to zero. OU smoothing
preserves the bounds, normalization and evenness, and gives smooth f_n.
It converges to f in L1(g) and almost everywhere. Form p_n,r_n,M_n,tau_n
by the SAME formulas SDK1--9, with the same epsilon=a/2 and constants.
Then

    M_n -> M in L1(dz),
    tau_n -> tau in L1(g dz).                            (SDK14)

For the first statement use SDK2, the bound by the Gaussian product,
and the integrability of `|Y-Y'|^2` under that product. Dominated
convergence applies to the complete `(t,Y,Y')` integral. The resulting
matrix L1 difference is bounded by that integral's trace estimate.
For the second statement, use `p_n,p>=a g`, `M_n,M<=C g I`, and
`p_n-p=(f_n-f)g` in the quotient formula SDK9. These observations also
prove SDK14 after integration over ANY fixed finite distribution of
parameters f, by dominated convergence.

For fixed n, tau_n is smooth and uniformly positive. On each spatial
compact its derivatives are bounded uniformly over f in this parameter
class: OU smoothing gives the corresponding derivative bounds for f_n,
and differentiation of SDK2 is justified by Gaussian polynomial bounds.
The same formulas show measurable dependence of these smooth coefficients
on the L1(g) parameter. These are the inputs needed by the joint-parameter
stationary-diffusion compactness construction.

## SDK7. Actual clock scaling and the zero-remainder incoming current

Assume the companion construction has supplied the martingale Y_u with
marginal p_u and projected covariance A_u from SDK5. At an actual GTC
clock atom q, retain its ORIGINAL transported Gaussian variance Q and
its normalized endpoint tilt p. Set

    V_u=v_pre+sqrt(Q)Y_u,
    C_u(v)=(Q/q)tau((v-v_pre)/sqrt(Q u)).

The covariance per bridge fraction is q C_u; C_u is the covariance per
unit operational time. Its structural bounds follow from SDK11 and
GTC's comparison of Q with q. If p_(Q,u) is the increment density,
SDK12 gives

    div_v(C_u p_(Q,u))
            =-(v-v_pre)p_(Q,u)/(q u).                    (SDK15)

There is NO residual error term. After arbitrary mixtures of actual
frozen pre-jump variables at a fixed position, the identity remains

    div_v(Cbar rho)=-(v rho-Pi_pre)/(q u),                 (SDK16)

with the displacement current interpreted as one globally integrable
object when the original velocity lacks a first moment. A subsequent
full Gaussian phase observation gives exactly UFS9--13 with E_S=0.
The endpoint law, the posterior incoming velocity, and the signed mixed
spatial derivative are all retained.

This removes the non-Gaussian within-bridge error from that formulation;
it does not remove the incoming-velocity current or supply a spatial
trace. The chronological and terminal-start obligations in WCE still
apply if an additional current-clock weight is introduced.

## SDK8. A useful reverse regression when the realization is reversible

The stationary OU realization has generator

    L=(1/(2p))div(M grad)
      =(1/2)tau:D^2-(1/2)z.grad.

Its coordinate process has conditional mean `e^(-(t-s)/2) Z_s` for
future times t>s. Stationarity and reversibility give the same relation
backwards. Under `Y_u=sqrt(u)Z_(log u)`, this implies

    E[Y_v | Y_u]=(v/u)Y_u,       0<v<u,
    E[Y_u | Y_1]=u Y_1.                                  (SDK17)

The forward martingale relation is `E[Y_u|past at v]=Y_v`. Thus a bridge
conditioned on its original actual endpoint has linear mean interpolation
between zero and that endpoint. This is an additional exact property of
the dilation construction; it does not assert Gaussian conditional laws.
Its use across distinct physical clock atoms would still require their
actual incoming and outgoing histories to be retained.
