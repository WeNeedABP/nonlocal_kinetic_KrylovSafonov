# Countably many affine phases with a temporal packing bound

Version APP1, 2026-10-24. **Complete dependent proper-subclass candidate; whole review requested.** This note extends the finite-switch theorem to countably many phase intervals by finite actual processes and deterministic time corrections. It does not construct or assume a process for the original infinitely switched custom cutoff. In particular, no unproved passage through an accumulating sequence of state-dependent clock changes is used. The unrestricted target remains unresolved.

The occupation input is APOD1--APOD4 in `affine_phase_occupation_all_dimensions.md`, frozen `e7a88741b6391056a79111948bcbe9cafe9cc1c4`. Its scalar ancestor is `affine_phase_occupation.md`, `71593f11664fcca8abe8ee32dc977b33d26ca108`. Finite actual concatenation and its null-set interface are APS2--APS4 in `affine_phase_switching.md`, `38136a5ac3bb3ad34afb05c053070400913ac7c0`, whose whole review is `affine_phase_switching_audit.md`, `3e00a967279e6345702fc10594edcefbf622127c`. The elementary packing idea is also used in SFH3 of `switched_focus_holder.md`; the construction here is different because its small-jump baseline depends on the active phase.

## APP1 -- Statement and exact extra hypotheses

Fix the target parameters, write sigma=2s, and additionally fix 0<theta<1 and A<infinity. Let {I_j} be countably many pairwise disjoint open intervals in (0,1), with union of full Lebesgue measure. Assume that for EVERY interval J contained in (0,1),

\[
 \sum_j |J\cap I_j|^\theta\le A|J|^\theta.       \tag{APP1.1}
\]

On each I_j suppose the increment coefficient has one affine spacetime phase:

\[
 k(t,x,v,w)=A_j(a_jt+b_j\cdot x,v,w),
 \qquad a_j^2+|b_j|^2=1,                              \tag{APP1.2}
\]

where A_j is Borel, even in w, and takes values in [lambda,Lambda]. The phase vectors and coefficient functions are arbitrary and independent between intervals. They are defined on their full phase and velocity domains so the actual comparison extensions are available. On the null complement of the intervals allow any original admissible coefficient. No common phase representation of the solution or source is assumed. The complement need NOT be countable or have only isolated accumulation points.

Then, in the explicit classical domain used by APOD and APS, there are alpha in(0,1) and C finite depending only on d,s,lambda,Lambda,theta,A such that

\[
 \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C\bigl(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}\bigr).
                                                               \tag{APP1.3}
\]

Here the domain is local C1 in (t,x) and C2 in v with compact-continuous derivatives, together with bounded measurable exterior-velocity values. Both right-hand norms are essential norms. This statement does not extend that domain to principal values lacking local second-difference control. The constants have no dependence on the number of intervals, their accumulation set, the phase vectors, or the radial and base oscillations of A_j. The additional packing parameters remain essential hypotheses of the result claimed here.

## APP2 -- Finite phase approximants preserve the same packing constant

Enumerate the nonempty intervals. Choose increasing finite index sets F_n whose union contains every index, and retain the original coefficient on the intervals with index in F_n. Fill each complementary time interval with the constant ORIGINAL coefficient lambda. Call this new coefficient k^(n). Apart from finitely many endpoints it has a finite partition into retained intervals and filler intervals, and is an admissible finite-phase coefficient: on a filler interval use phase (a,b)=(1,0) and A_j identically lambda. Set

\[
 B_n=(0,1)\setminus\bigcup_{j\in F_n}I_j,
 \qquad \varepsilon_n=|B_n|\longrightarrow0.          \tag{APP2.1}
\]

Then k^(n)=k off B_n. No coefficient convergence at the remaining time points is required.

Crucially, the finite partition of k^(n) still satisfies APP1.1 with the SAME A and theta. Indeed, let C be one filler interval and let J be a test interval. Up to a null set, C is the union of the original omitted intervals contained in it, hence

\[
 |J\cap C|=\sum_{I_j\subset C,\ j\notin F_n}|J\cap I_j|,
 \quad
 |J\cap C|^\theta
 \le\sum_{I_j\subset C,\ j\notin F_n}|J\cap I_j|^\theta.
                                                               \tag{APP2.2}
\]

The inequality follows by finite subadditivity of the power theta and monotone convergence. Retained intervals give their original terms. Summing over fillers and retained intervals proves the claim. Endpoints have zero length. The same proof works after intersecting with ANY interior comparison time window, not only the full unit interval.

For each n fix one logarithmic APOD offset on every finite piece, independently of receiving sets and tolerances. For a common physical cutoff delta, replace the coefficient below delta on that piece by its APOD a0(v), which lies in [lambda/2,lambda], and leave k^(n) unchanged above delta. Denote the resulting coefficient by k^(n)_delta. On the filler pieces the original coefficient is lambda; its APOD small-jump modification may be lambda/2. No claim that the modified filler coefficient remains lambda at every increment is needed.

