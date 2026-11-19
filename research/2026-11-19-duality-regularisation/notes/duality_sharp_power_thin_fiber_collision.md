# Small-power collision coercivity for every prior in a thin oblique fiber

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: auxiliary localized coercivity theorem with reconstructed proof;
independent audit requested. It extends the point-prior diagnostic to
arbitrary finite priors in one declared tube, and allows arbitrary
source-dependent original even rows. It is not a general-prior or
physical-time entropy theorem.

Inputs: the Bessel/Gaussian notation and sharp small-ball normalization
in `duality_sharp_power_point_prior_collision_test.md`, frozen blob
`67cec2e7f8a88c7f4d733191304df49202d98bbf`. The kernel estimates used
below are restated, and their elementary mixture proof is given there.
The exact common-source first variation is the one in
`root_bessel_reciprocal_source_bound.md`, blob
`16b355f6f9e7ebe0b444a5687b4eab15ff7aa25c`.

## 1. Statement

Fix `d>=1`, `0<sigma<2`, `b=1-sigma/2`, `m>0`, `p>=1`, and `L<infinity`.
Use

    Q_p(h)=[[2h^(p+2)I,-h^(p+1)I],[-h^(p+1)I,h^p I]],
    epsilon=h^(p/2)/sqrt(2),           m epsilon^2<=1,
    ell_h(x,v)=v+x/(2h).

Let `mu` be a finite nonzero nonnegative measure, of mass `M`, supported
in the tube

    |ell_h(x,v)-u0|<=L epsilon                          (T1)

for one deterministic `u0 in R^d`. No moment, density, spatial support,
or regularity of this prior is required. Put

    f=S_h mu,       g=J f,       J=Psi_m *_v,       r=f/g,
    M_epsilon=integral_(|w|<=epsilon) Psi_m(w)dw,
    a=q-1 in (0,1],       W=M_epsilon^a,
    F_h(mu)=W integral f^q g^(1-q).

Its test on the original measure is

    U_h=W[(1+a) S_h(r^a)-a S_h J(r^(1+a))].             (T2)

There are constants `a0>0`, `C_L<infinity`, and `c_L>0`, depending
only on the displayed fixed dimensional/order/tube parameters, such
that for `0<a<=a0`, for every source point z in (T1), and for every
increment-even row satisfying the ORIGINAL stable bounds,

    L_k phi(z)=(1/2) integral delta_w^2 phi(z)
                           k(z,w)|w|^(-d-sigma)dw,
    lambda<=k(z,w)=k(z,-w)<=Lambda,

    L_k U_h(z)
       <=epsilon^(-sigma)
                    [C_L Lambda a-c_L lambda a^(sigma/2)]. (T3)

In particular, for

    a^(1-sigma/2)<=c_L lambda/(2 C_L Lambda),

the right side is at most
`-(c_L/2)lambda a^(sigma/2)epsilon^(-sigma)`.
Integrating (T3) against the actual original source measure mu gives
the same bound multiplied by `M` for the instantaneous collision
contribution to the functional. At `p=2/sigma`, its negative scale
is `M/h` with the explicit small-power factor.

The tube premise concerns the entire prior used in this functional.
It is not inferred for a conditional population of a general prior
without a separate decomposition or stability argument.

## 2. Diagonal Gaussian coordinates and uniform ratio bounds

Change output coordinates from `(x,v)` to `(x,y)` with
`y=v+x/(2h)`. The observation Gaussian becomes the product of
`G_(2h^(p+2))(x)` and `phi_epsilon(y)=G_(epsilon^2)(y)`.
An original point `(X,V)` has y-center `ell_h(X,V)`.

For each fixed output x, disintegrate the positive prior weighted by
its Gaussian x observation. Its total weight is a finite positive
number `m_x`, and its y-center law `pi_x` is a probability supported
in `B_(L epsilon)(u0)`. Therefore

    f(x,y)=m_x integral phi_epsilon(y-u) pi_x(du),
    g(x,y)=m_x integral k_epsilon(y-u) pi_x(du),
    k_epsilon=Psi_m*phi_epsilon.                         (T4)

The dependence of `pi_x` on x is unrestricted. Only its support is
used. Write

    k0=k_epsilon(0),          r0=phi_epsilon(0)/k0.

The Gaussian--Gamma estimates give

    c<=r0 M_epsilon<=C,
    c k0 exp(-|y|^2/(4epsilon^2))<=k_epsilon(y)<=k0.     (T5)

Combining these bounds with the center support in (T4), and absorbing
linear radial terms into a Gaussian square, gives uniformly in x,y

    exp[-(|y-u0|/epsilon+L)^2/2]
       <=r(x,y)/r0
       <=C_L exp[-|y-u0|^2/(8epsilon^2)].              (T6)

For example the upper exponent before completing the square is
`-(s-L)_+^2/2+(s+L)^2/4`, with `s=|y-u0|/epsilon`.
Consequently

    |log(r/r0)|<=C_L(1+|y-u0|^2/epsilon^2),
    (log(r/r0))_+<=log C_L.                             (T7)

All constants are uniform over the prior and over its spatial
concentration. The mass `m_x` cancels from the ratio.

## 3. The two components of the original test

Set

    alpha(z)=S_h(r^a)(z),
    beta(z)=S_h J(r^(1+a))(z),
    A0=r0^a.

For a source z in the tube, the diagonal y-noise is a Gaussian of
width epsilon centered within `L epsilon` of `u0`. Jensen applied to
the exponential and (T7) gives

    alpha(z)>=A0 exp(-C_L a),
    sup_(all z') alpha(z')<=A0 C_L^a.                   (T8)

