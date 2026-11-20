# The native clock-coherence operator is symmetric in the stable mark measure

Date: 20 November 2026. Author: `/root`.
Identifier: **NWR34**.
Status: exact full-row divergence identity, positive resolvent comparison,
and an integrable fractional-weight transfer for the frozen scalar
variance. Independent reconstruction requested. Actual moving posterior
tests are not transferred by this note.

## 1. Exact input and notation

The author read the complete GTC source
`research/2026-10-30-second-window/root_all_dimensional_gaussian_tilt_clock.md`,
blob **86fa7af3b306a4043b5df81885b1d35ffba045de**, and the complete FRC34,
`challenge_full_row_clock_intrinsic_coherence.md`, blob
**68700b114eb28019397005f0ab07a44b64f1de3d**. Keep their ONE frozen
full even row k with lambda<=k<=Lambda, a=sigma/2 in (0,1), and the
actual common-Gaussian subtraction of fixed weight c>0.

Write theta for transported Gaussian variance, Q for the exogenous
stable mark, m(theta)=int k gamma_theta, and

    B(theta)=a theta^a int_theta^infinity m(r)r^(-1-a)dr,
    B(theta)=(theta/Q)^a,
    u=log theta, z=log Q,
    g(u)=log(B(e^u)/lambda), r(u)=m(e^u)/B(e^u),
    j(u)=(1-c)tr[J_(R,0)(Q)-I].                     (NWR1)

Here lambda<=m,B<=Lambda, dz/du=r, and g'=a(1-r).
All these scale derivatives are classical and hold with the entire
measurable physical row fixed. In particular r and its first scale
derivative are bounded by structural constants, because differentiating
Gaussian averages of bounded k gives uniformly bounded logarithmic
scale derivatives. There is no spatial or velocity derivative of k.

FRC gives the exact equation

    -A(u)g''+2g'+V(g)=j,
    A=2/(a r), V(g)=cd[1-exp(-g/a)].                (NWR2)

The strict positive lower bound

    V(g)>=mu g, mu=(cd/a)(lambda/Lambda)^(1/a)>0    (NWR3)

holds on 0<=g<=log(Lambda/lambda).

## 2. The correct invariant measure removes the symmetric-kernel loss

Define w(u)=m(e^u)exp(-a u). Direct differentiation of B gives

    (A w)'=(2B exp(-a u)/a)'=-2m exp(-a u)=-2w.    (NWR4)

