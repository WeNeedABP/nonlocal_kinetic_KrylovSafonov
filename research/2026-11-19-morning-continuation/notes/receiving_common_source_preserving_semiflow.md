# A common source-preserving semiflow at each classical stage

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **CSF32**, version 1.
Status: fixed-classical-stage common auxiliary kernel. No common
kernel or uniform communication theorem is claimed after the native
limit.

This resolves the kernel-selection qualification in BPM32/BPU32:
a common set of admissible contacts alone does not make a tagged
weak limit a common law. Instead select one source-preserving
semiflow before introducing any entrance tags, then interlace its
mode-specific flows with genuine constant-rate clocks.

The construction uses the measurable-semiflow selection method of
Cardona and Kapitanski. Their Theorems 1--2 in Section 2.1 of
arXiv:1707.04778v2 give the compact-funnel and measurable-maximum
steps; Section 2 of arXiv:1707.06251v1 treats absolute initial times.
Both primary statements and the relevant proofs were read on
19 November 2026. We give the needed application, including retained
contact controls and every-subinterval source, below.

Primary sources:
- https://arxiv.org/pdf/1707.04778v2
- https://arxiv.org/pdf/1707.06251v1

## 1. Fix the classical fields and a compact source experiment

Fix n (or j), the native alpha, a positive eta, a finite collection
of disjoint velocity bumps, and a finite physical interval [0,T].
All fields used here are the actual classical fields at this fixed
stage. The common union potential is

    m_k(t,x)=min_(i in I) inf_(v in B_k)
                         [h_i(t,x,v)+eta]/psi_k(v),   (CSF1)

where I is any fixed finite set, including either one field or the
two native colors. The spatial coordinate is original x. The action
set at a state is the compact set of true minimizing pairs

    A_k(t,x)={(i,v): [h_i(t,x,v)+eta]/psi_k(v)=m_k(t,x)}.

Let `V=max_k sup_(v in B_k)|v|`. For births in a fixed spatial ball,
use the growing compact `|x|<=R_0+Vt`, 0<=t<=T, enlarged slightly
inside the original source-valid region. Every admissible path
stays in this compact by its speed bound. The fixed velocity balls
also stay inside the original source-valid velocity region. For
the exhausting native domains these conditions hold for all large
classical indices, with the chosen parameters fixed first.

At a fixed stage every m_k is continuous, locally Lipschitz, and
bounded on this compact. Since the ratio dominates eta/psi_k, all
true contact velocities lie in a compact INTERIOR subset of B_k.
The action graph is closed. The original full curvature and gap
costs are continuous on it by fixed-stage local C^2 regularity and
locally uniform subcritical receiving-tail domination.

We use the following direct active-branch form of the source. There
is a nonnegative continuous action cost r_k(t,x,i,v), and a finite
D, such that uniformly on this compact, for every true action,

    m_k(t+Delta,x+Delta v)-m_k(t,x)
       <=Delta [D m_k(t,x)-r_k(t,x,i,v)]+o(Delta).     (CSF2)

For BPU32 take `D=A_j/eta+max C_k` and

    r_k=sum_(l!=k)c_kl m_(i,l)+R_(i,k),              (CSF3)

with its complete original R from BPU5. To prove CSF2 use that same
fixed original ratio branch as the endpoint competitor, differentiate
the classical h_i, and then apply BPU4. This is valid at contact
ties without differentiating the union minimum. All constants in
the remainder may depend on the fixed classical stage; the source
D and the exact positive costs are those displayed in BPU.

## 2. Compact families with source on every subinterval

For one fixed mode k and initial physical state y=(t,x), let S_k(y)
consist of pairs (X,mu). X is a V-Lipschitz path until absolute time
T and is frozen afterward. The retained action measure has the
form `ds mu_s(di,dv)`, with probability conditional measures, is
supported on A_k(t+s,X_s) before T, and satisfies

    X_b-X_a=integral_a^b integral v mu_s(di,dv) ds.

Require, for EVERY 0<=a<=b<=T-t,

    m_k(t+b,X_b)-m_k(t+a,X_a)
      +integral_a^b integral r_k(t+s,X_s,i,v) mu_s(di,dv) ds
                    <=D integral_a^b m_k(t+s,X_s) ds. (CSF4)

After T put the control at one fixed cemetery action with zero
drift and cost. This gives a common infinite-time path/control
space for all absolute entrance times, with no physical continuation
beyond the selected experiment.

These families are nonempty. At fixed stage perform the deterministic
Euler contact construction, choosing a true action at each step.
Sum CSF2 over ANY consecutive set of mesh intervals. Uniform
compactness gives a uniformly convergent path and weakly convergent
retained action measures. All consecutive-interval source inequalities
pass. First use rational endpoints; continuity of m_k along the
path and absolute continuity of the integrals gives CSF4 for every
pair of endpoints. Thus an arbitrary source-violating convexified
sliding trajectory has not been admitted.

They are compact. Paths are equicontinuous; the action space is a
fixed compact set and its measures have fixed time marginal. The
closed action graph identifies retained contacts. On this graph
r_k is continuous and bounded, so its integral passes in the weak
limit; it can be continuously extended to the ambient compact
product if desired. The velocity integral and CSF4 are closed
conditions. Time intervals have no atoms in the control measure,
which handles their indicator functions. The same argument with
converging entrance states gives a closed graph and hence a Borel
compact-valued family on the compact initial-state region.

