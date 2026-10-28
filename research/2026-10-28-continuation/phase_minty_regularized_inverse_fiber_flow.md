# Bi-Lipschitz inverse regularization retains a noncanonical fiber flow

Date: 2026-10-28. Author: `/root/lph_audit`.
Status: explicit countertest; independent audit requested.
This supplements MCB. It does not refute finite canonical Minty boundary
and is not an actual stable-law example.

## MRF1. The physical cone and its canonical current

Use MCB's convex W^{2,1} rank-one potential

    U(z)=a|z|,       a>0,       z=(t,y).

In polar coordinates `z=r(cos theta,sin theta)`, its positive hinge
current is

    C(z)=g(theta)e_r/r,
    g(theta)=-a sin theta 1_{sin theta cos theta<0}.

The angular integral of g is zero, so `div C=0` distributionally
including at the origin. The canonical Minty resolvent and complement
are

    G(s)=(1-a/|s|)_+ s,
    P(s)=s-G(s).

The canonical bounded hinge current is

    Ctilde(s)=0                 for |s|<a,
              g(theta)e_r/|s|  for |s|>a.

Its signed finite boundary on the circle is precisely MCB2.2. Here
the whole open parameter disk E={|s|<a} is collapsed to the physical
origin.

## MRF2. A natural bi-Lipschitz regularization gives a different current

For 0<delta<=1 define

    G_delta=Id-(1-delta)P=delta Id+(1-delta)G.

It is globally bi-Lipschitz; its radial coordinate rho_delta(r) is

    rho_delta(r)=delta r                   for r<a,
                 r-(1-delta)a             for r>a.

The derivative has radial eigenvalue rho_delta'(r) and tangential
eigenvalue rho_delta(r)/r. Pull the physical current back by this
bi-Lipschitz map, with the usual Piola transformation:

    C_delta(s)=det DG_delta(s) DG_delta(s)^(-1)
                                          C(G_delta(s)).

Because C is radial, the cofactor multiplies it by the tangential
eigenvalue. The radial physical magnitude is `g(theta)/rho_delta(r)`.
The factors cancel EXACTLY, giving for every delta

    C_delta(s)=g(theta)e_r/r,            r>0.          (MRF2.1)

Thus these normal currents do not approach Ctilde. They are already
independent of delta and retain a nonzero flow throughout the collapsed
disk. Their divergence is zero, consistently with the original physical
boundary. On every compact set they are locally integrable, although
they are unbounded at the parameter origin.

This is a direct calculation; it does not require extending a Piola
identity to a singular limiting map. For each delta>0 the map is
bi-Lipschitz, so ordinary Lipschitz testing also justifies its normal
current interpretation.

## MRF3. The hidden flow cancels the canonical boundary

The discrepancy is the interior fiber flow

    F(s)=g(theta)e_r/r 1_{r<a}.

It has finite local mass, in fact

    integral_E |F| ds
        =a integral_0^(2pi)|g(theta)|dtheta=2a^2.

Its distributional boundary has no origin atom because integral g=0,
and its circle boundary is the negative of `div Ctilde`. Hence

    div(Ctilde+F)=0,
    G_#(DG F ds)=0.

The physical pushforward cannot see F, since DG=0 in E. The flow
connects the positive and negative parts of the canonical boundary
inside one collapsed fiber.

The canonical parameter Hamiltonian is Htilde=P_1. Inside E it equals
s_1 and has gradient e_1, whereas

    F dot grad Htilde = g(theta)cos(theta)/r

is not zero on the active sectors. Therefore the noncanonical normal
lift is NOT tangent to the canonical Hamiltonian levels. Keeping this
interior flow to obtain a positive or vanishing boundary invalidates
the intended level-source argument.

## MRF4. Exact lesson for the unresolved lifting premise

The sequence of positive-boundary (here zero-boundary) Piola lifts
through G_delta cannot be used to establish positivity of the canonical
boundary or to identify a canonical limit merely from `G_delta->G`.
Even a perfectly explicit rank-one convex W^{2,1} example retains a
nontrivial parameter flow invisible after collapse.

This calculation does not show that `div Ctilde` is infinite: in the
example it is finite. A proof of finite canonical boundary still might
control the boundaries of such hidden fiber flows by convex geometry
and the physical first-Hessian budget. What is ruled out is a shortcut
that discards those flows without an estimate or substitutes the
noncanonical positive-boundary lift in the Hamiltonian foliation step.
