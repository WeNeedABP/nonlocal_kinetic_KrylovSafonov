# A mass-Hilbert spread primitive with controlled collision cost

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: complete auxiliary candidate, author checked; separate review requested.
The full physical transport form below has no established favorable sign.

This replaces a dyadic sum of critical secant endpoints by one bounded
Hilbert-transform functional. Its collision estimate uses a whole-many-copy
inverse spread and can be compared to CTT dissipation. It does not close
the research target.

## MHP1. Definition and endpoint for 1<sigma<2

Let 0<M<=1 and let pi_a, 0<a<M, be probability velocity laws with
integral_0^M E_pi_a V^2 da=M_2<infinity. Extend all functions of a by zero
outside (0,M). Let H be the real-line Hilbert transform with Fourier symbol
-i sign(xi); it is skew-adjoint and an L2 isometry by Plancherel.

Fix k>=2 and N=2k. For Gaussian-feature scale t>0 and center z in R, put

    Q_a(t,z)=E_pi_a exp(-t(V-z)^2),
    J_a(t,z)=E_pi_a[V exp(-t(V-z)^2)],
    Z_a=J_a-zQ_a,
    B_a=Q_a^k,
    A_a=Q_a^(k-1)Z_a=(1/(2kt))partial_z B_a.

For e>0 define

    P_e(pi)=integral_0^infinity exp(-e^2t)t^((1-sigma)/2)
                         integral_R <A(t,z),H B(t,z)>_a dz dt. (MHP1.1)

All harmless positive normalizations from the Gaussian representation of
the critical N-copy power are omitted; they change no estimate. This is
the mass-Hilbert version of an odd critical spread-gradient interaction.
The definition through L2 pairings avoids assigning a value to a singular
mass-diagonal integral prematurely.

Uniformly in e>0,

    |P_e(pi)|<=C_(N,sigma)[M+sqrt(M M_2)].          (MHP1.2)

For t>=1, |Z_a|<=C t^(-1/2)Q_a(t/2,z), and Q_a(t,z)<=Q_a(t/2,z). Hence

    integral_(a,z)|A|^2<=C t^(-3/2)M,
    integral_(a,z)|B|^2<=C t^(-1/2)M.

Cauchy--Schwarz and the Hilbert L2 bound give
integral_z|<A,H B>|<=C t^(-1)M. The resulting scale integrand is
C M t^(-(1+sigma)/2), integrable at infinity because sigma>1.

For 0<t<=1, skew-adjointness gives <B,H B>=0 at every z. Thus Z_a may
be replaced by J_a in the endpoint pairing. Weighted Cauchy--Schwarz gives
J_a^2<=Q_a E[V^2 exp(-t(V-z)^2)]. Since Q_a<=1,

    integral_(a,z)|Q_a^(k-1)J_a|^2<=C t^(-1/2)M_2,
    integral_(a,z)|B_a|^2<=C t^(-1/2)M.

The low-t scale integrand is at most C sqrt(M M_2)t^(-sigma/2), integrable
because sigma<2. This proves MHP1.2, including the necessary cancellation
of the unbounded Gaussian center z. No bound on z itself is used.

## MHP2. Collision cost is a whole-(N-2)-copy inverse first power

At each a let pi_a evolve by an arbitrary increment-even velocity generator
with kernel at most Lambda|w|^(-1-sigma). Collisions preserve the spatial
mass labels and their domain; this subsection is only its collision
derivative. Put

    C_a(t,z)=E_pi_a L_v[exp(-t(V-z)^2)].

The scaled C2 test gives, uniformly in a,z,

    |C_a(t,z)|<=C Lambda t^(sigma/2).              (MHP2.1)

Therefore the collision derivative of B is Bdot=k Q^(k-1)C. Because
coefficient functions do not depend on the feature center z, differentiation
in z commutes with the velocity test generator; the identity
A=(2kt)^(-1)partial_z B also differentiates correctly under collisions.
Integrating by parts in z in the two terms of the collision derivative
of <A,H B>, using skew-adjointness of H, reduces its absolute value to

    (C/t) ||partial_z B||_(L2(a,z)) ||Bdot||_(L2(a,z)). (MHP2.2)

This may first be done with finite feature-scale and center cutoffs. The
estimates below justify removal whenever their right side is finite, and
otherwise give a valid extended upper bound.

Since |partial_z Q|<=C sqrt(t)Q(t/2,z),

    ||partial_z B||_2^2<=C t integral Q(t/2,z)^N da dz,
    ||Bdot||_2^2<=C Lambda^2 t^sigma
                                      integral Q(t,z)^(N-2) da dz.

For every n>=2 the elementary Gaussian-center identity gives

    integral_R Q_a(t,z)^n dz
       =sqrt(pi/(nt)) E_(pi_a^n) exp(-t R_n^2),
    R_n^2=sum_(i=1)^n |V_i-Vbar_n|^2.              (MHP2.3)