There is also a GLOBAL bound for the second component,

    0<=beta(z')<=C_L A0          for every z'.          (T9)

Indeed its diagonal y-noise has density `k_epsilon`, whose maximum
is `k0`. The upper bound in (T6), raised to `1+a`, therefore gives

    beta(z')<=C_L r0^(1+a) k0
                 integral exp[-(1+a)|y-u0|^2/(8epsilon^2)]dy
             <=C_L r0^(1+a) k0 epsilon^d=C_L A0.

The last equality uses `r0 k0 epsilon^d=(2pi)^(-d/2)`.
The x-noise is a probability average and introduces no factor.

Taking `a0` sufficiently small in (T8)--(T9), the unweighted test
bracket has the lower bound

    (1+a)alpha(z)-a beta(z)>=A0/2,
                     z in the tube,  0<a<=a0.          (T10)

## 4. Only O(a) adverse curvature in the source tube

The first component satisfies, at every source z in the tube,

    (delta_w^2 alpha(z))_+
       <=C_L a A0 min(|w|^2/epsilon^2,1).              (T11)

For arbitrary marks, this follows from (T8): both receivers are
bounded by `A0 C_L^a`, while the sender is at least
`A0 exp(-C_L a)`. Their difference is `O(a A0)` uniformly for
`0<a<=1`.

For `|w|<=epsilon`, differentiate the outer Gaussian in its diagonal
y variable. Since its second derivative integrates to zero, subtract
the constant `A0` inside the convolution. The elementary inequality

    |exp(a t)-1|<=a |t| exp(a t_+)

and (T7) imply

    |(r/r0)^a-1|<=C_L a(1+|y-u0|^2/epsilon^2).

At every intermediate center z+theta(0,w), `|theta|<=1`, the y-center
lies within `(L+1)epsilon` of `u0`. Multiplying the last polynomial
bound by the Gaussian second derivative and integrating gives
`|D_v^2 alpha|<=C_L a A0 epsilon^(-2)`. This proves the small-mark
part of (T11). No x derivative of the conditional law `pi_x` is used.

For the second component, positivity of `J(r^(1+a))` and the exact
Gaussian paired-shift formula give

    delta_w^2 beta(z)
       >=-2[1-exp(-|w|^2/(2epsilon^2))] beta(z)
       >=-C min(|w|^2/epsilon^2,1) beta(z).             (T12)

Here `(Q_p^(-1))_(vv)=epsilon^(-2)I`. Thus the adverse contribution
of `-a beta`, under any original upper-bounded even row, is also
`O(Lambda a A0 epsilon^(-sigma))` by (T9). This is a one-sided
Gaussian inequality, not a coefficient-gradient estimate.

## 5. Uniform negative receiving marks

The upper ratio bound in (T6) and Gaussian integration give, for z
in the source tube and any original velocity mark w,

    alpha(z+(0,w))
       <=A0 C_L^a (1+a/4)^(-d/2)
          exp[-a |ell_h(z)+w-u0|^2/(2(4+a)epsilon^2)].  (T13)

Choose `R_a=C_L' a^(-1/2)`, with `C_L'` fixed sufficiently large
and at least `2L`. Then for all `|w|>=R_a epsilon`, the right side
is at most `A0/[4(1+a)]`. Since beta is nonnegative, (T10) gives

    U_h(z+(0,w))-U_h(z)<=-W A0/4<=-c_L,
                          |w|>=R_a epsilon.           (T14)

The last constant follows from `W A0=(M_epsilon r0)^a` and (T5).
Thus every source in the tube has a fixed negative first-variation
decrement at every sufficiently large receiving mark. The threshold
is a fixed multiple of `a^(-1/2)epsilon`, not a fixed physical mark.

## 6. Full-row combination and the exact-hyperplane case

Split the original generator at `R_a epsilon`. On the symmetric
inner ball, use increment evenness and (T11)--(T12). The radial
integral of `min(|w|^2/epsilon^2,1)` is `C_(d,sigma)epsilon^(-sigma)`,
so the inner contribution is at most
`C_L Lambda a W A0 epsilon^(-sigma)`.

On the full complementary tail, (T14) and the original elliptic
lower bound give at most

    -c_L lambda(R_a epsilon)^(-sigma)
       <=-c_L' lambda a^(sigma/2)epsilon^(-sigma).

The two bounds prove (T3). The test is bounded and smooth at each
fixed h; the paired small-mark estimate and upper stable bound
justify the complete generator. No receiving tail has been removed.

When `L=0`, the prior may be ANY measure on

    v+x/(2h)=u0.

Then the conditional center law in (T4) is the same point mass for
every output x. The ratio is exactly the point-prior ratio, and the
full jump first variation is identical at every source on that
hyperplane. This includes arbitrarily separated or unequal-weight
atoms on the same oblique hyperplane. The prior can have no spatial
density and no velocity moment.

## 7. Remaining general-prior and physical-time obligations

The theorem proves an instantaneous collision estimate with the exact
original rows. It does not estimate the physical transport contribution,
source terms, or the variation of a changing tube decomposition.
The critical sharp weight and its reaction must still be retained in
a physical/auxiliary identity.

A general prior cannot be replaced by its restriction to a thin tube
inside the nonlinear ratio without a quantified error. Likewise,
repartitioning a current law into such tubes creates a new label/source
account that must be paid on the same actual history. A useful next
action is to prove stability of (T3) under a small actual mass outside
the tube, or a decomposition inequality that retains its negative
collision gain without an unpaid reclassification current.
