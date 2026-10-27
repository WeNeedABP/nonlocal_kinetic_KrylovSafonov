# Repeated grid focusing defeats occupation overlap in the relaxed center-control class

Date: 2026-10-26. Author/reconstructor:
`/root/alternative_analysis/flatness_independent`.
Status: auxiliary control counterexample, author checked; independent
audit requested. The repeated-lattice carrier argument was proposed by
`/root/alternative_analysis`; this author independently checked its
causal construction, Gaussian failure bound and occupation comparison.

Input: SCC4's terminal grid focusing in
`stochastic_center_quadratic_cost_and_terminal_gap_20261026b.md`.
This note concerns ONLY the relaxed dynamics with arbitrary bounded
adapted spatial controls. It does not construct a target kinetic
solution, an original even-kernel receiver, or an exact envelope-gradient
feedback. Its conclusion strengthens the relaxed TERMINAL obstruction
to one on a FIXED physical-time observation window.

## SCO1. Dynamics and a common bounded center

Fix d>=1, T>0, nu>0 and rho>0. Let

    C_t=C_0+sqrt(2nu)B_t

until the first exit from an admitted center ball, and freeze it there.
The initial center lies inside the ball. In particular |C_t|<=C_* for
a fixed C_*. The same center process may be used for both populations.
Neither population's spatial control affects it. For i=0,1 use

    X_i'(t)=-C_t+u_i(t),   |u_i(t)|<=rho.             (SCO1.1)

Controls are bounded, causal and progressively measurable. They may
use their own stored past record. Any fixed initial positions are
allowed, including the SAME initial position for both populations.
If a spatial comparison domain is required, choose initial margins
larger than (C_*+rho)T; then every controlled path stays inside it.

## SCO2. A finite, explicit repeated control

Take an even integer N>=4, delta=T/N, t_j=j delta, and

    ell=rho delta/(2sqrt(d)),
    Lambda_0=ell Z^d,
    Lambda_1=ell Z^d+(ell/2)e_1.                     (SCO2.1)

At time t_j observe X_i(t_j),C_(t_j). Select a nearest point
G_(i,j+1) in Lambda_i to X_i(t_j)-delta C_(t_j), using a fixed Borel
tie-breaking convention. On [t_j,t_(j+1)) use

    u_i(t)=projection_(B_rho)
             [(G_(i,j+1)-X_i(t_j))/delta+C_t].        (SCO2.2)

This uses no future Brownian increment or future observation time.
The target and initial state of the interval are stored at t_j.
Equation (SCO1.1) then has the explicit integral solution on that
interval, and the procedure recursively constructs the entire path.
The Euclidean nearest-point estimate gives

    |(G_(i,j+1)-X_i(t_j))/delta+C_(t_j)|<=rho/4.

Define the common center event

    E_j={sup_(t_j<=t<=t_(j+1))|C_t-C_(t_j)|<=rho/2}.

On E_j the projection in (SCO2.2) is inactive for BOTH populations.
Therefore

    X_i(t_j+theta delta)
       =(1-theta)X_i(t_j)+theta G_(i,j+1),  0<=theta<=1. (SCO2.3)

In particular X_i(t_(j+1)) is exactly in Lambda_i. On the event
E=intersection_(j<N) E_j, every segment after the first has BOTH
endpoints in that same fixed lattice.

For the stopped/frozen Brownian center, conditional on the past at
t_j its future displacement until freezing is bounded by the supremum
of the fresh unrestricted Brownian increment. The usual coordinate
reflection bound thus gives constants depending only on d with

    P(E_j^c|F_(t_j))<=C_d exp[-c_d rho^2/(nu delta)].

Consequently

    P(E^c)<=epsilon_N
       :=min(1,C_d N exp[-c_d rho^2 N/(nu T)]) ->0.   (SCO2.4)

No independence of the events E_j is required. The estimate is
uniform in the two starting positions and in all preceding targets.
The same proof works for independent centers by adding a factor two.

