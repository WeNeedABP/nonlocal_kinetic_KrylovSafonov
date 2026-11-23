# A smooth shear test for the affine conditional-pressure term

Date: 22 November 2026 UTC. Author: `/root/proof_challenge`.
Identifier: **SAP35**.
Status: **proved static diagnostic; independent audit requested**.

This tests the specific pressure term in GAP35,
`contact_gaussian_conditional_mean_and_affine_transport_pressure.md`,
exact **a698f11c3f9836a0a4c04195da3e13e52880efaf**. It does not
replace the original kinetic equation by a snapshot. The example shows
that conditional-mean monotonicity and velocity-only information budgets
cannot by themselves give a sign or uniform bound for that pressure.

## 1. Smooth exact-classifier priors in a fixed compact set

Work in d=1. Fix a=1/2 and 0<eta<1/20. Let phi be an even smooth
probability density supported in [-eta,eta], positive in its interior.
Set

    nu_1(dw)=(1/2)phi(w)dw,
    nu_0(dw)=(1/4)[phi(w-a)+phi(w+a)]dw.

Choose a smooth X0 in [0,1], equal to one on [-2eta,2eta] and zero
outside [-3eta,3eta]. It is exactly the label on both source supports,
with a uniform open plateau margin. Fix a smooth probability density
rho supported in (-1/4,1/4). For each integer k>=1 put

    rho_k(x)=k rho(kx),
    mu_(i,k)(dx,dv)=rho_k(x) nu_i(d(v-kx)) dx,
    X_k(x,v)=X0(v-kx).                               (S1)

These are smooth phase densities in the SAME compact set
`|x|<=1/4`, `|v|<=1/4+a+eta<1`. Each color has mass 1/2, and
X_k=I at every sender. Moreover, for a time-independent X_k,

    (partial_t+v partial_x)X_k=0
                       at every source in (S1).     (S2)

Indeed X0' vanishes on open neighborhoods of both source supports.
The full stable receiving action

    D_k=sum_i int mu_(i,k)(dx,dv)
                   int |X_k(x,v+w)-i| |w|^(-1-sigma)dw

is finite for every 0<sigma<2 and is INDEPENDENT of k, by translation
in v and integration of rho_k. All pure-velocity Gaussian entropy,
original-noise, posterior-derivative and centered conditional velocity
moment quantities are likewise invariant under this spatially dependent translation,
after integrating x and changing observed velocity to y-kx.

## 2. Conditional regression and its pressure

Fix any Gaussian observation radius r>0. For the base prior nu_i,
write u0(z) for its total observed density, p0(z) for the label-one
posterior, m0(z)=E[W|z], and

    Sigma0(z)=Var(W|z)>0,
    c0(z)=Cov(I,W|z),       b0(z)=c0(z)/Sigma0(z).

For the sheared prior at output (x,y), with z=y-kx, the corresponding
objects are

    u_k(x,y)=rho_k(x)u0(z),
    m_k(x,y)=kx+m0(z),    Sigma_k=Sigma0(z),
    c_k=c0(z),             b_k=b0(z).                (S3)

In particular `partial_y m_k=Sigma_k/r^2>0`, so the proposed
conditional-mean monotonicity holds exactly.

Let the affine regression residual and pressure be

    e=I-p-b(V-m),
    H=E[e(V-m)^2|x,y].

Gaussian conditional differentiation gives

    partial_y c=r^(-2)E[(I-p)(V-m)^2|x,y],
    partial_y Sigma=r^(-2)E[(V-m)^3|x,y].

Consequently

    H=r^2 Sigma partial_y b.                        (S4)

This is also the scalar instance of GAP's exact identity. Using S3,

    partial_x b_k=-k b0'(z),
    int u_k H_k partial_x b_k dxdy
             =-k r^2 int u0(z)Sigma0(z)|b0'(z)|^2 dz. (S5)

The coefficient on the right is strictly positive and finite.
Symmetry gives b0(0)=0. For sufficiently positive z the conditional
outer-band mean is greater than the conditional central-band mean,
so c0(z)<0 and b0(z)<0. Thus b0 is not constant. Finiteness also
follows without a lower variance bound: Cauchy gives

    H^2/Sigma<=E[e^2(V-m)^2]<=4R^2 E[e^2],

where R bounds the source velocities. Orthogonal projection gives
`E[e^2]=p(1-p)-c^2/Sigma<=1/4`. Integrating the observed density
therefore bounds the right side of S5 at fixed r.

Replacing v-kx by v+kx reverses the sign. Hence the pressure has
either sign and arbitrarily large magnitude while the velocity-only
budgets, the exact source classifier, source material flatness,
color masses and compact source bounds remain fixed.

## 3. Scope

This is a smooth snapshot obstruction to a static sign or a payment
using only conditional-mean monotonicity and the original-fiber
velocity budgets. It does not obey, or claim to obey, the complete
native global height equation with a uniform source. In particular
the spatial shear creates large material derivatives in the
OFF-SOURCE classifier transition region. Information from that full
equation, or from an actual time-integrated law, may still control
the term.

No full-stable collision equation is assigned to the unbounded affine
regression predictor. GAP's separate warning about its full-tail
integrability remains in force. S5 is a finite conditional-moment
identity at one smooth snapshot, with the retained original base.
