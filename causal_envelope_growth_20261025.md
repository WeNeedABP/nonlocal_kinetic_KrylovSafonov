# Positive growth and forward-cone facts for causal concave envelopes

Version CEG1, 2026-10-25. Author: `/root/compactness_rigidity`.
**Complete auxiliary lemmas, author-checked.** These do not establish the
finite-Lp geometric estimate requested in the last section.

Let Omega be a bounded spatial domain and R>0. Let Gamma be continuous
on [0,T] times closure(Omega) times closure(B_R), classical in the
interior, nonnegative, and concave in v. Assume

    S:=T Gamma=Gamma_t+v dot grad_x Gamma>=0,
    H:=-D_v^2 Gamma>=0,
    D:=S det H,

and zero initial, spatial-boundary, and velocity-boundary values.
Smoothness here is sufficient for the elementary maximum-principle
arguments below; no nonsmooth determinant convention is presumed.

## CEG1 — Inflow-zero plus nonnegative concavity gives full spatial zero

If only the ordinary kinetic inflow trace is stated on a smooth spatial
boundary point x, it gives Gamma(t,x,v)=0 for the open half-ball
v dot n(x)<0. A nonnegative concave continuous function on B_R which
vanishes at an interior point is identically zero: for any y, extend
the segment from y through that zero point to another interior point,
and apply concavity and nonnegativity. Thus at such a spatial boundary
point the whole velocity fiber vanishes. This observation applies
when those continuous traces are available; it is not a trace theorem
for rough envelopes.

## CEG2 — A high fiber creates a full-phase forward cone

If g>=0 is concave on B_R and g(v0)>=m, then

    g(w)>=m/4 for every |w|<=R/2.                  (CEG2.1)

Indeed extend the segment from v0 through w until it first hits the
velocity boundary at b. The remaining distance |b-w| is at least R/2,
while |b-v0|<=2R. Writing w=theta v0+(1-theta)b gives theta>=1/4;
concavity proves the bound. Boundary points follow by continuity.

Suppose Gamma(t0,x0,v0)>=m. For every admissible tau>0 and
v in B_(R/2), causal monotonicity along the forward characteristic gives

    Gamma(t0+tau,x0+tau v,v)>=m/4.

Applying CEG2.1 to the receiving velocity fiber yields

    Gamma(t0+tau,x,w)>=m/16

for every x in x0+tau B_(R/2) and every w in B_(R/2), provided the
characteristic segment remains in the spatial domain.               (CEG2.2)

For a spatial ball, if the full spatial boundary trace is zero and the
causal inequality holds through time t0+delta, positivity also forces
all these segments to remain inside for 0<tau<=delta. Otherwise the
first exit of a segment would have positive Gamma, contradicting its
zero boundary value. Thus the corresponding forward cone is present
without an additional spatial-margin assumption in that setting.

Consequently, if delta units of future time are available, the
projected spacetime superlevel set has measure at least

    |B_1|(R/2)^d integral_(delta/2)^delta tau^d d tau,

and the full-phase superlevel set has an additional factor |B_(R/2)|.
This is a lower bound on values of Gamma, not on D.

## CEG3 — A universal L-infinity growth barrier for the product

Put

    psi_R(v)=sqrt(1-|v|^2/R^2).

It is positive and strictly concave in B_R and vanishes continuously
on the velocity boundary. Direct radial differentiation gives

    det(-D_v^2 psi_R)=R^(-2d) psi_R^(-d-2),
    psi_R det(-D_v^2 psi_R)
                         =R^(-2d) psi_R^(-d-1)>=R^(-2d). (CEG3.1)

Let a in [0,T), and suppose Gamma(a,x,v)<=M_a. If D<=D0 everywhere
in the subsequent classical cylinder, then

    Gamma(t,x,v)
      <=M_a+[(d+1)R^(2d)D0(t-a)]^(1/(d+1))psi_R(v).
                                                               (CEG3.2)

For D0=0 the second term is zero. In particular, with zero initial data,

    sup Gamma(t)<= [(d+1)R^(2d)D0 t]^(1/(d+1)).     (CEG3.3)