They are stable under time shift and concatenation at every time.
The contact and velocity conditions are local in physical state;
CSF4 for a concatenated path follows by splitting at the joining
time and cancelling the common potential value there. Both the
cost and the D integral add exactly. This is why an entrance-only
source estimate would be insufficient for the selection below.

## 3. Select paths AND retained actions without a hidden tag

Augment the state by physical time and freeze it at T. On each
compact family take a countable sequence of continuous discounted
occupation functionals that separates both path and control:

    J_(lambda,f)(X,mu)=integral_0^infinity e^(-lambda s)
                                      f(t_s,X_s) ds,
    J_(lambda,g)(X,mu)=integral_0^infinity e^(-lambda s)
                      integral g(t_s,X_s,i,v) mu_s(di,dv) ds. (CSF5)

Use positive rational lambda and countable dense continuous test
families f,g on the compact state/action spaces, including the
cemetery action. Every J is continuous in the uniform-path/local-weak
control topology. Successively restrict S_k(y) to maximizers of
the next J. The measurable maximum theorem gives nonempty compact
Borel-valued families at every step. Nested compactness gives a
nonempty intersection.

The restriction preserves time shift and concatenation. For each
functional the value of a concatenated path is its fixed prefix
value plus `exp(-lambda a)` times the continuation value. If a
maximizing path had a nonmaximizing tail, replacing that tail would
increase its value. Conversely concatenating two maximizing pieces
keeps the maximum. This argument applies successively to every
previously restricted family, for the state and control functionals
alike.

The final pair is unique. The state functionals identify X by
uniqueness of the Laplace transform and a separating family of
continuous f. Once X is fixed, the control functionals similarly
identify the measure `ds mu_s(di,dv)`; only its irrelevant choices
of conditional version on null times remain. Thus the intersection
defines a Borel selection for every physical entrance state.
Its tail is the selected pair at the state reached, for every
elapsed time, since the restricted families retain time-shift
stability and are singletons.

In particular there is one Borel semiflow

    Phi_k(t,x;s),
    Phi_k(t+s,Phi_k(t,x;s);r)=Phi_k(t,x;s+r),          (CSF6)

up to the frozen terminal time, together with the correspondingly
consistent retained control measure. The selection is made from
the prescribed fields and the fixed ordering of functionals. No
immutable entrance color, birth label, or previous history appears
in its argument. The finite action color i is part of the current
union contact, as prescribed by CSF1, not a hidden birth bit.

This is a retained-control extension of the compact-funnel selection
method cited above. It does not require a Borel pointwise drift with
unique ODE solutions, nor that the mean of tied velocities itself
be a winner. The source cost is still evaluated against the selected
measure of actual actions in CSF4.

## 4. One common mode law and conditional source

For each mode k fix the selection just constructed. Run a chain with
the constant rates `a_kl=c_kl/2`. Between its actual jumps follow
the selected Phi_k. At a jump keep the same original position and
restart the selected flow of the new mode from the actual physical
time and position. Independent exponential clocks and CSF6 give a
single Borel transition family on `(t,x,k)`, with the usual restart
property at stopping times. All entrance tags use this SAME family.

At a mode jump the potential changes literally from m_k(t,x) to
m_l(t,x). On each continuous segment CSF4 holds on every subinterval.
Add those segment inequalities, compensate the finite-rate jumps,
and apply the BPU6 algebra. The result is precisely BPU7--8 with
the original action costs averaged against the selected control.
The exponential source process is a nonnegative supermartingale
after the positive costs are included. Thus the stopped source,
height, and compensation statements in BPU8--10 hold for this
constructed law, with actual postjump and honest source-exit values.

If an active precontact is needed at a mode jump, sample it from
the predictable version of the retained control. Mode jumps have
an absolutely continuous compensator, so changing that version on
a time-null set does not alter the source or gap compensation.
At a low native state the active color is unique by BPU13; velocity
ties within that color cause no color ambiguity. A postjump contact
can be selected by a fixed Borel minimizing rule from the new
physical state. This rule also has no entrance-tag argument.

An additional height stop keeps the literal postjump ratio. The
original source stop is handled by first choosing the stated compact
source experiment or by its honest exit. No source inequality is
used outside its actual domain and no full receiver tail is removed.

## 5. The native limit is a separate question

CSF proves a genuine common kernel at each fixed classical stage.
It is therefore legitimate to seek a uniform communication estimate
for that actual family before the classical/native limits. The
construction can be repeated at every index using the same countable
ordering, but this alone does not imply that tagged weak limits
retain a common Markov kernel. The limiting source field is extended
valued and the classical compactness/continuity verification above
does not automatically persist with every-subinterval equality of
the potential values.

Consequently this note does not remove the quantitative overlap
obligation in BPU Section 6 and does not claim that arbitrary bounded
drift cones have uniform occupation density. Its exact contribution
is the fixed-stage common law with source, retained controls, true
receivers, and conditional restart all constructed together.

## 6. Repository input versions

- BPM32: `native_velocity_bump_ratio_positive_system.md`,
  `007a622276bde25c03554d27a083e2320602782a`.
- BPU32: `native_bump_union_mode_gap_and_color_retention.md`,
  `e7853fa8abb64a784d29e18fddd4497ec349c481`.
- VCP32 v1.1: `receiving_velocity_proximal_finite_domain_paths.md`,
  `2cf0556cd4aa8f9ec357dc1e27e8d71b5031173a`.

All three complete sources were read. Source existence is kept
separate from a future claim of common occupation or target closure.