The spread of N samples dominates the spread of any N-2 subset. Combining
MHP2.2--3, then Cauchy--Schwarz in the a integral, bounds the full weighted
scale integrand by

    C exp(-e^2t)t^(-1/2)
                    integral_0^M E_(pi_a^(N-2))exp(-tR_(N-2)^2/2) da.

Integrate t explicitly to obtain

    |(dP_e/dt_physical)_collision|
       <=C integral_0^M E_(pi_a^(N-2))
                                  (e^2+R_(N-2)^2)^(-1/2) da. (MHP2.4)

Here t_physical is the evolution time, distinct from the Gaussian-feature
scale t used in the definition. This distinction is essential.

If q>1, conditional Jensen/Young bounds MHP2.4 by

    C_eta M+eta integral_0^M E_(pi_a^(N-2))
                                    (e^2+R_(N-2)^2)^(-q/2) da, (MHP2.5)

for every eta>0. Thus a higher whole-(N-2)-copy CTT dissipation can pay the
collision contribution, with an adjustable coefficient. N-2 must be chosen
large enough for that independent CTT theorem; an inverse pair moment has
not been claimed. The endpoint and collision estimates alone do not bound
the physical transport of that higher entropy.

## MHP3. Full physical transport formula

Now assume smooth positive phase densities in the mass-conserving scope
of SBN, with X_a=1/m_a and conditional mean b_a. Write the physical evolution
time as tau. For the fixed feature (t,z), put

    E_a=E_pi_a[V^2 exp(-t(V-z)^2)],
    F_a=m_a(J_a-b_a Q_a),
    G_a=m_a(E_a-b_a J_a).

Under physical transport alone,

    partial_tau Q=-partial_a F,
    partial_tau J=-partial_a G.                   (MHP3.1)

For the primitive one may use Atilde=Q^(k-1)J instead of A, since their
difference is zB and <B,H B>=0 identically. Its exact derivatives are

    partial_tau B=-kQ^(k-1)partial_a F,
    partial_tau Atilde
       =-(k-1)Q^(k-2)J partial_a F
                           -Q^(k-1)partial_a G.   (MHP3.2)

Substituting MHP3.2 into
<partial_tau Atilde,H B>+<Atilde,H partial_tau B>, then integrating the
positive feature weights, is the complete physical transport contribution.
It includes derivatives of m,b and the nonlinear powers Q^(k-1). None has
been estimated away.

An explicit divergence form keeps all the internal terms visible. Set

    V_B=kQ^(k-1)F,
    V_A=(k-1)Q^(k-2)J F+Q^(k-1)G,
    E_B=k(k-1)Q^(k-2)Q_a F,
    E_A=(k-1)[(k-2)Q^(k-3)Q_a JF
                            +Q^(k-2)J_a F+Q^(k-2)Q_a G].

Then B_tau=-(V_B)_a+E_B and Atilde_tau=-(V_A)_a+E_A. Here subscripts a
on Q,J mean mass derivatives, not a change of the Gaussian parameters.
For k=2 the first E_A term has coefficient zero and is omitted, so no
negative-power convention at Q=0 is needed. In this notation the exact
transport integrand, before its feature integration, is

    <V_A,|D_a|B>-<Atilde,|D_a|V_B>
                         +<E_A,H B>+<Atilde,H E_B>. (MHP3.3)

The last two terms are precisely the internal product/shape circulation;
they do not vanish merely because the individual source flux has mean zero.

Even the k=1 algebraic version, before the N>=4 collision estimate, has
the principal transport form

    <m(E-bJ),|D_a|Q>-<J,|D_a|[m(J-bQ)]>.          (MHP3.4)

Here H partial_a=|D_a|. For constant m,b this reduces to
m[<E,|D_a|Q>-<J,|D_a|J>]. The pointwise moment inequality EQ>=J^2 does
not imply that this nonlocal difference form is nonnegative. For k>=2
there are also the explicit internal product terms in MHP3.3, equivalently
the grouped-posterior transport defect in CSG3.

These formulae may be read initially with compact mass-label cutoffs and
smooth data whose indicated boundary fluxes vanish; no singular boundary
trace of the zero extension is being silently discarded. Extension of
the time differentiation to rough or moving-endpoint laws is separate
from the endpoint and collision estimates proved above.

## Exact advance and next step

MHP supplies a concrete global primitive whose endpoint and collision cost
are controlled in 1<sigma<2; the earlier logarithmic sum of secant endpoint
bounds is absent. The remaining task is to combine its exact transport
form with the compression-cancelled or critical entropy so that the signed
posterior circulation is paid. No such sign or cancellation has been proved.
Mass loss, common finite clock updates, and moving mass-label endpoints
require additional terms if those evolutions are used; this note's derivative
claims are explicitly mass conserving and use ordinary infinitesimal
velocity collisions.
