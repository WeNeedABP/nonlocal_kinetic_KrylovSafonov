# Independent audit of the quadratic density coordinate

Date: 2026-11-02. Auditor: /root/signed_current.
Candidate: `direct_quadratic_density_coordinate.md`, frozen Git blob
`45842a7f037c8b7756fa6b5d5f93bf071bce5f4f`.
The complete candidate and its stated QFD1--4 hypotheses in
`direct_quadratic_common_potential_flow_distortion.md` were read.

Verdict: **NO_GAP_FOUND in QDC1--3 under the stated buffered quadratic
common-potential and actual independent-channel premises.** This audit
does not supply the channel, coverage, or the interval-wide paid kinetic
derivative for the unrestricted problem.

## 1. Coefficient and time-coordinate identities

With rho=D^(-1/2), along the position direction at fixed center z,

    rho_t+partial_x(beta rho)
      =rho[-(D_t+beta D_x)/(2D)+beta_x].

QFD3.2 says D_t+beta D_x=2D beta_x-q_vv(beta), so this is exactly
rho q_vv(beta)/(2D). No center derivative has entered: D and rho are
independent of z precisely because F is quadratic in velocity.

For a fixed reference point x0 in the spatial interval,

    Y(t,x)=integral_(x0)^x rho(t,r)dr+eta(t)

has Y_x=rho and partial_x Y_t=rho_t. The choice
eta'=-rho(t,x0)beta(t,x0,0) gives

    G(t,Y(t,x0),z)=rho(t,x0)[beta(t,x0,z)-beta(t,x0,0)]
                  =2Bz/D(t,x0)^(3/2).

In particular no omitted time-dependent integration constant appears.
The reference formula is algebraically defined by the quadratic
coefficients even when the reference center is not itself used as a
physical path. Structural q_vv bounds are only invoked at buffered
physical velocities, as required in the candidate.

At fixed y, x=Y(t,.)^(-1)(y) is independent of z. Therefore

    G_y=(rho_t+partial_x(rho beta))/rho=q_vv(beta)/(2D),
    G_z=rho beta_z=2B/D^(3/2).

This verifies both derivative bounds and the bounded distortion of the
spatial coordinate. A Lipschitz assertion is local on the connected
buffered regions where these bounds hold; the parameter-flow argument
uses them only on the stipulated buffered paths and interpolations.

## 2. Borel centers and the two-mark parameter derivative

After fixing the residual center path and jump times, the center family
has the form z_a(t)=z_base(t)+a 1_[t1,t2)(t). This follows because the
second mark is w-a and the final center w is held fixed. Thus the first
mark has no direct effect on the center after t2, but its earlier
position displacement propagates until the terminal time.

Under the smooth quadratic coefficient hypotheses, the Caratheodory
equation y'=G(t,y,z_a(t)) can be differentiated with respect to a.
On a compact buffered parameter tube, local continuity of G_y,G_z and
boundedness of z_base justify the difference-quotient limit; the center
need only be Borel in time. The resulting linear equation is

    zeta'=G_y zeta+G_z 1_[t1,t2), zeta(0)=0.

Variation of constants gives QDC3.1, including the propagation from t2
to T. The positive bounds on G_z and the two-sided exponential bounds
on the propagator give QDC3.2. Neither differentiating the jump times
nor differentiating the Borel residual center path is required.

Returning to x multiplies the derivative by 1/rho(T,X_T), which lies
between sqrt(d0) and sqrt(d1). With the final center as the other
endpoint variable, the two-mark change of variables is triangular;
its relevant determinant is exactly this positive position derivative.

## 3. Conditional channel scope

The endpoint-density conclusion requires a real independent additive
center channel with a positive mark-density component, a positive
residual-good event, and coverage by the entire buffered first-mark
interval. These are explicit additional premises. The calculation
does not condition a state-dependent residual as if it remained
independent when the first mark changes.

The coordinate is common to all centers of this one potential. It is
not automatically common to two complementary potentials. General
velocity-dependent Hessians reintroduce the selected-velocity, jump,
and third-derivative terms identified in QFD6. No such terms occur in
the exact quadratic subclass audited here.
