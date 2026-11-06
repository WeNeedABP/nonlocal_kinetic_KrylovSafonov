# Finitely many affine spacetime interfaces with phase coefficients

Version HPP1, 2026-10-24. **Complete proper-subclass candidate; whole
independent review requested.** Root proposed the hysteresis and
fixed-cylinder limiting argument; the author reconstructed and writes
it here. The unrestricted target is not claimed. The proof uses the
audited all-dimensional APOD theorem
`affine_phase_occupation_all_dimensions.md`, frozen
`e7a88741b6391056a79111948bcbe9cafe9cc1c4`, its whole audit
`abfe405c531b11cc48cf560e50499221f6bd9f06`, and the full-class affine
projection barrier TAB in `terminal_affine_barrier.md`, frozen
`6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9`.

## HPP1 — Exact statement

Fix d>=1, 0<sigma=2s<2, lambda,Lambda and an integer N>=1. Let at
most N affine hyperplanes in spacetime have defining functions

\[
 \ell_i(t,x)=c_i t+e_i\cdot x+d_i,
 \qquad c_i^2+|e_i|^2=1.
 \tag{HPP1.1}
\]

The nonempty open cells of their arrangement number at most 2^N.
On each cell C assume that the original increment coefficient is

\[
 k(t,x,v,w)=A_C(a_C t+b_C\cdot x,v,w),
 \quad a_C^2+|b_C|^2=1,
 \quad \lambda\le A_C\le\Lambda,
 \quad A_C(y,v,w)=A_C(y,v,-w).
 \tag{HPP1.2}
\]

The profiles are arbitrary admissible globally Borel functions in
their own variables. On the hyperplanes themselves any measurable
admissible coefficient is allowed. The planes may have arbitrary
angles and offsets, and the cell phases need not agree with any
boundary normal. There is no invariance assumption on f or h.

Under these EXTRA hypotheses, the target interior Holder estimate
holds with constants depending only on d,s,lambda,Lambda,N. As in
APOD/AHP/APP, the proof's explicit classical domain is local C1 in
time and position and C2 in velocity, with compact-continuous
derivatives and bounded measurable exterior velocity values. Both
data norms are essential norms. A broader conditional-principal-value
domain is not silently asserted.

## HPP2 — A full-class affine-layer occupation bound

Let an actual pure-jump kinetic law, possibly with an additional
adapted mode, have exact dX=Vdt, zero symmetric velocity drift and
the stable bounds lambda/2,Lambda. Stop while |V|<=R, on a horizon
at most one. For every normalized affine ell as in HPP1.1 and
0<rho<=1 there are structural C,beta>0 such that

\[
 \mathbb E\int_0^{T\wedge\tau_D}
       1_{\{|\ell(t_0+s,X_s)|\le\rho\}}ds
       \le C_R\rho^\beta.
 \tag{HPP2.1}
\]

If |e|>=1/[4(R+1)], this is TAB's spatial projection bound with
unit direction e/|e| and deterministic moving center
`-(c(t0+s)+d)/|e|`. Choose its exponent alpha>0 smaller if necessary
so alpha(1+sigma)<1 and sigma alpha<1. The pointwise terminal bound
`C rho^(sigma alpha)s^(-alpha(1+sigma))` integrates at zero, giving
HPP2.1. Constants are uniform in the center and initial state.

If |e|<1/[4(R+1)], then |c| is bounded away from zero and
`c+e dot V` has the sign of c and magnitude at least 1/2 before the
stop. The affine phase along the path is absolutely continuous and
strictly monotone there; its time inside [-rho,rho] is at most 4rho.
This also gives HPP2.1 with beta=sigma alpha<1. Neither proof uses a
closed Markov generator for the projected coordinate. Therefore for
the union L_rho of the N affine layers,

\[
 \mathbb E\int_0^{T\wedge\tau_D}1_{L_\rho}(t_0+s,X_s)ds
       \le C_R N\rho^\beta.
 \tag{HPP2.2}
\]

The same bounds hold conditionally after any actual stopping time.
For fixed longer horizons subdivide time into finitely many pieces.
In particular the hyperplanes themselves have zero occupation.

## HPP3 — Finite actual hysteresis construction

Fix eta>0, delta>0, a bounded comparison box D and horizon T. For
each cell C choose once one APOD logarithmic offset and its dyadic
small-jump coefficient a0,C(v), with lambda/2<=a0,C<=lambda.
Its cell-mode law is the actual APOD law with original profile A_C
above delta and a0,C below delta, globally extended in that profile's
own variables. Introduce also a filler mode with the full constant
lambda-stable velocity law.

