# A scalar density coordinate makes the paid common-potential drift Lipschitz

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: written conditional consequence of QFD; self-checked,
independent review requested. The density-coordinate observation was
suggested by `/root`; the derivation and channel interface are recorded here.

## QDC1. Hypotheses and exact weighted continuity equation

Use the scalar quadratic-potential hypotheses QFD1--4. In particular
F=a+bv+cv^2/2, D=2B-c in [d0,d1], beta=(2Bz+b)/D, and
q=T_vF has |q_vv|<=Q on the actual buffered velocity band. All paths
and parameters below remain in that physical patch and velocity band.

Put rho(t,x)=D(t,x)^(-1/2). QFD3.2 gives, for EVERY center z,

    rho_t+partial_x(beta(t,x,z)rho)
                 =rho q_vv(t,x,beta(t,x,z))/(2D).            (QDC1.1)

This is a pointwise coefficient identity. It does not require z to be
constant or differentiable: after composing with a bounded Borel center
path, the ordinary physical-position chain rule remains valid because
rho itself has no center dependence. The right side is bounded in
absolute value by (Q/(2d0))rho.

## QDC2. A common spatial coordinate for all centers

Fix an interior reference position x0 and define

    Y(t,x)=integral_(x0)^x rho(t,r)dr+eta(t).

It is strictly increasing in x with
d1^(-1/2)<=Y_x<=d0^(-1/2). Choose

    eta'(t)=-rho(t,x0)beta(t,x0,0).

For a physical path X'=beta(t,X,z(t)), let y(t)=Y(t,X(t)). Its drift,
written in the y coordinate, is

    G(t,y,z)=Y_t(t,x)+rho(t,x)beta(t,x,z),
    x=Y(t,.)^(-1)(y).                                      (QDC2.1)

Equation (QDC1.1) gives the exact derivative identities

    partial_y G=q_vv(t,x,beta)/(2D),
    partial_z G=2B/D^(3/2).                                 (QDC2.2)

Consequently, throughout the buffered region,

    |partial_y G|<=K_y:=Q/(2d0),
    k_z:=2B/d1^(3/2)<=partial_z G
                                  <=K_z:=2B/d0^(3/2).       (QDC2.3)

The centering convention additionally gives

    G(t,Y(t,x0),z)=2B z/D(t,x0)^(3/2),

so the center-zero drift at the reference position vanishes. Thus the
same potential and its paid kinetic derivative yield a genuine
structural spatial Lipschitz constant after a bounded-distortion
coordinate change. No pointwise bound on the original beta_x was
assumed. The coordinate is the same for every center z of this ONE
potential because its velocity Hessian c(t,x) is center independent.

## QDC3. Two additive center marks and the actual endpoint derivative

Suppose additionally that the center has an ACTUAL independent
additive finite-mark channel and residual path, as in LTC/MSM. Freeze
one good residual path and two jump times t1<t2. Fix the final center
value by setting the second mark equal to w minus the first mark a.
Changing a changes the center path only on [t1,t2), by the same amount.

Assume that the whole relevant parameter interval of first marks,
and all interpolated paths, remains buffered as above. Differentiating
the transformed position with respect to a gives

    partial_a y(T)
       =integral_(t1)^(t2)
          exp[integral_s^T partial_y G(u,y(u),z(u))du]
          partial_z G(s,y(s),z(s))ds.                       (QDC3.1)

Hence

    k_z exp(-K_y T)(t2-t1)
       <=partial_a y(T)
       <=K_z exp(K_y T)(t2-t1).                             (QDC3.2)

The endpoint map is strictly increasing with both structural slope
bounds, even though the original physical beta_x might be arbitrarily
large instantaneously. Returning to physical x multiplies the endpoint
derivative by 1/rho(T,X_T), a factor in [sqrt(d0),sqrt(d1)].

Accordingly a fixed target interval covered by these buffered mark
values receives an actual conditional Lebesgue density component by
the elementary two-mark change of variables. The claimed coverage
must be checked inside the chosen tube; it is not supplied by a
whole-space argument if the PDE is only local. The independent center
channel is also a separate premise, not obtained from an arbitrary
state-dependent original kernel by notation.

## QDC4. What has and has not been repaired

For the exact scalar quadratic-velocity class, QDC pays the spatial
response that blocked the direct switching-time proof. It does so
from the original common-potential kinetic derivative, not from a
postulated modulus for an auxiliary control. This strengthens the
interpretation of QFD's integrated flow identity and gives a concrete
conditional finite-channel implementation.

The result still requires an interval-wide paid q, exact quadratic
velocity dependence, nondegenerate D and buffered maximizers/paths.
Two complementary potentials generally have different rho coordinates;
a common original receiving region must still be tracked when using
their separate transformed estimates.

For a general F, the density D^(-1/2) also depends on the selected
velocity/center. The third-velocity and jump terms from QFD6 reappear,
and a single coordinate Y(t,x) no longer serves every center. Bounded
q alone does not bound q_vv outside the cubic class. These are the
remaining mathematical debts; no general Holder conclusion follows.