## SCO3. Deterministic spacetime carriers with zero intersection time

Use the fixed observation window J=[T/2,T]. For j>=N/2 and
t=t_j+theta delta in the j-th interval, define deterministic sets

    A_(0,N)={ (t,x): x=ell(k+theta n),
                        k,n in Z^d, j>=N/2 },
    A_(1,N)={ (t,x): x=ell(k+theta n)+(ell/2)e_1,
                        k,n in Z^d, j>=N/2 }.       (SCO3.1)

Use half-open time intervals to remove duplicate endpoint notation.
These are Borel countable unions of affine spacetime line segments.
On E, (t,X_i(t)) belongs to A_(i,N) for every t in J, apart from
irrelevant interval endpoint conventions. The first cycle has ended
long before J begins.

If a point belongs to both carriers at a time with fraction theta,
its first coordinate satisfies

    integer+theta integer=1/2.

The second integer cannot be zero. Thus theta is in a countable set
of rational numbers. For each interval, and hence on all of J, the
intersection of the carriers occurs only at countably many physical
times. In particular EVERY time-integrated occupation measure assigns
zero mass to that intersection. No spatial density assumption is used.

Let the raw time-visible occupation measures be

    mu_(i,N)(D)=E int_J 1_((t,X_i(t)) in D)dt.

Both have total mass |J|. By (SCO2.4),

    mu_(i,N)(A_(i,N)^c)<=|J|epsilon_N.

For any common submeasure m of the two occupations, split its mass
over A_(0,N) and its complement. The carrier intersection is
time-null, so

    ||mu_(0,N) wedge mu_(1,N)||
      <=mu_(0,N)(A_(0,N)^c)+mu_(1,N)(A_(1,N)^c)
      <=2|J|epsilon_N ->0.                          (SCO3.2)

After division by |J| this is the same vanishing overlap statement
for normalized fixed-window occupations. Thus no structural positive
common-part bound can hold uniformly over this relaxed bounded-control
class, even with a common center Brownian motion and identical starts.

## SCO4. An independent observation clock does not repair it

Let S be independent of all center noises and controllers, with any
absolutely continuous distribution supported in J. It may instead be
an independent exponential clock conditioned to fall in J. The
controllers above do not know S and do not react to its realized value.

On E, (S,X_i(S)) lies in A_(i,N). The countable intersection times
have probability zero because S has a density. Therefore their
time-visible probability laws satisfy

    ||Law(S,X_0(S)) wedge Law(S,X_1(S))||<=2epsilon_N. (SCO4.1)

Independence gives P(E^c|S in J)=P(E^c) when conditioning is used.
For an unconditioned exponential clock observed before T, the same
bound applies to its restriction to J, multiplied by P(S in J).
Thus making the observation time random and unknown to the controls
does not supply the missing overlap in this relaxed class.

## SCO5. Scope relative to the research problem

Every control here is bounded by rho. The failure estimate tends to
zero for each fixed rho>0, however small. Along rho decreasing to
zero, one may choose a finite N(rho) sufficiently large so that the
same conclusion holds. The lattice mesh and number of control
updates then change; no uniform variation or regularity bound on the
spatial controls is asserted.

This is stronger than a single terminal focus: the observation window
J has fixed positive length and physical time remains visible.
Nevertheless it concerns the ARTIFICIAL spatial-control relaxation
of the stochastic-center comparison. Original kinetic paths have
X'=-V and no arbitrary additive spatial control. Actual upper/lower
envelopes also have an exact center-gradient coupling and common
solution compatibility not imposed here. The construction does not
show that its controls arise from those envelopes or from an admitted
classical solution.

Accordingly it closes one proposed generic-observability shortcut,
not the target problem: neither terminal nor fixed-window occupation
overlap is automatic after replacing the exact envelope dynamics by
arbitrary bounded spatial controls. A positive continuation must use
additional original-equation or exact-gradient structure.
