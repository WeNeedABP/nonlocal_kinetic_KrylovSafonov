# Martingality alone does not transfer a fixed spacetime decoder

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **MTO27**, version 1.
Status: complete abstract diagnostic; independent audit requested.

This strengthens KTO's drift diagnostic only at the level of zero
predictable velocity drift. It deliberately does NOT have an absolutely
continuous time compensator, an increment-even mark density, or a full
stable lower row. Those missing properties are precisely what an actual
truncated-law argument must still use. No target counterexample is given.

## 1. Statement and the two rounding jumps

Let X_0=0 and let V_0 have an absolutely continuous law with finite
second moment, for example a Gaussian or an admissible natural eta
receiver with that moment. Fix kappa>0. There is a cadlag square
integrable martingale V_t on [0,1], with X_t=int_0^t V_s ds, such that

    sup_(s<=t)|V_s-V_0|<=C kappa t^4,
    sup_(s<=t)|X_s-s V_0|<=C kappa t^5,             (MTO1)
    [V]_t<=C kappa^2 t^8,

while its complete time-position occupation is carried by a Lebesgue
null Borel set. A countable sequence kappa_k->0 can use ONE common
null set. Thus zero velocity drift, a small total bracket and uniform
ballistic path convergence do not suffice for fixed-Borel occupation
transfer.

Write t_n=2^(-n), n>=1, h_n=t_n-t_(n+1)=t_n/2 and
u_n=t_(n+1)+h_n/2. Use the position and velocity lattices

    delta_x,n=kappa t_n^5,
    delta_v,n=kappa t_n^4.

For a real number z, let Q_delta(z,U) be unbiased random rounding to
the two adjacent points of delta Z, with U uniform and fresh. It obeys

    E[Q_delta(z,U)|z]=z,       |Q_delta(z,U)-z|<=delta.

Suppose the phase at t_(n+1) has been given. Until u_n keep V constant.
At u_n let z=X_(u_n-)+(t_n-u_n)V_(u_n-) be the predicted terminal
position under the current free flight. Make the centered velocity jump

    Delta V_(u_n)
       =[Q_(delta_x,n)(z,U_n)-z]/(t_n-u_n).          (MTO2)

Then keep V constant to t_n. The resulting position X_(t_n) is exactly
in delta_x,n Z. At t_n make the further centered jump

    Delta V_(t_n)=Q_(delta_v,n)(V_(t_n-),U'_n)-V_(t_n-). (MTO3)

Consequently V_(t_n) belongs to delta_v,n Z. Both conditional jump
means vanish, and

    |Delta V_(u_n)|<=4 kappa t_n^4,
    |Delta V_(t_n)|<=kappa t_n^4.                   (MTO4)

Neither X nor its kinetic continuity is changed at a velocity jump.

## 2. A genuine entrance at time zero

For finite N start with X_t=t V_0, V_t=V_0 through t_N, then carry
out stages n=N-1,...,1. After t_1 continue the last free flight.
All future uniforms are independent of the initial receiver. Every
finite construction is a martingale in the filtration containing V_0.

For a stage whose first jump has occurred by t, t_n<=4t/3.
The sum of its and all earlier deterministic bounds MTO4 is therefore
at most C kappa t^4, and the sum of their squares is at most
C kappa^2 t^8. The velocity and position bounds MTO1 follow uniformly
in N. These bounds give tightness of the joint initial variable and
the countable stage states; on every positive-time strip only finitely
many deterministic jump times occur.

Extract a diagonal weak limit of those states as N tends to infinity
and reconstruct the intervening free flights. The random-rounding
transition kernel is Feller: as z crosses a lattice boundary, its
probability on the adjacent point tends to zero and the distribution
tends to the boundary lattice point. The same is true for MTO2--3 as
kernels of the preceding phase. Thus the exact transitions and their
conditional-mean-zero property pass to the limit.

The bounds MTO1 ensure the limiting velocity tends to the declared
V_0 at zero and X_0=0. They also imply uniform integrability, since
|V_t|<=|V_0|+C kappa. The martingale identity passes first against
bounded continuous functions of finitely many past states, then by a
monotone-class argument to the generated filtration. Hence the limit
is an actual martingale, not merely a family of centered one-time
marginals. Its jump-square bound follows from the same deterministic
summable MTO4 estimates. It has no other changes of velocity.

## 3. One fixed null spacetime support

At every t_n the phase lies in the countable set
delta_x,n Z times delta_v,n Z. On [t_(n+1),u_n), each possible phase
therefore determines one affine position graph. At u_n, the preceding
phase and the rounded terminal position each have countably many
possible values, so the new velocity also has countably many values.
The second half of that stage is again a countable union of affine
graphs. The same holds after t_1.

Take the union of these graphs, their stage endpoints, and then the
union over a declared sequence kappa_k->0. This is ONE Borel subset
E of (0,1] times R with two-dimensional Lebesgue measure zero. Every
constructed occupation assigns it full strip mass. By contrast,
the ballistic law t V_0 has density t^(-1)rho_V(x/t) at each t>0
and assigns zero time-position mass to E. Uniform path convergence
therefore does not transfer this fixed Borel test.

## 4. Exact exclusions and the next genuine test

The predictable quadratic variation in this construction has atoms
at the deterministic rounding times. The centered two-point jumps
are generally asymmetric conditional on their sender. They are not
of the form q(t,x,v,w)|w|^(-1-sigma)dw dt with an even q, and no
positive lower mark density is present. The exact natural or original
truncated stable row has all of those additional constraints.

Replacing these rounds by symmetric, absolutely continuous mark laws
over short physical windows is a substantive missing construction.
It must retain fixed ellipticity contrast and account for every
uncontrolled lower-channel jump. The fact that SRS can produce a
singular terminal POSITION does not by itself quantize velocity or
preserve a spatial color over an interval. That distinction is not
removed by MTO.

The diagnostic therefore narrows the possible positive argument:
martingality alone is insufficient, and the actual time/mark structure
must be used. It does not prove failure for even stable martingales,
full time-position occupation under the native row, or the target.

Provenance: KTO27's complete source was read for the previous bounded
drift diagnostic; SRS `aa54c044fbf495b6b355afd07b5bd6f9cdceae55` was
read in full for the actual even stable terminal construction. The
unbiased focal/velocity rounding and zero-drift entrance construction
above are derived here. Root requested that the missing absolute-time
and mark-density structure be separated explicitly.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
