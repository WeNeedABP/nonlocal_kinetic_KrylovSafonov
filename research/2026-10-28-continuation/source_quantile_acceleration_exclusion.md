# Finite total quantile acceleration excludes an AC whole velocity graph

Date: 2026-10-28. Author: /root/source_geometry.
Status: conditional actual-source exclusion; independent audit requested.
The finite directional-variation premise is NOT derived from the original
kernel assumptions. The unrestricted target remains open.

## QAE1. Precise additional premise

Use the actual finite-second-moment setting of PLD:
`source_partial_legendre_pressure_defect.md`, frozen source
4117388d323db5f3274ecb4916f9ffb25daebeec, independently audited in
`source_partial_legendre_pressure_defect_audit.md`,
2d7f43a3e4eb57de6e4df27d89b6b498bea619df.

Suppose in addition that V is an increment-even bounded-jump stable
martingale: its predictable kernel is bounded above and below by positive
multiples of |w|^(-1-sigma) on 0<|w|<=R, is zero outside that retained
radius, and has zero symmetric-truncation drift. Here 0<sigma<2 and
R>0. The projected WHOLE spacetime occupation is assumed to have density
rho. No spatial density bound or regularity of the coefficients is used.

Let Z(t,p) be the position quantile, u=partial_t Z its L2 time derivative,
and nu=-partial_tt integral_0^p Z(t,a)da the positive PLD defect.
Assume that on some nonempty open time interval J compactly contained
in (0,T), the distribution

    partial_t u=-partial_p nu

is a signed Radon measure with

    |partial_t u|(J x (0,1))<infinity.              (QAE1.1)

Then the actual WHOLE law cannot satisfy V=b(t,X) for a Borel b on a
dt times probability full set throughout J.

The variation in (QAE1.1) covers the ENTIRE mass interval. Merely local
finiteness on each compact subinterval of (0,1) is not substituted for
this total bound. The condition is a property of the canonical quantile
velocity, not the variation of V along original individual paths.

## QAE2. A common singular time carrier

Assume the whole-graph premise for a contradiction. PLD1--4 give

    nu singular with respect to dt dp.

Apply PLD5 to nu and partial_p nu on a countable exhaustion of
J x (0,1). The union of the resulting null time sets is one Lebesgue-null
set N in J carrying both nu and partial_p nu. Hence

    D_t u is carried by N x (0,1).                 (QAE2.1)

The global total-variation assumption makes this a finite directional
BV derivative on the whole mass strip. No momentum or source equation
has been restricted to N or to a singular physical measure component.
Only the independently proved measure-theoretic statement PLD5 is used.

## QAE3. Convex entropy of the quantile has only singular time variation

Take eta(v)=sqrt(1+v^2). It is smooth, strictly convex, and 1-Lipschitz.
Directional BV slicing and the ordinary one-dimensional BV composition
inequality imply

    |D_t eta(u)| <= |D_t u|                       (QAE3.1)

as measures on J x (0,1). One may verify this by disintegrating the
finite directional variation in p, applying the scalar BV inequality
on almost every time slice, and integrating. Equivalently, time
mollification proves the inequality first on rectangles and then gives
the measure inequality by lower semicontinuity. In particular its
support in the measure sense remains N x (0,1).

The finite bound in (QAE1.1) permits integration over ALL p with no
unpaid boundary variation. Thus the distributional derivative of

    H(t)=integral_0^1 eta(u(t,p))dp

is a finite signed measure carried by N. By quantile push-forward and
the whole-graph identity, H(t)=E eta(V_t) for almost every t. Consequently

    D_t E eta(V_t) is singular with respect to dt on J.     (QAE3.2)

The same reasoning works for any Lipschitz entropy. Strict convexity
is used only in the actual source step next.

## QAE4. The retained actual stable source contradicts that singularity

The original martingale Ito formula gives

    D_t E eta(V_t)=q_eta(t)dt,
    q_eta(t)=E integral_(|w|<=R)
       [eta(V_(t-)+w)-eta(V_(t-))-eta'(V_(t-))w]K_t(w)dw.
                                                        (QAE4.1)

The source is finite and integrable: eta'' is bounded and
integral_(|w|<=R) w^2 |w|^(-1-sigma)dw<infinity. The Lipschitz growth
of eta and the finite second moment justify the endpoint expectations
and the compensated martingale formula.

For every finite v, strict convexity makes the centered second
difference positive for every nonzero w. Retaining any fixed annulus
strictly inside (0,R) and using the stable lower bound therefore gives
q_eta(t)>0 for almost every t. There is no need for a uniform positive
lower bound independent of v. Thus (QAE4.1) is a nonzero absolutely
continuous measure on every nonempty time interval. This contradicts
(QAE3.2), proving QAE1.

All source terms here belong to the original actual law. No reset,
future conditioning, or restriction of a PDE to a measure component
is used.

## QAE5. What is and is not paid

PLD identified an exact positive defect and its AC pressure density.
QAE shows that ONE precise additional estimate on that defect would
already exclude an AC whole monokinetic stable law. It is not necessary
to prove a full weighted pressureless entropy-rectifiability theorem
if (QAE1.1) can instead be obtained.

For sigma<1 the retained original velocity has finite expected pathwise
variation under standard finite initial data, but this does not imply
(QAE1.1). The canonical quantile can change which original trajectories
occupy a mass rank. That reordering variation is the remaining issue.
Physical weighted entropy production bounds have likewise not been
legally converted to (QAE1.1).

Local mass-strip bounds without a finite total bound cannot be silently
passed to all p: signed singular derivative measures can have an AC
distributional limit when their variations are unbounded near p=0 or
p=1. The total variation requirement was chosen exactly to avoid this
unpaid limit.

Finally, LSP's immutable binary spatial tag does not imply the whole
velocity graph assumed here, and spatial AC itself remains conditional
in this route. QAE is an auxiliary proper-class exclusion, not a
resolution of the saved all-kernel Holder problem.
