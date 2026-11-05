# Holder continuity for kernels with one affine spacetime phase

Written by root on 2026-10-24. Complete proper-subclass candidate, frozen
for a separate whole-proof review. The unrestricted target in checkpoint.md
remains unresolved. The solution and source have no phase-invariance
assumption. This proof deliberately uses the actual custom cutoff family
of APO, not the extremal-selector process of CB7.

## AHP1 — Exact partial theorem

Let d=1, sigma=2s in (0,2), and 0<lambda<=Lambda. In addition to all
hypotheses of the target, suppose that for ONE fixed pair (a,b),
a^2+b^2=1, and one measurable function A,

\[
 K(t,x,v,v+w)=A(at+bx,v,w)|w|^{-1-\sigma},\qquad
 A(y,v,w)=A(y,v,-w),\quad \lambda\le A\le\Lambda.
 \tag{AHP1.1}
\]

Then the target estimate holds with alpha in (0,1) and C finite depending
only on s,lambda,Lambda, uniformly in (a,b) and A. Neither f nor h is
required to be a function of at+bx. In particular this includes arbitrary
autonomous spatial coefficients A(x,v,w), while allowing time-dependent
solutions and sources.

The classical domain used here is explicitly local C1 in t,x and C2 in v,
with those derivatives continuous on compact interior sets. Only bounded
measurable values are required at exterior receiving velocities. The proof
uses locally uniform absolute second-difference bounds. A meaning of
classical permitting only conditional principal-value convergence, without
that local control, is not asserted to be covered.

The main new dependency is APO1–APO6 in affine_phase_occupation.md, frozen
Git blob 71593f11664fcca8abe8ee32dc977b33d26ca108. Two whole written
reviews, affine_phase_occupation_audit.md and
affine_phase_occupation_interface_audit.md, reconstruct that dependency.
The remaining proof uses CB2–CB5 of conditional_holder_bridge.md, frozen
2cd23572809bca17986841017590f6810fba2d10, and the audited NB2 tail
iteration in nonlocal_bridge.md, frozen
98b0ccf67dd52113fa215e4a5e93707b4d44edf3. All of their process and
subclass interfaces are checked below; no full-class PO assumption is
being imported as a result.

## AHP2 — The same actual cutoff laws and their invariances

Choose a Borel representative of A, symmetrize in w, and clip to
[lambda,Lambda]. Null changes in (y,v,w) pull back to null changes in
(t,x,v,w), since the nonzero linear map (t,x)->at+bx is a surjection.
Fubini therefore preserves the classical equation almost everywhere at
bases. Extend A by lambda where needed in its own variables (y,v,w).
Do not extend in an arbitrary rectangle in (t,x), which could destroy
the one-phase representation.

Fix once a logarithmic offset u in [0,1), and write ell(v)=a+bv. For
ell(v) nonzero put

\[
 n(v)=\lfloor\log_2|\ell(v)|-u\rfloor,\qquad
 a_0(v)=\frac{\lambda|\ell(v)|}{2^{n(v)+u+1}}.
 \tag{AHP2.1}
\]

At ell=0 put a0=lambda/2. Thus lambda/2<=a0<=lambda. The cutoff is

\[
 k_\delta(t,x,v,w)=
 \begin{cases}a_0(v),&|w|<\delta,\\
 A(at+bx,v,w),&|w|\ge\delta.
 \end{cases}
 \tag{AHP2.2}
\]

APO2 constructs this actual Borel strong Markov law using a stable
velocity path in operational time, the positive bounded clock with
dt/dq=1/a0(V), and a finite proposal perturbation. It has dX=V dt,
zero symmetrically compensated velocity drift, no continuous martingale
covariance, and exact jump compensator k_delta times |w|^(-1-sigma)dw dt.
Its bounds are the FIXED lambda/2,Lambda. There is no unproved rough
martingale-problem limit. APO5 supplies a normalized projected occupation
modulus Omega(m)->0, uniform in delta,A,(a,b),u and interior starts;
APO6 supplies joint spacetime occupation absolute continuity for each
delta. Stops at fixed larger comparison boxes and the finitely many
structural durations required below are allowed by scaling and finite
time subdivision.

We check invariance of the CUSTOM CUTOFF, not just of the original class.
Under a kinetic translation and scaling

\[
 t=t_0+r^\sigma\tau,\quad
 x=x_0+r^{1+\sigma}z+r^\sigma\tau v_0,\quad v=v_0+r\zeta,
 \tag{AHP2.3}
\]

put N=((a+bv0)^2+(br)^2)^(1/2)>0 and

\[
 (a',b')=((a+bv_0)/N,br/N),\qquad
 u'=(u-\log_2N)\pmod 1.
 \tag{AHP2.4}
\]

The original phase becomes the constant at0+bx0 plus
r^sigma N(a'tau+b'z), absorbed into a new A. The old velocity clock
ell(v0+r zeta)=N(a'+b'zeta). If u'=u-log2N+j with integer j,
the new floor is n'=n-j. Substitution in (AHP2.1) proves EXACT equality
of the old a0(v0+r zeta) and the new a0'(zeta). The stable scaling
cancels the generator prefactor; the cutoff radius becomes delta/r.
Thus every normalized comparison law is again an APO law with the same
ellipticity and some offset u', for which APO is uniform. No fresh
process depending on the receiving set is substituted during the proof.

For backward physical characteristics set t=t0-tau, x=x0+z and v=-zeta.
Then dZ=zeta dtau and the new phase pair is (-a,b). Its velocity clock
is -a+bzeta=-ell(-zeta), with the same absolute value and the same a0.
The reflected increments preserve evenness and bounds. Spatial and
velocity simultaneous reflection is equally admissible. Hence APO's
projected modulus and null-set avoidance apply to every backward process
and scaled cylinder used in the comparison argument.