At an initial point with every |ell_i|>=2eta select its unique cell
mode; otherwise start in filler mode. In a cell mode run its actual
law until the first time some |ell_i|<=eta. Then enter filler mode.
Run filler until every |ell_i|>=2eta, and enter the unique cell
there. Retain the entire physical (X,V) at every switch. Stop this
construction at the first comparison exit; thereafter, if a global
law is desired, continue once with constant lambda noise and an
absorbing exit flag.

Before exit, every ell_i along a path has speed bounded by 1+R.
Each completed cell episode takes at least eta/(1+R): at activation
all distances were at least 2eta, whereas an exit distance is eta.
Each completed filler episode except possibly the initial one obeys
the same lower duration bound. Thus only finitely many mode switches,
with a deterministic bound C(1+T(1+R)/eta), occur before the comparison
stop. The construction is a finite concatenation of explicit strong
Markov laws at hitting times of continuous affine paths. It gives a
Borel strong Markov law on the extended state (physical time,X,V,mode,
exit flag), with no artificial jump or reset at a switch.

Its actual characteristics have exact transport and the fixed bounds
lambda/2,Lambda. The kernel remains even at every mode. While in a
cell mode the path stays in that same original cell until the eta
trigger. Before a filler exit at least one boundary distance is below
2eta. Consequently outside L_(2eta) the active mode agrees with the
original cell and the only operator change is at |w|<delta.

For each fixed eta,delta its stopped JOINT spacetime occupation is
absolutely continuous. Conditional on an episode's actual starting
time and state, its law is an APOD law or the constant stable law,
stopped further at a boundary trigger. Those stopped occupations
avoid every fixed dt dx dv null set. Sum over the finite number of
episodes and average their starting distributions. Switch times have
zero dt measure. This does not assert that the unaugmented (X,V)
is Markov or assume a nonexistent limiting process as eta decreases.

## HPP4 — A uniform small-bad-set estimate for sufficiently small eta

Fix an ANALYSIS width rho>2eta. Let the good core be the set where
all |ell_i|>=2rho and its outer region the set where all |ell_i|>rho.
Count successive entrances into the good core, each followed by
the first exit from its outer region or the comparison stop.
Every completed such excursion lasts at least rho/(1+R), since
one affine distance changes from at least 2rho to rho. Thus the
number is deterministically at most 1+T(1+R)/rho. These are GLOBAL
core excursions; no multiplication by the number of cells is needed.

At a core entrance the hysteresis mode is the correct cell, because
rho>2eta. Until its outer exit no eta trigger can occur and the signs
of all ell_i remain fixed. Hence this entire excursion is an actual
single-cell APOD law killed at an additional stopping time. APOD's
occupation modulus omega is uniform in the cell phase, the current
state, delta and the conditional starting time. For any Borel receiving
set E in the fixed time-position comparison box, each excursion
therefore contributes at most omega(|E|) times its entrance probability.
All times not covered by these excursions lie in L_(2rho), apart
from irrelevant entrance endpoints. HPP2 then gives

\[
 \mathbb E\int_0^{T\wedge\tau_D}1_E(t_0+s,X_s)ds
 \le C_R N\rho^\beta
           +C_R(1+\rho^{-1})\omega(|E|),
 \qquad 0<\eta<\rho/2.
 \tag{HPP4.1}
\]

This is an ASYMPTOTIC uniform estimate, not a claim that a fixed
positive eta has a vanishing modulus at arbitrarily small |E|.
Given a required small occupation budget, choose rho first, then a
receiving-volume threshold, and use every sufficiently small eta.
Both choices are structural, independent of delta and the test.
The estimate is uniform for every consistent mode reached at a
conditional restart; in the good core such a mode is necessarily
the correct cell mode.

## HPP5 — Actual-kernel comparison and the fixed-cylinder limit

Use the actual-kernel test construction of AHP3/APH3. From either
sign of a normalized bounded classical solution form
`g=1 plus or minus f+H(t+1)>=0`, and let G=chi(v)g with a smooth
nonnegative cutoff equal to one on the comparison velocities and
supported in the classical velocity region. Then
`TG-L_kG>=0` almost everywhere at comparison bases. For this fixed
test and compact geometry the active hysteresis generator obeys

