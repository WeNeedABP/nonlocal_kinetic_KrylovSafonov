# A smooth mass-only kinetic envelope gives no gain above L2 in d>=2

Date: 2026-10-25. Author: `/root/phase_selection/audit_pas`.
Status: complete auxiliary counterexample, self-checked; separate review
requested. Requested by `/root/radial_physical_entropy` after the DDR audit.

This tests a proposed weakening of the abstract positive-envelope lemma.
It is not a counterexample to the original kinetic equation or to PEG,
MPG, or DDR with their actual hypotheses.

## MEO1. The proposed weakening fails

For every spatial dimension d>=2 and every 0<s<1, there are smooth
nonnegative functions f_epsilon,g_epsilon on
[0,1] times R_x^d times R_v^d such that

    0<=f_epsilon<=g_epsilon,
    sup_epsilon ||f_epsilon||_(L-infinity_t L2_(x,v))<infinity,
    sup_epsilon ||f_epsilon||_(L2_(t,x)H_v^s)<infinity,
    sup_epsilon ||g_epsilon||_(L-infinity_t L1_(x,v))<infinity,
    T g_epsilon=0,

and all functions have support in one fixed bounded phase region.
Nevertheless, for every p>2,

    ||f_epsilon||_(Lp((0,1) times R_x^d times B_1))
                                      tends to infinity.

In particular even an identically zero H_v^(-2) transport source does
not supply a gain. The envelope has smooth endpoint traces with controlled
L1 norms; their L2 norms are not uniformly bounded. A separate uniform
L2 trace hypothesis is not included in the proposed weakening and is
not refuted by this example.

## MEO2. Explicit smooth construction

Choose fixed nonzero nonnegative functions

    phi,psi in C_c^infinity(B_1),     0<=phi<=1,
    chi in C_c^infinity(B_3),         chi>=1 on B_2.

For 0<epsilon<1/4 put A_epsilon=epsilon^(-d/2), and define

    f_epsilon(t,x,v)=A_epsilon phi(x/epsilon)psi(v),

    g_epsilon(t,x,v)
       =A_epsilon psi(v)/(2epsilon)
          integral_(-epsilon)^(1+epsilon)
             chi((x+(r-t)v)/epsilon)dr.                (MEO2.1)

The integration variable r is only a deterministic parameter. Every
function in this formula is smooth for each fixed positive epsilon.
Their velocity support is contained in B_1. If the integrand defining
g is nonzero, then

    |x|<=|r-t||v|+3epsilon
        <=1+4epsilon<=2,

so g is supported in B_2 times B_1 throughout the stated time interval.
The lower function is supported in B_epsilon times B_1.

Whenever f is positive, |x|<epsilon and |v|<1. For every
r in [t-epsilon,t+epsilon], a subinterval of the integration range,

    |x+(r-t)v|<2epsilon.

Thus chi is at least one over a subinterval of length 2epsilon,
and g_epsilon>=A_epsilon psi(v)>=f_epsilon. Outside that lower
support the domination is immediate from nonnegativity.

For each fixed r, the two transport derivatives cancel exactly:

    (partial_t+v dot grad_x)
        chi((x+(r-t)v)/epsilon)=0.

Therefore T g_epsilon=0 pointwise. Equivalently,
g_epsilon(t,x,v)=g_epsilon(0,x-tv,v) is an exact free-transport
solution, with no source or defect measure.

## MEO3. Uniform mass and energy, but divergent higher norms

The lower-function L2 and velocity Sobolev norms are exactly

    ||f_epsilon(t)||_2²
        =||phi||_2²||psi||_2²,

    ||f_epsilon||_(L2_(t,x)H_v^s)²
        =||phi||_2²||psi||_(H^s)²,

because the time interval has length one and
A_epsilon² epsilon^d=1. Thus the extra L-infinity_t L2 control on f
does not prevent the example; no time spikes are being used.

By Tonelli and translation in x, the envelope mass is independent
of t and equals

    ||g_epsilon(t)||_1
       =(1+2epsilon)/2
            epsilon^(d/2-1)||psi||_1||chi||_1.          (MEO3.1)

For d=2 this is uniformly bounded away from infinity; for d>2 it
even tends to zero. If a probability envelope is desired, first
multiply both f and g by a fixed small constant so that the masses
in MEO3.1 are at most one, and then divide g alone by its constant-in-time
mass. This preserves domination, exact free transport, smoothness,
and phase support while making its mass exactly one. The fixed scaling
of f does not affect the divergence below.

For every finite p>2,

    ||f_epsilon||_p
       =epsilon^(d/p-d/2)||phi||_p||psi||_p
                                             tends to infinity. (MEO3.2)

Its supremum norm diverges as well. This proves MEO1 for all p>2,
with uniform bounds on every listed input norm and a zero transport
source in every negative velocity Sobolev order.

## MEO4. Geometric mechanism and scope

The envelope supplies the high lower value near the spatial origin at
every time by placing mass along the free-flight segment for each
velocity. The cost of its initial spatial tube is of order
epsilon^(d-1), while the amplitude required to normalize the lower
function's L2 norm is epsilon^(-d/2). Their product is bounded precisely
for d>=2 in this construction. The time-average formula in MEO2.1
makes this observation smooth and exact, without a nonsmooth distance
function or an appeal to a generalized flow.

For d=1, the same envelope mass behaves like epsilon^(-1/2) and is
not uniformly bounded. This note does not settle the analogous
one-dimensional weakening. The counterexample in d=2 already refutes
an all-dimensional replacement of the L2 envelope hypothesis by mass
control alone.

The lower function is not required to solve a kinetic diffusion equation,
and none is asserted. It meets the abstract energy and domination
hypotheses being tested. Thus this is a precise obstruction to that
particular abstract positive-envelope extension, not an admissible
stable-kernel solution counterexample and not a failure of the audited
PEG/DDR mechanisms with their stronger envelope bounds.