Proof: choose D1>D0 and compare with
B=M_a+A(t)psi_R, A(t)=[(d+1)R^(2d)D1(t-a)]^(1/(d+1)).
At a positive maximum of Gamma-B in the closed past cylinder, the
contact is interior in x,v and has t>a. Its one-sided terminal time
derivative and spatial derivatives give

    T Gamma>=B_t=A'psi_R,
    -D_v^2 Gamma>=A(-D_v^2 psi_R).

The determinant is monotone on positive semidefinite matrices. Hence
at that point D>=A'A^d psi_R det(-D_v^2 psi_R)>=D1, a contradiction.
The barrier need not have bounded derivatives at |v|=R because every
positive comparison contact is interior. Let D1 decrease to D0.
A harmless positive initial offset gives the usual limiting argument
at t=a if desired.

The same proof works with a continuous time-dependent bound D<=d(t),
replacing D0(t-a) by integral_a^t d(s)ds. For a merely essential bound,
one needs the corresponding continuous or viscosity extension of the
product inequality before applying this pointwise comparison; it is
not silently evaluated at an exceptional contact.

## CEG4 — Bounded product plus height forces a macroscopic high-value set

Assume R=1, D<=1, and sup Gamma(t*)>=1. CEG3.3 first implies
 t*>=1/(d+1). Set

    delta=2^(-d-1)/(d+1).

Applying CEG3.2 on [t*-delta,t*] shows

    sup Gamma(t*-delta)>=1/2.

Choose points approaching that earlier supremum and apply CEG2.2
for tau in [delta/2,delta]. Letting their height error tend to zero
shows that Gamma has a full-phase superlevel set of fixed positive
measure at level arbitrarily below 1/32. The constants depend only
on d and the fixed velocity/spatial geometry. For a spatial ball,
the required characteristic cone stays in the domain by CEG2.

Thus the fast terminal burst in CCE4 cannot retain height one while
also normalizing D<=1: a fixed portion of the height must already
exist a fixed time earlier, and causal concavity then spreads it to
a full-phase cone. This statement does not yet force a lower bound
on the integral of D; D can vanish along causal continuation regions.

## CEG5 — Nearly lossless steering with a positive time gap

The following refinement was independently supplied by
`/root/backward_coupling`; its two-step geometry is checked here.
Fix an interior margin mu>0 and |v|<=R-mu. For h>0 put

    y=x+h v+delta_x, w=v+delta_v,
    a=v+2 delta_x/h.

Assume |delta_v|+2|delta_x|/h<=mu/4 and that the two characteristic
segments below stay in the domain. A nonnegative concave g satisfies

    g(b)>= [1-|b-a|/mu_0]g(a)

whenever a,b have margin at least mu_0 and |b-a|<mu_0: extend the ray
from a through b to the velocity boundary, whose distance from a is
at least mu_0, and use the same chord calculation as CEG2. Applying
this with margin mu/2 first at the future fiber to move from w to a,
and then at the middle fiber to move from a to v, gives

    Gamma(t+h,y,w)
       >= [1-C_mu(|delta_v|+|delta_x|/h)] Gamma(t,x,v).
                                                               (CEG5.1)

Indeed backward free motion by h/2 at velocity a lands at

    y-(h/2)a=x+(h/2)v,

and a second backward free motion by h/2 at velocity v lands exactly
at x. The two concavity probabilities are at least
1-2|w-a|/mu and 1-2|a-v|/mu; their product is at least one minus the
sum of those losses. Causal monotonicity supplies the two free-motion
inequalities. This is a deterministic two-chord argument, not an
assertion that the kinetic equation has a freely selectable velocity
law. It yields a one-sided, nearly lossless comparison with a positive
time gap; it gives no upper bound on creation during that gap.

## Open geometric obligation

The desired stronger estimate would control the height by a finite
Lq norm of D, or preferably by a projected Lp norm of

    J(t,x)=integral_(B_R) D(t,x,v)dv.

CEG3 gives only an L-infinity/time-integrated-L-infinity bound.
CEG4 controls the measure of a high-value set, not the product measure
needed to create it. The missing step is precisely a quantitative
creation-cost estimate that cannot be replaced by forward propagation
alone. No finite-q geometric maximum principle, no lower bound for
integral D under D<=1 and height one, and no target Holder estimate
is claimed in this note.
