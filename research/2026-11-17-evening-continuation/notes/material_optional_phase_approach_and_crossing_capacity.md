# Optional phase-approach capacity and the one-dimensional crossing gate

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **OCC28**, version 2.
Status: exact native stopping-time inequality and a conditional coupling
criterion. No successful full-law phase coupling is constructed here.

This note uses the bounded shifted hinges to identify precisely what a
one-dimensional crossing argument would still have to prove. Optional
sampling already pays the feature deficits at the crossing. The missing
step is a genuine full-law continuation that brings the TWO PHASES together,
not merely a crossing of their continuous position coordinates.

## 1. One actual native law, two original colors, and admissible coupling

Use the exact BSH28 outward-row construction on its fixed classical strip
[0,H], with the same deterministic fields W_j and B_j, one fixed
0<delta<1/3, and

    a_0=(delta-W_j-B_j)_+,
    a_1=(W_j-1-B_j+delta)_+.

The actual kinetic-box stop is retained, with true receiving values a_i=0.
BSH proves globally 0<=a_i<=delta, a_0 a_1=0, B_j>=0, and that each
stopped a_i process is a bounded submartingale under this one actual row.
The stronger SAC drift may be retained but is not needed below.

Take the original low-bit conditional path law for copy 0 and the original
high-bit conditional path law for copy 1. Their original color masses are
fixed and positive; conditioning at birth changes only the initial laws.
Use their independent product, or any OTHER explicitly constructed
coadapted coupling under which both stopped hinge processes remain
submartingales in the JOINT filtration. An arbitrary anticipative coupling
of terminal marginals is not sufficient for the optional argument.

Write tau_i for the two true box exits, Z_i=(X_i,V_i), and

    D_i(t)=delta-a_i(t wedge tau_i,Z_i(t wedge tau_i)).

Then each D_i is a bounded nonnegative supermartingale and

    E[D_0(0)+D_1(0)]<=C_H alpha+e_j,                 (OCC1)

where e_j tends to zero at fixed alpha. All constants include the two
unchanged initial conditional masses. The paired process is not stopped
by a newly normalized survivor law.

