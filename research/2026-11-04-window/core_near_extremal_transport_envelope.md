# Near-extremal transport curves with an original-row curvature budget

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: NET. Status: auxiliary deterministic contact construction;
independent audit requested. No endpoint coverage or occupation-density
claim is made.

Input: NED, core_native_extremal_receiver_damping.md, frozen
5bcb69b2ed326f6bc21c831ec5c039bf549c037c. The construction uses the same
original native equation. It is not a replacement of a martingale law.

## NET1. The global maximum and a velocity-quadratic envelope

Work on a fixed interval [0,H] with the confined field from NED,

    F=e W-epsilon Psi,      M(t)=sup_(x,v) F(t,x,v),
    T F+L_k F=f,            |f|<=a_0:=eta+C epsilon.         (NET1)

At first suppose all source and fixed-radius receiver compacts used
below are classical. The Borel far-tail and essential-source convention
is addressed in NET5.

Fix a velocity center c in R^d and a number B>0. Define

    H_B(t,x,c)=sup_v {F(t,x,v)-B|v-c|^2},
    A_B(t,x,c)=argmax_v {F(t,x,v)-B|v-c|^2},
    D(t,x,c)=M(t)-H_B(t,x,c)>=0.                            (NET2)

The polynomial envelope and quadratic penalty give nonempty compact
active sets. On compact source regions H_B is locally Lipschitz in
(t,x), with constants allowed to depend on the native classical field.
For any active v,

    0<=M(t)-F(t,x,v)<=D(t,x,c),
    B|v-c|^2<=D(t,x,c).                                    (NET3)

In particular a small envelope deficit controls the deviation of every
active physical velocity from the prescribed center.

## NET2. The favorable original-row curvature inequality

At an active velocity, comparison with v+w and v-w gives

    delta_w^2 F(t,x,v)<=2B|w|^2.

The global upper bound F<=M gives independently

    delta_w^2 F(t,x,v)<=2[M(t)-F(t,x,v)].

Consequently, writing q=1-sigma/2 in (0,1),

    P(t,x,v):=int (delta_w^2 F)_+ nu(dw)
                 <=C_(d,sigma) B^(sigma/2)D(t,x,c)^q.      (NET4)

To check the scale, split at |w|=sqrt(D/B). The small-mark integral
of B|w|^2 and the large-mark integral of D are both
C B^(sigma/2)D^(1-sigma/2). The D=0 case follows by monotone
limiting or directly from the two nonpositive bounds.

For a fixed receiving radius R, put

    N_R(t,x,v)=int_(|w|<=R)(delta_w^2 F)_- nu(dw).

The ORIGINAL native row, with its original ellipticity bounds, then
implies at every such active contact

    T F(t,x,v)
       >=(lambda/2)N_R(t,x,v)
           -C Lambda B^(sigma/2)D(t,x,c)^q-a_0.            (NET5)

Negative curvature outside R was only discarded, in the favorable
direction. No new occupation or operator has been introduced.

Keeping this maximizing velocity fixed for a short free flight gives
the right-directional envelope inequality

    liminf_(h down to 0)
      [H_B(t+h,x+h v,c)-H_B(t,x,c)]/h
       >=(lambda/2)N_R(t,x,v)
           -C Lambda B^(sigma/2)D(t,x,c)^q-a_0.            (NET6)

Indeed the same v is a valid competitor at the endpoint, so ordinary
Taylor expansion of F proves the inequality. This avoids assigning a
classical derivative to a nonsmooth envelope.

## NET3. A selected relaxed contact curve and its quantitative budget

Suppose the initial spatial point and center satisfy

    F(0,x_0,c)>=M(0)-delta_0.

Let A>0 be any upper bound for

    delta_0+sup_(0<=t<=H)[M(t)-M(0)]+a_0 H.                (NET7)

Choose

    B=A H^(-2/sigma).                                  (NET8)

There exists a Lipschitz spatial path x(t), x(0)=x_0, and a measurable
family of probability measures mu_t on active velocities, supported in

    A_B(t,x(t),c),

such that

    x'(t)=int v mu_t(dv)                 for almost every t,

and, with a structural C (depending on sigma,d,lambda,Lambda),

    sup_(t<=H) D(t,x(t),c)<=C A,                           (NET9)

    int_0^H int N_R(t,x(t),v)mu_t(dv)dt<=C A,              (NET10)

    |x(t)-x_0-tc|<=C H^(1/sigma)t.                        (NET11)

The same construction also pays the positive curvature:

    int_0^H int P(t,x(t),v)mu_t(dv)dt<=C A.                (NET12)

A relaxed velocity measure is stated deliberately. There need not be
one continuous maximizing-velocity selection. No arbitrary solution
of the convexified active-velocity inclusion is claimed to satisfy
these inequalities.

### Construction and passage

Take a fine deterministic time partition. At each left endpoint
choose an actual maximizing velocity v_j and make the next spatial
step by x_(j+1)=x_j+h_j v_j. NET6 has a uniform Taylor remainder
h_j omega(max h_j) on the compact region reached during the construction.
It gives the discrete inequality

    D_(j+1)+(lambda/2)sum_(i<=j)h_i N_R(t_i,x_i,v_i)
      <=D_0+M(t_(j+1))-M(0)+a_0 t_(j+1)
          +C B^(sigma/2)sum_(i<=j)h_i D_i^q
          +H omega(max h_i).                             (NET13)