\[
 |L_{\eta,\delta}G-L_kG|
 \le e_\delta+C_G1_{L_{2\eta}}(t,x),
 \quad
 e_\delta=C\Lambda\|D_v^2G\|_{\infty,\mathrm{compact}}
                                \delta^{2-\sigma}\longrightarrow0.
 \tag{HPP5.1}
\]

Off the layers this is the small-increment Taylor estimate. On the
layers the full symmetrized collision integral is bounded using the
compact Hessian and bounded tail; C_G is finite and independent of
eta,delta. Joint occupation absolute continuity from HPP3 justifies
the a.e. inequality, including essential source bounds. Dynkin's
formula for any allowed bounded backward stopping time gives

\[
 G(z)\ge\mathbb E G(Z_\zeta)
              -e_\delta\mathbb E\zeta-C_G C_{R,T,N}\eta^\beta.
 \tag{HPP5.2}
\]

The forward convention is identical after physical-time and velocity
reflection. The comparison error follows directly from HPP2, also
for a stopped occupation. It tends to zero for each FIXED test,
comparison cylinder and finite duration. No pointwise barrier for
the spatial boundary layers is being assumed.

The open-box accessibility proof CB2 applies to the actual augmented
law: its finite-large-jump likelihood uses only the displayed stable
characteristics, not a common physical-time additive baseline. The
unchanged small-jump compensator remains even under that tilt. Thus
its support probability and the usual confinement bound are uniform
in eta,delta. Conditional restart uses the current mode as well as
the physical state.

Here is the order of the growth argument. In the FIXED small hitting
window W times U of CB3, apply HPP4 with its local stopped velocity
bound R=1/4. Choose rho and the bad-projection volume threshold so
that the expected bad occupation is at most T0/4, and then require
eta<rho/2. These choices, and hence the nearly-full density threshold
mu, are independent of the later stack length m. PH's jump-landing
estimate gives a structural positive hitting probability. From a
stack start, CB2 first connects to that window; its probability may
depend on m. At the conditional restart the SAME law has a consistent
mode, and HPP4 on the local window remains uniform in that mode.

Use HPP5.2 at the combined support/hitting stop. On the high-level
target G>=A and all other stopping values are nonnegative. Therefore
G at the stack start is at least kappa_m A minus the displayed error,
with kappa_m>0 independent of eta,delta. The error constant may
depend on the larger ambient geometry for this fixed m and on G.
Send delta and eta to zero in this FIXED cylinder and test. This
proves the deterministic stack positivity implication CB3.2 for the
ORIGINAL supersolution, with the same mu in every cylinder.

The identical support/Dynkin/limit argument first proves the
deterministic open-box connection inequality for the original
supersolution. CB4's scale doubling is a finite composition of these
already proved deterministic inequalities. CB5's covering is also
deterministic. Neither requires one stochastic law or one eta to
serve every rescaled cylinder simultaneously. Thus no exchange of a
test-dependent approximation limit with an infinite covering is used.

## HPP6 — Scaling, oscillation and conclusion

A kinetic affine coordinate change sends every boundary hyperplane
to another hyperplane with a nonzero covector; normalize it to unit
length and retain its arbitrary translated offset. There remain at
most N planes and at most 2^N nonempty cells. Every cell profile
becomes another single affine phase after absorbing its nonzero
normalization factor into A_C. Orthogonal rotations and backward
time/velocity reflection also preserve this class. The uniformity
in normalized boundary directions in HPP2 is essential here.

For EACH fixed normalized cylinder construct its hysteresis law
with these normalized planes and take the preceding fixed-test
limits. Exact invariance of a common positive eta is not claimed
or needed. All limiting stack and support inequalities have constants
depending only on d,sigma,lambda,Lambda,N. The only APOD cutoff
normalization is its already verified all-offset phase identity.

CB3–CB6 now give a uniform one-scale oscillation reduction for the
original cellwise kernel. Their finite geometric constants use the
fixed lower lambda/2 for the approximating laws; the original kernel
retains lambda. NB2 tail clipping changes only the test/source and
leaves the finite-hyperplane class invariant. Its intrinsic iteration
and Euclidean conversion therefore prove

\[
 \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C\bigl(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}\bigr),
\]

with alpha>0 and C depending only on d,s,lambda,Lambda,N, in the
classical domain of HPP1. Kernel values on the hyperplanes are
irrelevant to the a.e. comparison; HPP2 also shows that every actual
law above spends zero time there. This is a finite-interface proper
subclass theorem. No bound uniform in an unbounded number of arbitrary
interfaces, and no unrestricted-target conclusion, is asserted.