APS2 constructs the actual process by FINITE concatenation of these APOD laws, preserving the entire physical state at every deterministic switch. It has exact transport, compensator k^(n)_delta nu_d dt, no interface jump, and the fixed ellipticity bounds lambda/2,Lambda. The complete family over n,delta and all offsets is fixed before a receiving set or tolerance is chosen. All constructions below concern only this family of finite processes.

## APP3 -- A modulus uniform in the number of retained intervals

Replace the APOD modulus omega by a nondecreasing majorant if necessary, so omega(m) tends to zero with m. Fix the normalized comparison geometry, a time window J=(t_*,t_*+T) contained in (0,1), T<=1, and a Borel receiving set E in time-position space of finite measure m. Let P_l be the finitely many active pieces of k^(n) meeting J, and put

\[
 L_l=|J\cap P_l|,
 \qquad e_l=|E\cap(P_l\times\mathbb R^d)|.
\]

Conditional on survival to the left endpoint of a piece, APOD applies from its actual random starting state by averaging the bound valid at every deterministic state. It is uniform for the truncated remaining duration. As in APS3, if M_l is the killed expected occupation of E on this piece, then

\[
 M_l\le \min\{L_l,\omega(e_l)\}
       \le L_l^\theta\omega(e_l)^{1-\theta}.
                                                               \tag{APP3.1}
\]

No independence of successive states is presumed. The elementary inequality used is min(u,v)<=u^theta v^(1-theta). Since e_l<=m and APP2 preserves packing,

\[
 \mathbb E\int_0^{T\wedge\tau_D}
       1_E(t_*+s,X_s)\,ds
 \le A T^\theta\omega(m)^{1-\theta}.                 \tag{APP3.2}
\]

Thus the SAME finite-approximation family has the uniform normalized modulus

\[
 \Omega_{A,\theta}(m)
   =\min\{1,A\omega(m)^{1-\theta}\}\longrightarrow0. \tag{APP3.3}
\]

No power rate in APOD's modulus is needed. The bound is uniform in n, delta, the finite partition, all phases and all offsets. Conditional joint occupation absolute continuity on each piece, followed by finite summation as in APS3, gives joint occupation absolute continuity for every one of these actual processes. Consequently every essential-source exceptional set is avoided from every deterministic starting point. No uniform phase-space density, and no occupation claim about an infinitely switched process, is used.

## APP4 -- Deterministic time errors transfer comparison to the original coefficient

Work in one normalized interior comparison cylinder, with its time range contained in [-1,0]. All quantities in this section are in those coordinates. Use the same actual-kernel cutoff comparison as AHP3 and APS4: for a normalized bounded classical solution u, put

\[
 g=1\pm u+H(t+1),\qquad G=\chi(v)g,
                                                               \tag{APP4.1}
\]

where H is its essential source bound, g>=0 globally in velocity, and chi is a smooth nonnegative velocity cutoff equal to one on the comparison velocities and supported in the classical velocity region. Then

\[
 (\partial_t+v\cdot\nabla_x)G-L_kG\ge0
                                                               \tag{APP4.2}
\]

at almost every comparison base. This follows because the removed exterior values are nonnegative; it is the original coefficient k, not an extremal selector, in this inequality. Nonnegative spatial cutoffs equal to one on the geometry may be inserted when applying stopped Dynkin formulas. Their local transport error is zero there.

For this FIXED test G, there is a finite C_G, independent of n and delta, such that for all sufficiently small delta,

\[
 |L_{k^{(n)}_\delta}G-L_kG|
 \le e_\delta+C_G1_{B_n}(t),
 \quad
 e_\delta=C_{d,\sigma}\Lambda
       \|D_v^2G\|_{\infty,\mathrm{compact}}\delta^{2-\sigma}
       \longrightarrow0.                           \tag{APP4.3}
\]

Here B_n is restricted and affinely rescaled to the normalized time window. To check the term with C_G, symmetrize the collision integral. For |w| below a fixed small radius, the second difference is bounded by a compact Hessian constant times |w|^2; for larger |w| it is bounded by 4||G||infinity. Both integrate against nu_d, and both kernels are bounded by Lambda. This bounds the entire possible coefficient mismatch on an omitted time, with no derivative of either coefficient. Off B_n the only mismatch is below delta, giving e_delta. The constants are allowed to depend on this fixed classical test because the errors are sent to zero before the uniform conclusion.

Define the nonnegative deterministic correction

\[
 H_{n,\delta}(t)
   =e_\delta(t+1)+C_G\int_{-1}^{t}1_{B_n}(r)\,dr,
 \qquad G_{n,\delta}=G+H_{n,\delta}.                 \tag{APP4.4}
\]

Since a function of time alone has zero collision term and zero spatial derivative, APP4.2--APP4.3 imply

