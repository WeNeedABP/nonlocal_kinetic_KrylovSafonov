# Subcritical density integrability does not by itself renormalize CDF rank

Date: 2026-10-28. Author: /root/label_rigidity.
Status: exact free-law diagnostic, not a stable-comparable counterexample.

## CFO1. A focusing kinetic martingale with integrable densities

Fix an interior time t* and let U have the standard Gaussian density q
on R, with cumulative G. Set

    V_t=U,  X_t=(t-t*)U.

This is an actual continuous-position kinetic law with a constant
square-integrable velocity martingale and all velocity moments. It has
zero jump source, so it violates the stable lower bound. Write h=t-t*.
For h!=0 its spatial mass and momentum densities are

    rho(t,x)=|h|^(-1) q(x/h),
    j(t,x)=(x/h) rho(t,x).

For every 1<=p<2, both densities belong locally to Lp even across t*:
their spatial pth-power integrals are bounded by constants times
|h|^(1-p), which is time-integrable. They also belong to LlogL. For
example, boundedness of q gives

    integral rho log(1+rho) dx
       <=log(1+||q||_infinity/|h|),

whose time integral is finite; the same argument uses boundedness of
u*q(u) and its finite L1 norm for the absolute momentum density.
Mass and momentum satisfy their exact zero-divergence equations.

The CDF rank on the actual path is nevertheless

    F(t,X_t)=1-G(U),  t<t*,
    F(t,X_t)=G(U),    t>t*.

It has a nonzero jump with probability one. No continuous, hence no
absolutely continuous, version agrees with it at almost every time.
The spacetime density at the single focus time is irrelevant to Lp or
LlogL occupation norms; the actual spatial law there is delta_0.

## CFO2. An immutable, everywhere interlaced binary tag can be added

Choose a Borel A subset R such that A and its complement have positive
Lebesgue measure in every nonempty open interval, and A differs in
positive measure from its reflection. Such an A is elementary to build:
first assign a positive-measure nowhere-dense compact K subset (1,2)
to A and -K to its complement. Enumerate rational intervals and
recursively place two disjoint positive-measure nowhere-dense compact
sets in each, avoiding the finitely many earlier sets; assign one to A
and the other to its complement. Let A be the union of its assigned sets.

Set I_tag=1_A(U). Both tag probabilities are positive. For t!=t*,

    I_tag=chi(t,X_t),  chi(t,x)=1_A(x/(t-t*)).

Define chi arbitrarily at t*. This is one Borel exact dt-visible label.
Both tagged spatial laws have full support at every nonfocus time.
Their rank densities before and after the focus are respectively

    theta_-(m)=1_A(G^(-1)(1-m)),
    theta_+(m)=1_A(G^(-1)(m)),

and differ on a positive-measure set. Thus even the frozen tagged-rank
conclusion of CBL2 fails if its L2 commutator payment is replaced merely
by membership of rho,j in every Lp with p<2, or by LlogL integrability.

## CFO3. Which actual-law inputs remain available

This example has a deterministic-time spatial atom and zero velocity
quadratic production. Both properties are forbidden in the target's
actual stable class: MRE excludes terminal atoms, and the bounded-jump
source is uniformly positive. It does not show failure of a CDF argument
that genuinely uses either of those additional facts.

In particular, atomlessness at every deterministic time plus continuity
of X makes the actual CDF jointly continuous (weak continuity of the
one-time laws together with a nonatomic limiting CDF). Whether that
continuity, together with the stable source, can pay the CDF commutator
below L2 is still open here. The diagnostic isolates why density
integrability and the first two current equations alone cannot do so.