Consequently the differential part of NWR2 is EXACTLY

    L0 g=-w^(-1)(A w g')'.                         (NWR5)

There is no unestimated derivative of the diffusion coefficient in this
identity. Moreover

    w(u)du=Q^(-a) dz,

which is the original stable measure nu_a(dQ)/c_a. After changing to z,

    L0 F=-exp(a z) partial_z[D(z)exp(-a z)partial_z F],
    D(z)=2r(u(z))/a,
    D_min=2lambda/(a Lambda), D_max=2Lambda/(a lambda). (NWR6)

Thus the native scale operator is symmetric and nonnegative on the
EXACT original stable mark measure, not on ordinary logarithmic
Lebesgue measure. This is why an unweighted symmetric exponential
kernel estimate with exponent less than a can lose a real orientation
that the native operator retains.

For a fully explicit construction let P_t be the diffusion semigroup
on the whole z line with generator

    G= -L0=D partial_zz+(D'-aD)partial_z.            (NWR7)

The coefficients are smooth, uniformly elliptic, and bounded together
with this drift; localization and the bounded drift/diffusion bounds
exclude finite-time explosion. Its divergence form gives symmetry in
rho(dz)=exp(-a z)dz. Equivalently, close the quadratic form
`int D|F'|^2 d rho` initially on compactly supported smooth functions.
Integration by parts identifies the same local generator. Its positive
semigroup is a contraction on L1(rho) and Linfinity, hence on every
Lp(rho), 1<=p<=infinity. These statements also follow by finite-interval
Dirichlet exhaustion, where they are elementary from the energy identity
and positivity, and passage through the nonexplosion localization.

Let

    R_mu F=int_0^infinity exp(-mu t)P_t F dt.        (NWR8)

It is positive, symmetric in rho, has R_mu 1=1/mu, and satisfies
`||R_mu F||_Lp(rho)<=mu^(-1)||F||_Lp(rho)`.

Since `(L0+mu)g<=j_+`, bounded-function Dynkin on successively larger
intervals, or direct semigroup integration, gives

    g<=R_mu j_+.                                  (NWR9)

Indeed `g<=exp(-mu T)P_T g+int_0^T exp(-mu t)P_t j_+ dt`;
the first term vanishes as T tends to infinity. This uses the bounded
native g and does not assume g is integrable in the infinite measure.

Set a0(Q)=theta(Q)/Q and c_-=lambda^(1/a). The bounded exponential map
from g to a0, Cauchy--Schwarz for the positive kernel R_mu, and
`j_+^2<=(1-c)^2 d ||J_(R,0)-I||_F^2` prove

    |a0(Q)-c_-|^2
       <=C R_mu[||J_(R,0)-I||_F^2](Q).             (NWR10)

C is structural and includes the factor 1/mu from Cauchy--Schwarz.
The resolvent depends on the SAME frozen row k. It is not an independent
universal mark convolution.

For example, integrating NWR10 against nu_a gives an honest extended
nonnegative all-scale inequality. It is useful only when its right side
is finite; a nonconstant scalar full row can make both unweighted
integrals infinite. The following weight statement is the finite version
needed by an observer clock.

## 3. An integrable fractional weight for the physical mirror scale

Fix c0>0 and put psi(Q)=Q/(Q+c0). There exists a structural exponent

    a<gamma<1                                           (NWR11)

such that, uniformly over every permitted full row and every c0>0,

    R_mu psi(Q)<=C [Q/(Q+c0)]^gamma.                (NWR12)

Here is a direct barrier proof which does not discard the native
asymmetry. Define the positive harmonic scale function

    h(z)=int_(-infinity)^z exp(a y)/D(y)dy.

Then G h=0 exactly, and

    exp(a z)/(a D_max)<=h(z)<=exp(a z)/(a D_min),
    0<h'/h<=a D_max/D_min.                         (NWR13)

Choose delta>0 so small that

    gamma=a(1+delta)<1,
    delta(1+delta) a^2 D_max^3/D_min^2<=mu/2.       (NWR14)

This is possible for every fixed a in (0,1) and fixed ellipticity
constants. With z0=log c0 put

    phi(z)=[h(z)/h(z0)]^(1+delta),
    eta(z)=phi(z)/(1+phi(z)).                       (NWR15)

The chain rule and Gh=0 imply

    G phi=delta(1+delta)D(h'/h)^2 phi<=mu phi/2.

The map x/(1+x) is increasing and concave. Hence

    G eta<=mu eta/2,
    (L0+mu)eta>=mu eta/2.                           (NWR16)

By NWR13, eta is structurally comparable to
`(Q/c0)^gamma/[1+(Q/c0)^gamma]`, and therefore also to
`[Q/(Q+c0)]^gamma`. Since gamma<1, psi<=C eta everywhere. Applying
positive resolvent comparison to NWR16 proves NWR12. Equivalently,
Dynkin applied to bounded eta gives `R_mu eta<=2eta/mu`.

Combining symmetry of R_mu with NWR10--12 yields the finite native
weighted coherence estimate

    int_0^infinity [Q/(Q+c0)] |a0(Q)-c_-|^2 nu_a(dQ)
       <=C int_0^infinity [Q/(Q+c0)]^gamma
                              ||J_(R,0)(Q)-I||_F^2 nu_a(dQ).
                                                               (NWR17)

Both sides are finite at a fixed c0 because the row covariance is
uniformly bounded and gamma>a. More precisely

    int_0^infinity [Q/(Q+c0)]^gamma nu_a(dQ)
       =c_a c0^(-a) Beta(gamma-a,a).                (NWR18)

Thus the weaker fractional mark weight is integrable in exactly the
original stable measure. It cannot be replaced silently by the smaller
linear weight psi; NWR17 retains gamma on its right side.

The proof also gives the exact identity of carriers for arbitrary
nonnegative Q-dependent weights W:

    int W |a0-c_-|^2 dnu
       <=C int (R_mu W) ||J_(R,0)-I||^2 dnu,        (NWR19)

as an extended nonnegative inequality. Estimating R_mu W for an actual
posterior profile is a separate problem. NWR12 only estimates the scalar
mirror weight psi.

## 4. Source compatibility and the exact limitation

NWR17 can be integrated against any nonnegative incoming-history factor
that is independent of Q, because every rowwise estimate uses its own
native row k and the constants are uniform. In particular the current
source parent, its original incoming heights, and a fixed output test
through the base observer may be retained if they truly do not depend
on the inserted mark size. This is not permission to freeze a moving
operational posterior test.

The fractional mark factor in NWR17 has values in [0,1]. In the new
endpoint-balanced intrinsic-potential construction it can replace the
linear mark factor Q/(Q+c0): its ordinary base integral is NWR18, while
the same-base physical-action comparison has bounded multiplicity since
the mark factor is at most one and the mark-rescaling ratios are bounded.
That observation concerns its scalar clock cost, not the still-unproved
transfer of an initial row covariance to the actual tested bridge source.

Two genuine obligations remain before NWR17 can pay the rectangle's
scalar coefficient remainder. First, initial J_(R,0) must be related to
the interior intrinsic energy with the native height and the moving
output first variation kept. Second, a Q-dependent operational density
or test in the signed matrix covariance must be transferred through the
row-specific resolvent; its derivatives and receiving heights may not
be erased. This note closes the crude scalar stable-weight obstruction
in FRC16, not those two mathematical source interfaces and not the
unrestricted Holder theorem.