\[
 (\partial_t+v\cdot\nabla_x)G_{n,\delta}
                 -L_{k^{(n)}_\delta}G_{n,\delta}\ge0
 \quad\hbox{a.e. on comparison bases}.              \tag{APP4.5}
\]

Moreover

\[
 0\le H_{n,\delta}\le e_\delta+C_G|B_n|.           \tag{APP4.6}
\]

The time correction is absolutely continuous. In this construction B_n is the complement of finitely many retained intervals, so its indicator is piecewise constant apart from finitely many points. The stopped Dynkin formula follows by applying the usual formula on those finitely many open time pieces and telescoping: the correction is continuous at each interface, and thus produces no jump or interface source. Equivalently its exact pathwise finite-variation contribution is the integral of its a.e. derivative. Deterministic cut times have zero occupation. APP3's qualitative joint absolute continuity handles all other essential-source exceptions. Thus APP4.5 gives the actual supersolution comparison from every interior start for the FINITE process k^(n)_delta.

In particular the approximation is at the level of fixed test functions and their comparisons. It does not require solutions for k^(n) converging to u, tightness of the finite processes, or convergence of their laws. For each fixed normalized test, choose n large and delta small so the right side of APP4.6 tends to zero; either iterated order, or any diagonal choice with both terms tending to zero, suffices. The original null set of times outside all I_j remains inside B_n and has no effect on its length or the comparison.

## APP5 -- Uniform oscillation reduction, scaling and the theorem

The finite actual processes in APP2 have the same structural lower bound lambda/2 and upper bound Lambda. The verified open-box support and confinement estimates CB2, Markov restart, and the large-set hitting argument CB3--CB5 therefore apply to every member of this family with the SINGLE modulus APP3.3. Their constants depend only on d,s,lambda,Lambda,A,theta and the fixed normalized geometry, not on n or delta. The bounded-test comparison required there is APP4.5.

Apply that argument to the fixed original test G, using G_(n,delta) and allowing the uniform additive error APP4.6 in the comparison. In a measure-to-point step this adds at most its sup norm to each terminal or initial value; it tends to zero before fixing the one-scale conclusion. The hitting probabilities, lower-set measure threshold and positive oscillation gain remain uniform because they depend only on APP3.3 and the structural support estimates. Passing n to infinity and delta to zero therefore gives the same positive one-scale oscillation reduction for the ORIGINAL solution. No infinite-process comparison is invoked in this limit.

For clarity, the deterministic proof dependencies are CB2--CB6 in `conditional_holder_bridge.md`, `2cd23572809bca17986841017590f6810fba2d10`; the nonlocal tail iteration NB2 in `nonlocal_bridge.md`, `98b0ccf67dd52113fa215e4a5e93707b4d44edf3`; and the actual-kernel test argument AHP2--AHP4 in `affine_phase_holder.md`, `4c437f08517bd8adf88128e41ea43fb78b45a4c7`. The latter's scalar occupation input is replaced by all-d APOD. Its test and tail interfaces are dimension independent.

A kinetic translation, Galilean shift and scaling acts affinely on time and maps each nonzero affine spacetime phase to another nonzero affine spacetime phase. APOD4 gives exact closure of the custom cutoff form after adjusting its logarithmic offset. Both sides of APP1.1 acquire the same time-scale factor to the power theta, so A and theta are unchanged on every normalized comparison interval inside the original strip. Backward time reflection reverses the intervals and reflects velocity, preserving the same packing inequality and phase class. APP2 can therefore be applied anew in EACH normalized comparison cylinder. Its omitted normalized time tends to zero there, even though the fixed-test constants in APP4 may change between cylinders; these errors have already been removed before each uniform oscillation conclusion.

Nonlocal tail clipping changes the comparison test and its source, not the coefficient class or packing data. NB2's nested-cylinder iteration now gives an intrinsic exponent beta in(0,min(1,sigma)), followed by the Euclidean exponent alpha=beta/(1+sigma). The fixed interior covering proves APP1.3 in every dimension, including d=2,3.

## APP6 -- Scope and examples

Consecutive pieces whose lengths decrease geometrically toward an endpoint satisfy APP1.1 with A=2+(1-r^theta)^(-1) when successive lengths have ratio at most r<1: a test interval meets at most two pieces partially, and the complete intervening pieces are a geometric sum with largest length at most the test length. Arbitrary different phase vectors and measurable coefficient functions may be assigned to these pieces. Countably many switches, including their accumulation times, are thus genuinely allowed.

For N equal pieces filling a time window the packing quotient is N^(1-theta). Therefore the theorem gives no uniform constants for unrestricted increasingly rapid switching. It also does not represent a general coefficient depending on all of t,x by one affine phase on each piece. The finite approximants have a uniform occupation modulus because of the quantified packing condition; an actual process or occupation theorem for the original countably switched custom cutoff has neither been needed nor asserted. The exact full target remains unresolved.
