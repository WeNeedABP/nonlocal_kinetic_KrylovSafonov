# A signed two-velocity identity at a shared position

Date: 2026-10-25. Author: /root/solution_overlap.
Status: exact auxiliary algebra, author checked; no observability conclusion.

This records a collision cancellation suggested by the Galilean reset
construction. Its missing energy interface is explicit. The shared-position
lift is not a replacement for an actual kinetic trajectory.

Let f be a bounded classical solution, normalized to 0<=f<=1, with |h|<=eta.
Run backward physical time s=s_0-t and position dX_t=-V_t dt. Give V and
an auxiliary velocity U independent original jump mechanisms at the SAME
current (s,X), with their respective base velocities. The lifted generator is

    B=-partial_s-v partial_x+L_v+L_u.

Stop before leaving the classical source cylinder or |V|,|U|<R. Assume the
same stopped Dynkin interface as elsewhere in the repository. Choose a
bounded smooth clipped affine ell_R equal to the identity on [-R,R]. Set

    F_V=f(s,X,V),     F_U=f(s,X,U),
    Z=F_U-F_V,       D=ell_R(V)-ell_R(U).

Before the stop, D=V-U. The exact identities are

    B F_V=-h(s,X,V),
    B F_U=-D partial_x f(s,X,U)-h(s,X,U),

    B Z=-D partial_x f(s,X,U)+h(V)-h(U),             (SPV1)

    B D=L ell_R(V)-L ell_R(U).

Arguments (s,X) in h and L are suppressed only after the first display.
For Gamma(a,b)=integral delta a delta b K, independence of the two jump
channels gives

    Gamma_B(D,Z)=-Gamma_V(ell_R,f)-Gamma_U(ell_R,f).

Consequently

    B(DZ)=-D^2 partial_x f(U)+D[h(V)-h(U)]
            +Z[L ell_R(V)-L ell_R(U)]
            -Gamma_V(ell_R,f)-Gamma_U(ell_R,f),     (SPV2)

and

    B(Z^2)=-2DZ partial_x f(U)+2Z[h(V)-h(U)]
                              +Gamma_V(f)+Gamma_U(f). (SPV3)

Every Lf term has canceled. No pairing of a coefficient at different
receiving points, sector inequality, or deletion of original jumps occurs.

The full stable upper bound and increment evenness imply, at the stopped
base velocities,

    |L ell_R|<=C Lambda R^(1-sigma),
    Gamma(ell_R)<=C Lambda R^(2-sigma).

For a stopped elapsed horizon tau<=T, let

    E_V=E integral_0^tau Gamma_V(f)dt,
    E_U=E integral_0^tau Gamma_U(f)dt.

Dynkin and Cauchy--Schwarz in SPV2 give the conditional estimate

    |E integral_0^tau D^2 partial_x f(U)dt|
      <= C R [E|Z_tau|+E|Z_0|]+4R eta T
          +C Lambda R^(1-sigma) E integral_0^tau |Z|dt
          +C sqrt(Lambda) R^(1-sigma/2) sqrt(T)
                                      [sqrt(E_V)+sqrt(E_U)].   (SPV4)

Clipping keeps the stopped endpoint bounded even when an exit jump
overshoots. This is a signed integral estimate, not an estimate of the
integral of |partial_x f|. With a smooth space-time test psi, multiplying
DZ by psi adds DZ(-partial_s psi-v partial_x psi); its size is controlled
by the displayed Z defect and the test derivatives.

The missing interface is material. V drives its own position X, so E_V is
an ordinary actual-law solution energy. U does not drive X. Thus the existing
near-extremal endpoint and Gamma bounds do not supply E_U, the endpoint
Z_tau, or the integrated Z defect. A fresh H mark supplies information at
its reset instant; continuing U at V's position changes the kinetic drift
and cannot be justified by the existing finite-reset likelihood.

Finally, the two identities do not close by a fixed local quadratic
combination. For

    Phi(D,Z)=alpha Z^2+beta DZ+gamma D^2,

the uncontrolled transport term is

    -(2 alpha DZ+beta D^2) partial_x f(U).

It vanishes for every D,Z only if alpha=beta=0. More generally a smooth
Phi(D,Z) has transport term -D Phi_Z partial_x f(U). A pointwise generator
bound depending only on D,Z and the velocity energy therefore needs extra
sign or jet information to control that term. This observation does not
exclude an integrated cancellation, a pressure-weighted argument, or an
augmented state including the difference of two actual positions.