## AHP3 — Accessibility and the essential-norm comparison

The open-box support argument CB2 applies directly to these laws.
For clarity, its proof uses only their ACTUAL jump characteristics, not
an independent physical-time baseline that AHP2 has not asserted.
Change the finite part |w|>rho of the compensator to a bounded
deterministic intensity supported in finitely many prescribed time and
mark windows. The original intensity is bounded below by
(lambda/2)|w|^(-1-sigma). CB2.1's finite-jump likelihood is therefore a
mean-one martingale, with bounded likelihood on the event of exactly
one jump in each window and no other large jump. Under the changed law
this event has fixed positive probability. The unchanged small-jump
compensator remains even and has quadratic variation at most
C Lambda T rho^(2-sigma). Its unconditional Doob bound makes the path
error small with probability exceeding the complement of half the
prescribed-jump probability. Transferring back gives a positive uniform
support probability. This argument is valid for AHP2's time-changed
construction, including arbitrary Borel a0. The constants use lambda/2
and Lambda only. Confinement and large-set jump hitting use these same
bounds and are also unchanged.

Here is the actual-kernel supersolution step, including both essential
norms. On a normalized comparison strip [-1,0] let |f|<=1 and let
H be the essential source bound. Interior continuity promotes the
essential bound on f to a pointwise bound there. Clip its exterior
receiving-velocity values to [-1,1]; this changes only a joint null set,
and Fubini preserves the equation almost everywhere on interior bases.
For either sign put

\[
 g=1\pm f+H(t+1)\ge0.
 \tag{AHP3.1}
\]

Then Tg-L_k g>=0 almost everywhere, where k is the given coefficient.
Choose a smooth velocity cutoff 0<=chi<=1 equal to one on a
neighborhood of all fixed compact comparison velocities, supported
strictly inside the equation velocity interval. Set G=chi g. At
comparison bases G=g, TG=Tg, and nonnegativity of g gives
L_kG<=L_kg. Evenness and the local second-derivative bound yield

\[
 |L_{k_\delta}G-L_kG|
 \le C_\sigma\Lambda
 \|\partial_{vv}G\|_{\infty,\,\mathrm{compact}}
 \delta^{2-\sigma}=:e_\delta\longrightarrow0.
 \tag{AHP3.2}
\]

Take delta small enough that the compact contains all velocities within
delta of comparison bases. The derivative bound depends on this test;
it is not put in the final estimate. Then

\[
 G_\delta=G+e_\delta(t+1)\ge0,\qquad
 TG_\delta-L_{k_\delta}G_\delta\ge0
 \quad\hbox{almost everywhere at comparison bases}.
 \tag{AHP3.3}
\]

APO6 shows that the actual stopped law occupies the exceptional base
set for zero time, from EVERY deterministic start. The stopped classical
jump formula therefore gives supersolution comparison for G_delta.
Spatial cutoffs and time extensions equal to one on the fixed comparison
regions justify global testing. Velocity overshoots have G=0 and a
nonnegative added time constant; no exterior differentiability is used.
The bounded Borel generator expression is integrated only before the
comparison stop. Thus essential source bounds suffice.

## AHP4 — Oscillation reduction and the Holder estimate

Apply the already proved geometric/hitting steps CB3–CB5 to G_delta.
Their inputs are exactly: actual strong Markov restart, the preceding
support and confinement estimates, full ellipticity, nonnegative stopped
supersolution comparison, and the normalized projected occupation
modulus. All are supplied by AHP2–AHP3 with constants independent of
delta and of (a,b). The kinetic ink-spots theorem in CB5 is geometric
and has no additional coefficient hypothesis.

More explicitly, projected occupation makes the bad projection of a
nearly full early cylinder unlikely to be occupied, so jump hitting
gives positivity in its forward stack (CB3). The uniformly positive
open-box connections and doubling argument in CB4 bound the radius of
high-level cylinders when a later value is small. CB5's covering
recurrence gives the uniform measure-to-point conclusion. If the
chosen sign in (AHP3.1) is at least one on at least half the early
cylinder, this conclusion yields G_delta>=c_* in a fixed later
cylinder, with c_*>0 structural. Sending delta to zero, where chi=1,
gives 1 plus or minus f >=c_*-H there. For H<=c_*/2 this is precisely
the one-scale oscillation reduction OS, for the original one-phase
kernel and both signs. The vanishing test error is taken to zero
BEFORE using the resulting uniform oscillation statement.

NB2's tail clipping changes the source and never the coefficient.
The normalized original coefficient stays in (AHP1.1) by (AHP2.3–4).
Consequently the nested-cylinder iteration uses the same OS at every
scale. Its geometric nonlocal tail sum is controlled by choosing an
intrinsic exponent beta in (0,min(1,sigma)) sufficiently small. It
gives intrinsic oscillation at most C r^beta, with structural C,beta.
The fixed interior covering and Euclidean conversion in NB2 give
alpha=beta/(1+sigma) in (0,1) and

\[
 \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C\left(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}\right).
 \tag{AHP4.1}
\]

Both norms on the right are essential norms. The constants depend only
on s,lambda,Lambda. Arbitrary contrast and arbitrary radial complexity
of A are allowed. One fixed affine spacetime phase is an EXTRA
hypothesis; arbitrary simultaneous measurable dependence on t and x
is not covered. No assertion about the unrestricted target follows by
approximating such coefficients with many phases: there is no uniform
composition or switching estimate here.
