# Full phase source density and the actual clock in a focal partial chart

Date: 2026-11-02. Author: `/root/direct_contact`, incorporating the
independently reconstructed focal observation from `/root`.
Status: exact auxiliary interface. Propagation of absolute continuity
under the resulting degenerate kinetic dynamics is not asserted.

## FSI1. A quantitatively invertible focal change

Use PSC's deterministic chart y=x+U_eta(t,x), inverse x=Q(t,y), and
L=M+sup|G|. It satisfies |Q_t|<=L and 0<=Q_y<=1 almost everywhere.
Choose a fixed c>L and define

             z=Q(t,y)-c t.                        (FSI1)

At each fixed y this is strictly decreasing in t, with difference
quotients between -(c+L) and -(c-L). Thus (t,y)->(z,y) is a
quantitatively bi-Lipschitz change on the buffered domain, onto its
image. Its inverse t=T(z,y) obeys

 |T(z1,y1)-T(z2,y2)|
                    <=(|z1-z2|+|y1-y2|)/(c-L).     (FSI2)

The spatial derivative bound for Q was used in the numerator. Its
Jacobian magnitude is c-Q_t, between c-L and c+L. At ordinary
points, Q_y=0 implies T_y=0. This is an ambient derivative statement,
not an identification at every singular trajectory point.

## FSI2. Retaining the actual mark gives a full phase birth density

Retain an actual annular source with mark density at most k_*, and
incoming eta(V_pre)>=eta_*>0. Put W_post=V_post-c. The source may
have arbitrary allowed prehistory dependence; retain its actual
post-source continuation.

For each incoming state, the change from the true mark w to
W_post=V_pre+w-c is a translation with unit Jacobian. Integrating
over all incoming histories therefore bounds the joint physical
birth law by

   (k_*/eta_*) mu_eta(t,dx)dt dW.

PSC's exact pushforward of mu_eta gives, in (t,y,W),

   B_birth(dt,dy,dW)
            <=(k_*/eta_*)(1-q(t,y))dt dy dW.        (FSI3)

No differentiation of a Borel incoming velocity or a history-label
function occurs. The mark density is used before those histories are
averaged. The birth velocities and source region can be compactly
retained as in SSC/PEC.

Under FSI1 this becomes an actual bounded FULL phase source in the
variables (external coordinate y, focal position z, velocity W):

   B_birth(dy,dz,dW)
       <= k_*/[eta_*(c-L)] dy dz dW.               (FSI4)

More precisely its density keeps the factor
(1-q(T(z,y),y))/(c-Q_t(T(z,y),y)). This birth domination does not need
a whole graph. It is a source statement obtained from the original
law and the original diffuse mark.

## FSI3. The pathwise clock is legitimate even on singular trajectories

Take one actual upper cohort in a bounded velocity band for which
V+G>=b>0 before its true stopping time rho. SEB gives

   y_t-y_tau=integral_tau^t (V_r+G(r,X_r))dr+N_tau(t),

where N_tau is continuous and nondecreasing. Thus y_t is continuous
and strictly increasing, and

                  y_t-y_s>=b(t-s).               (FSI5)

Use the relative level ell=y-y_tau and let tau_ell be the inverse
hitting time of this adapted continuous clock, capped at rho. Before
the cap, tau_ell is a strictly increasing Lipschitz family of stopping
times, with Lipschitz constant 1/b. Write

       a_ell=d tau_ell/dell,    0<=a_ell<=1/b.

A predictable version of this density can be chosen for the
usual time-changed filtration. There is no interval on which the
uncapped inverse clock is constant; nevertheless a can vanish on a
set of positive ell measure.

Set W_ell=V_(tau_ell)-c and
z_ell=X_(tau_ell)-c tau_ell. Actual change of variables gives

       dz_ell=W_ell a_ell dell.                    (FSI6)

The optional time-change theorem for the true post-source martingale
gives the actual jump compensator

       a_ell K_(tau_ell,history)(w) dw dell.        (FSI7)

Its increment evenness is unchanged. Its predictable bracket is
bounded by B a_ell dell, and all velocity changes are paid by that
same physical clock. These identities use the actual source stopping
time and its actual continuation; they do not condition on a future
velocity event or independently redraw a residual path.

The time-changed dynamics are therefore kinetic dynamics with a
common, possibly zero, adapted scalar clock multiplying transport
and collision. Uniform lower ellipticity in external y is not present.
The coefficient a is not asserted to be a Borel state function.

## FSI4. The ambient formula has a restricted scope

At a point of the trajectory where Q is Frechet differentiable and
the ordinary path derivatives exist, Q(tau_ell,y_tau+ell)=X_(tau_ell)
gives

       V_(tau_ell) a_ell=Q_t a_ell+q,
       a_ell=q/(c+W_ell-Q_t).                     (FSI8)

In the separated upper band the denominator is bounded away from
zero after choosing the band as in PEC. In focal variables q and
Q_t depend on (z,y), not on W.

However a one-dimensional trajectory may charge the ambient
nondifferentiability set of Q. FSI8 is automatically available on
an absolutely continuous component of the averaged occupation, or
where that differentiability has separately been paid. FSI6--7 are
the unconditional actual clock identities. Substituting the ambient
formula everywhere would silently add the very occupation statement
still missing.

## FSI5. What a whole graph constrains

If the original law has a whole ordinary graph, its receiving cohort
occupation in physical time satisfies

   W=u(t,X)-c

for dt times source-Palm probability almost every point. In the focal
clock this says only that the a-weighted occupation

             a_ell dell times source-Palm law

is carried by the transformed graph
W=u(T(z,y),Q(T(z,y),y))-c. The unweighted external-clock occupation
may include mass on a=0. The full-phase birth density FSI4 does not
remove that distinction.

A useful next theorem would show that a bounded full-phase birth law
cannot produce this graph-supported ACTIVE occupation under the
actual clock and row, with the stopping exits retained. Such a theorem
is not obtained merely from the source density, the small martingale
bracket, or FSI8 on the ordinary component. General rough-flow
absolute continuity is not assumed in this note.

For PEC's two-arm picture, if the AVAILABLE stopped upper band
additionally satisfies B-delta>L, one may choose L<c<B-delta. This
is an added band-selection condition, not a consequence of PEC's
earlier maximum bound on B. Both focal z and y then increase along
the paired curve (the lower actual arm is reversed only as a current).
The two tangent slopes lose their separation where q=0. This locates
the critical part of the paired overlap problem without declaring it
resolved or applying a reverse-time martingale identity.

Supporting versions: PSC ddaf3f6b138e1f3a59ef70a3fd73aac5aa059cdc;
SSC 2e89158b8558371a1dbb67d36855fbd4bcf57466; PEC
a0789b8439e843ff7a3b111e8f3dfe6a14e43966; SEB and WSC.