For sufficiently fine meshes, NET7 bounds the first four terms by
A+o(1). The elementary Bihari bound gives

    D_j <= [ (A+o(1))^(sigma/2)
                       +C B^(sigma/2)t_j ]^(2/sigma).

By NET8 this is at most C A. NET3 then bounds every chosen velocity
by |c|+C H^(1/sigma), giving a compact spatial region and closing
the compactness bootstrap. If the native equation is only local,
choose its source cylinder large enough to contain this fixed region
and the active velocity compact before taking the mesh limit.

The polygonal paths have a uniformly convergent subsequence. The
occupation measures dt delta_(v_j) have a weak subsequential limit
dt mu_t. Continuity of H_B and the upper-closed active graph place
mu_t on the active set; integrating the polygonal velocities gives
the stated equation for x'. The finite-radius N_R is continuous on
the classical compact (the small marks use the bounded Hessian).
Thus NET13 passes to the limit. Equations NET9--10 follow, while
NET3 gives NET11. Finally NET4 and NET8 give NET12.

This proves existence of at least one such selected limit curve. The
construction preserves the scalar envelope inequality through the
limit, rather than assuming that every averaged active velocity
preserves it.

## NET4. Actual receiving-fiber information along the selected positions

The preceding curvature budget has an immediate common-receiver
consequence. Fix a compact velocity set K. The active velocities
in NET3 stay in a fixed compact, so choose R large enough that
K-v is contained in B_R for all of them. At an active source,

    int_K [M(t)-F(t,x,u)]du
      <=C_(K,c,H) D(t,x,c)
          +C_(K,c,H)int_(|w|<=R)|delta_w^2 F(t,x,v)|nu(dw). (NET14)

To see this, first use an even ball of receiving increments around v
large enough to cover K-v. Its average deficit is the source deficit
minus one half of the average centered difference. Nonnegativity
M-F>=0 permits restriction of that receiver ball to K, and nu has
a positive lower density on the fixed ball. The source deficit is
bounded by D through NET3.

Integrate NET14 against mu_t and then dt. Equations NET9--12 give

    int_0^H int_K [M(t)-F(t,x(t),u)]du dt
                                              <=C_(K,c,H) A. (NET15)

Thus the SELECTED spatial path has an almost constant high receiving
fiber, averaged in time, with a quantitative native-source payment.
The negative-sign construction gives the analogous low receiving
fiber. This consequence remains true even when the relaxed path's
instantaneous derivative is an average of several maximizing
velocities: the receiving set K is common to all of them.

For a native family, NED bounds M(t)-M(0) by
C_H epsilon+C_(epsilon,H)alpha+o_n(1). Whenever the initial receiver
at c has deficit of that order, A can be chosen of the same order.
The height and receiving budgets are therefore linear in this small
quantity; the fractional power in NET4 has not forced a worse power
after B is chosen according to NET8.

## NET5. Source conventions and localization

For a pointwise classical equation, NET5 is direct. If the source
bound is essential, choose a finite classical receiving radius

    R_0>=max(R,sqrt(D(t,x,c)/B))

at the contact, and use equation points tending to it. On |w|<=R_0
the centered differences are continuous; on the smallest marks the
local classical Hessian supplies domination. For the Borel exterior
retain only its possible positive contribution, bounded by twice
the global maximum gap. At the contact its integral is at most

    C D R_0^(-sigma)<=C B^(sigma/2)D^(1-sigma/2).

The D=0 case has zero exterior contribution. Passing the finite-radius
Pucci expression to the contact and using NET4 for its positive part
therefore proves NET5 without assuming continuity of the Borel tail.
Along the constructed path, D/B<=C H^(2/sigma), so ONE fixed R_0,
chosen also to cover the desired R, suffices for the whole construction.
This explicit radius choice was pointed out by /root/core_challenge.

This proves NET5 with any fixed classical negative-curvature radius
R, which is all NET10 and NET15 require.

The global polynomial tail and the confinement ensure that all
operators on the native finite compacts are integrable. The proof
does not replace Borel exterior values by smooth ones. Nor does it
differentiate k. All constants governing a chosen finite mesh's
Taylor remainder may depend on the classical realization; the mesh
is sent to zero BEFORE the native n or alpha limits.

## NET6. Why this is not contact-set volume or a signed-core payment

The family of selected paths as c varies has no proved uniformly
controlled spatial Jacobian. Maximizers can branch, and the Euler
limit need not be unique or continuously selectable in c. The
ballistic tube estimate NET11 gives location control, not a density
lower bound or coverage of every point in that tube.

Even in one position dimension, forcing a high and a low selected
path to cross only produces a meeting time. Their receiving errors
are paid in ordinary dt; a collision time is a different trace and
can lie in the exceptional set. Averaging over a short near-meeting
interval costs the inverse interval length, which must be kept in
any comparison with a logarithmic sharp-modulus gain.

Finally the relaxed contact curve is not the actual finite-core law
in SCG/CSL, and its velocity measure is not a jump compensator.
NET15 cannot be inserted into J under that other occupation.

What has been gained is an explicit transport/source interface after
NED: near-extremal receiving fibers can be followed along a prescribed
ballistic direction with linear height and curvature loss. What
remains is a genuine contact-volume, parameter-Jacobian, collision-trace,
or signed-dual estimate that couples the high and low families.