Inside the classical box, the original sharp same-time modulus is

    |W_j(t,z)-W_j(t,z')|
       <=(1+C alpha) rho_0(z,z')^alpha+e_j',

    rho_0(z,z')=(|v-v'|^8+|x-x'|^(8/(1+sigma)))^(1/8). (OCC2)

Here e_j' also tends to zero at fixed alpha. The kinetic boxes lie inside
the domain where this comparison is legal.

## 2. Exact phase-approach stopping estimate

For 0<r<1 define

    g_(alpha,j)(r)
      =min(delta, [1-(1+C alpha)r^alpha-e_j']_+).      (OCC3)

At any common physical time before both exits, if rho_0(Z_0,Z_1)<=r,
then

    D_0+D_1>=g_(alpha,j)(r).                         (OCC4)

Proof: if either own hinge is zero, its D_i equals delta and OCC4
holds by the explicit minimum in OCC3. Otherwise both hinges are active,
and their exact definitions, with B_j>=0, give

    W_j(Z_0)<=delta-a_0(Z_0)=D_0,
    W_j(Z_1)>=1-[delta-a_1(Z_1)]=1-D_1.

Subtract and use OCC2. The minimum by delta is necessary; one may not
use the active-hinge formulas at an inactive sender.

Let sigma_r be a bounded stopping time at which this phase approach
occurs, on an event A_r in F_(sigma_r), before both true exits. Optional
sampling of D_0+D_1 gives

    g_(alpha,j)(r) P(A_r)
       <=E[D_0(sigma_r)+D_1(sigma_r)]
       <=C_H alpha+e_j.                             (OCC5)

One may take the first entrance into a strict phase ball, stopped at
H and the true exits, and then let the ball radius decrease to the
stated r. For a cadlag phase process the usual debut construction is
available; strict-versus-closed ball conventions do not alter the
inequality after this limiting step. No value at a projected exit is used.

There is also a conditional continuation form. For stopping times
S<=sigma<=H, and an event A in F_sigma on which both copies are alive
and have phase distance at most r,

    g_(alpha,j)(r) P(A | F_S)
       <=D_0(S)+D_1(S)                              (OCC6)

provided the subsequent coupling keeps both submartingale properties
in the same joint filtration. This is exactly the native conditional
future-defect input; it is not a claim about a newly chosen terminal
coupling with no adapted realization.

## 3. Logarithmic capacity and exact coalescence

First remove the fixed-alpha classical errors. For r=exp(-M), with
M>C fixed, and with delta/alpha tending to infinity,

    g_(alpha)(exp(-M))/alpha -> M-C.

Consequently OCC5 gives

    limsup_(alpha->0) P(A_(exp(-M)))<=C_H/(M-C).      (OCC7)

This is a quantitative native upper bound on phase approach. It does
not follow merely from Borel color segregation. It is, however, only
logarithmic in the radius and does not contradict ordinary transverse
position crossings with a nonzero relative velocity.

At EXACT simultaneous phase equality there is a simpler bound that
does not require the raw modulus. At that common phase point,

    a_0+a_1<=delta,

so D_0+D_1>=delta. Any bounded genuine coalescence stopping time before
both exits therefore obeys

    P(phase coalescence by H)<= (C_H alpha+e_j)/delta. (OCC8)

In particular a coadapted full-law coupling with a structural positive
coalescence probability, uniform in the native sequence, would contradict
OCC8 whenever alpha/delta tends to zero. No such coupling is proved here.
The same conclusion applies after a prior stopping time, using OCC6 and
the actual conditional defects there.

If one has an explicitly justified joint Skorokhod limit of the pairs,
with common time changes and vanishing box-exit probability, OCC7 can
also be passed to its bounded phase-distance infimum on a fixed compact
time interval. In that stated topology, continuous bounded functions
of the joint phase state have uniformly convergent time-changed paths,
so their infima converge. Letting M increase then excludes exact phase
meeting in that limit. The existence and topology of such a coupling
limit must be supplied separately; OCC does not create it.

## 4. What a one-dimensional position crossing does and does not pay

### A fixed-terminal coupling needs only the actual conditional marginals

The coadaptation restriction above concerns a NEW random hitting time.
There is a weaker and useful fixed-terminal criterion. Let S be an actual
joint stopping time of an admitted coupling, and choose a deterministic
elapsed time h with S+h<=H. Disintegrate the two actual stopped terminal
phase/defect laws at S+h given F_S. Their conditional budgets obey

    E[D_i(S+h)|F_S]<=D_i(S).

On each retained history fiber, take ANY coupling of these TWO actual
terminal marginals. The terminal fields and true exit flags are retained;
there is no refitting of the row or the original bit. Pointwise, phase
equality while both are alive forces D_0+D_1>=delta. Therefore this
arbitrary terminal coupling satisfies

    P(Z_0(S+h)=Z_1(S+h), both alive | F_S)
       <=[D_0(S)+D_1(S)]/delta.                    (OCC10)

No filtration for the newly coupled intermediate paths is required,
because this proof uses only the two fixed terminal marginal integrals.
Equivalently, the total mass of a common submeasure of the TWO ACTUAL
conditional alive terminal phase laws is at most the right side. The
common-submeasure formulation avoids a measurable-maximal-coupling
selection issue if only the inequality is used.

Thus a uniform positive conditional overlap lower bound from equal
positions and differing velocities would suffice after a position
crossing, even if obtained by a noncoadapted terminal coupling. Such
an overlap lower bound is still a mathematical obligation, not a
consequence of the marginal defect budget.

### Position crossing versus phase agreement

For d=1, X_0-X_1 is continuous. If the paths cross at a stopping time S,
then X_0(S)=X_1(S), and optional sampling already gives the small
expected native defects D_i(S). This part needs no spatial density,
normal trace or coarea normalization.

But the velocities at S may differ. OCC2 then compares the two raw
values only by |V_0(S)-V_1(S)|^alpha. A position crossing alone does
not imply either phase coalescence or equality of a Borel space-time
color at that stopping time.

For the elementary latter distinction, the Borel function

    b(t,x)=1_(t x>0)

is constant with opposite values along x=t and x=-t for t!=0, although
the two continuous paths cross. This is only a logical counterexample
to a crossing-only inference; these deterministic paths do not satisfy
the full stable row hypotheses.

A common harmonic/optional version of a limiting color could price
its value at stopping times, but velocity invariance at the TRUE
crossing law would still require proof. Alternatively, after reaching
one common spatial point, an actual coupling of the two full phase
laws that coalesces with positive probability would combine directly
with OCC6--8. An immediate forced velocity reset at S is not an actual
jump of a process whose jump compensator is absolutely continuous
in physical time.

## 5. The exact transverse coarea trace, if that route is used

There is a separate way to represent a crossing law, but it retains
a real trace obligation. Put Y=X_0-X_1, W=V_0-V_1. Localize to a compact
time interval and to isolated crossings where W is continuous and
|W| is bounded away from zero. For a bounded path weight continuous
at those crossings, the one-dimensional change-of-variables formula
on their monotone neighborhoods gives

    sum_(s:Y_s=0) weight_s
      =lim_(epsilon->0) (1/(2 epsilon))
         int 1_(|Y_t|<epsilon) |W_t| weight_t dt,     (OCC9)

with the same localization on both sides. This statement can first
be used for finitely many such crossings, and then with positive
monotone localization. Tangential zeros are not silently included.

The factor 1/epsilon and the relative-velocity weight in OCC9 are
essential. PPC/PTC small-ball estimates and PAV's scalar time-averaged
Besov density do not, by themselves, give this trace at the exact
level zero, nor an absolute-continuity comparison with the ordinary
one-particle occupation. A native estimate for this SPECIAL trace
would be useful; an arbitrary receiving domination is not assumed.

## 6. Concrete remaining action

A crossing approach can now be stated without a hidden stopping-time
fidelity loss: find a genuine coadapted continuation from equal positions
and differing velocities that has a uniform positive phase-coalescence
probability, or prove a true crossing-law vertical-invariance estimate
using the conditional defect in OCC6. Both must retain the complete
increment-even stable rows and the actual receivers.

Version 2 adds OCC10 and the fixed-terminal marginal criterion. Exact
version 1 is preserved in `../versions/material_optional_phase_approach_and_crossing_capacity_v1.md`,
blob `e2aa3e599cedc6c85722cd191d6e5d391a80f83e`.

The optional estimate uses BSH28 v1 (source
7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3), its independent audit, and
the original sharp same-time modulus. It does not transfer a native
budget between CPB and OHR, and it does not claim phase or spatial AC.
The full exact Holder target remains unresolved.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
