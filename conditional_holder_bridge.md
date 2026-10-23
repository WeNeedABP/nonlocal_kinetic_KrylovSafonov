# Conditional completion from projected occupation to Holder continuity

**Post-audit status ledger.** The independent written review in `conditional_bridge_audit.md` (blob `8c1d7e9e0b7f355ff52271a7a02770f720f3e257`) found **NO_GAP_FOUND** for the revised proof at whole-file blob `a9215b8527295624d8b2de630e715b0af747a5be`, in the precise classical domain stated in CB7. Its final conclusion is conditional on uniform PO for the explicit finite-perturbation class (CB7.1); CB7 removes the separate evolution premise E and repairs both essential-norm interfaces. The original CB1–CB6 status paragraphs below are retained as proof history and are superseded by CB7 and this ledger. This is a written independent-agent audit, not formal verification. The exact target and PO remain unresolved. This ledger is the only edit after the audited version.

**Status: CANDIDATE CONDITIONAL THEOREM.** This file supplies the growth and covering steps between the projected occupation hypothesis and the exact target. It does not prove the projected occupation hypothesis or construct an evolution for every measurable kernel. The proof was written by `theorem_interface`; an independent audit is requested. Write `sigma=2s`.

## CB1 — Exact additional premises and conclusion

Use the kernel class in `checkpoint.md`, with no transpose symmetry or regularity in the base variables. The following two premises are additional and remain unproved here.

**E: stopped evolutions and classical comparison.** For every globally extended kernel in this class there is a nonexplosive, time-inhomogeneous strong Markov evolution with `dX=V dt`, pure-jump velocity, zero continuous martingale covariance, zero velocity drift under symmetric compensation, and jump compensator

\[
 k(t,X_{t-},V_{t-},w)|w|^{-d-\sigma}\,dw\,dt,
 \qquad \lambda\le k\le\Lambda,\quad k(w)=k(-w).
\]

The same assertion holds for the time-reversed coefficient fields needed to run backward characteristics. Equivalently, the backward process started at `(t,x,v)` has physical time `t-r`, spatial drift `-V`, and the original kernel evaluated at that physical time. Stopping inside an equation cylinder gives the Dynkin comparison for bounded classical supersolutions. The selections admit the strong Markov conditional restart used below. Extending the kernel outside an equation cylinder by a constant admissible kernel is allowed; comparison is used only up to exit from a compact subcylinder. These are existence/representation premises, not conclusions drawn from formal characteristics alone.

**PO: uniform normalized projected occupation.** There is a nondecreasing function `Omega(q)->0` as `q->0`, depending only on `d,sigma,lambda,Lambda`, such that every such stopped evolution, in every translated and scaled unit kinetic box, satisfies

\[
 \mathbb E\int_0^{\theta\wedge\tau}
 1_B(r,X_r)\,dr\le\Omega(|B|).
 \tag{CB1.1}
\]

Here `0<theta<=1`, the process starts in the central half of the spatial and velocity balls, `tau` is exit from those unit balls, and `B` is any Borel subset of the corresponding time-space box. The assertion includes the backward-characteristic convention. Under velocity scaling `r`, time scales by `r^sigma` and spatial position by `r^(1+sigma)`: the physical version has right side

\[
 r^\sigma\Omega\!\left(|B|/r^{\sigma+d(1+\sigma)}\right).
\]

Requiring PO for the fixed proportional subballs below is equivalent to changing its modulus by fixed structural rescalings. No occupation bound for the full joint law is assumed.

**Conditional conclusion.** E and PO imply the one-scale oscillation statement OS in `nonlocal_bridge.md`. Consequently its independently audited NB2 tail iteration gives the exact target Holder estimate, with constants depending only on `d,s,lambda,Lambda` and the structural modulus in PO. If PO's modulus depends only on those four parameters, so do the final constants. The only analytic premises in this theorem are E and PO; the covering theorem cited in CB5 is purely geometric.

## CB2 — Open-box accessibility from the characteristics

The following support fact is used only for open boxes, never for arbitrary measurable receiving sets.

Consider a compact family of starting states, a time interval `T in [Tmin,Tmax]` with `Tmin>0`, and an open target position-velocity box. Suppose piecewise constant velocity paths can connect these states to the target at time T while staying a fixed positive distance inside an ambient position-velocity box. The paths can be chosen with finitely many jumps, uniformly bounded velocities, uniformly positive separation of their jump times, and all nonzero jump sizes bounded below. Then there is `p_support>0`, uniform over the admissible kernels and the family, such that the actual process stays in the ambient box and belongs to the target at time T with probability at least `p_support`.

All configurations used below meet this elementary controllability condition. A useful explicit construction first moves at the starting velocity, then uses two consecutive cruise velocities `u+a e` and `u-a e` for equal durations, and finally the target velocity. The value of u fixes the endpoint position. The three jumps occur at separated times. Choose a from a fixed finite list of positive values to keep each jump away from zero; at most two values can be forbidden by the starting and ending velocities. Shrinking the mark and time windows makes every such controlled path end inside the target. For a compact parameter family all margins and windows can be uniform. Large normalized boxes accommodate the cruise velocities. For the final macroscopic connection below all starts and targets are close to zero, and a small fixed wiggle keeps the entire path in `B_(1/2) x B_(1/2)`.

Here is a derivation that tolerates arbitrary measurable dependence of the residual intensity on the state. Fix the time and mark windows of such a controlled path, and let n be the number of prescribed jumps. Choose `a>0` smaller than half the smallest controlled jump. Write the original measure as P. Change only the finite-activity part `|w|>a` to a deterministic intensity `q(r,w) dr dw`: q is supported in the selected windows and mark balls and has integral one in each window. Keep the compensator of `|w|<=a` unchanged. The intensity ratio

\[
 Y(r,w)=\frac{q(r,w)}{k(r,Z_{r-},w)|w|^{-d-\sigma}}
 \quad (|w|>a)
\]

is bounded above by a fixed finite number Cq, and can be zero. The likelihood is

\[
 Z_T=\exp\!\left(\int_0^T\int_{|w|>a}
       [k(r,Z_{r-},w)|w|^{-d-\sigma}-q(r,w)]\,dw\,dr\right)
       \prod_{r\le T,\ |\Delta V_r|>a}Y(r,\Delta V_r).
 \tag{CB2.1}
\]

This is a mean-one nonnegative martingale. One direct justification is to write its stochastic exponential equation, stop at a bounded jump count, and then use the upper bound `R_a=C Lambda a^(-sigma)` on the original large-jump rate. That bound gives exponential moments of the jump count, so the stopped martingales are uniformly integrable. Integration by parts with compensated jump tests gives compensator q under `dQ=Z_T dP`. Small jumps have no common jump with the changed finite-activity component; their compensator and their compensated drift remain unchanged. This also proves the asserted change-of-measure rule without assuming any smooth stochastic flow.

Under Q, the prescribed large-jump counts have deterministic compensators, and their joint exponential generating functions are those of independent Poisson counts. The event A of exactly one jump in each window and no other large jump therefore has probability `p0=e^(-n)`, independent of a. No independence between A and the small-jump process is used.

The small compensated jumps form a square-integrable martingale M under Q, with

\[
 \mathbb E_Q\sup_{r\le T}|M_r|^2
 \le C(d,\sigma)\Lambda T a^{2-\sigma}.
\]

Their spatial error is bounded by `T sup|M|`. Choose a small enough that the probability of exceeding the fixed path tolerance is at most `p0/2`. Hence Q assigns probability at least `p0/2` to A together with the required small-error event. The controlled path then remains inside the ambient box and ends inside the target. On A, the likelihood satisfies

\[
 Z_T\le e^{R_aT}\max(1,Cq)^n.
\]

Thus the probability under P of the desired open-box event is at least

\[
 p_{\rm support}
 =\tfrac12p_0e^{-R_aT}\max(1,Cq)^{-n}>0.
 \tag{CB2.2}
\]

The constant can be very small, which causes no problem here. In particular the proof does not subtract a small-jump error from an original no-large-jump probability that itself tends to zero with a. It first controls that error under Q, where the prescribed-jump probability is fixed. The same argument applies with spatial drift `-V`. Kernel extensions are needed only to define the auxiliary global process; all successful paths stay in the region where the equation and the original kernel apply.

## CB3 — A nearly full cylinder makes an entire forward stack positive

Let

\[
 Q_r(z_0)=\{t_0-r^\sigma<t\le t_0,\quad |v-v_0|<r,
 \quad |x-x_0-(t-t_0)v_0|<r^{1+\sigma}\}.
\]

For an integer m define its stack

\[
 \overline Q_r^{\,m}(z_0)
 =\{0<t-t_0\le mr^\sigma,\quad |v-v_0|<r,
 \quad |x-x_0-(t-t_0)v_0|<(m+2)r^{1+\sigma}\}.
 \tag{CB3.1}
\]

There is `mu in (0,1/2)`, depending only on PO and the structural parameters, with the following property. For each fixed m there are `kappa_m>0` and a finite enlargement factor Lm such that every bounded nonnegative classical homogeneous supersolution g satisfies

\[
 |\{g>A\}\cap Q_r|\ge(1-\mu)|Q_r|
 \quad\Longrightarrow\quad
 g\ge\kappa_m A\quad\hbox{on }\overline Q_r^{\,m},
 \tag{CB3.2}
\]

provided its equation and nonnegativity are available on the intervening enlarged cylinder. Its velocity and position radii need only be fixed multiples `Lm r` and `Lm^(1+sigma) r^(1+sigma)`, and its time interval is a fixed multiple of `r^sigma`. The density threshold mu is independent of m; the factor kappa_m need not be.

It is enough to prove this at `r=1,z0=0`. Choose once a small central velocity ball `U=B_(1/4)`, its intrinsic spatial ball `W=B_( (1/4)^(1+sigma) )`, and a backward time window of length `T0=theta (1/4)^sigma` ending at physical time `-1/2`. Choose theta small enough for PH2 to give exit probability at most `1/4` from W x U when starting in the corresponding central half balls. The whole window lies inside Q1. Its volume is a fixed positive fraction of |Q1|.

Put `G={g>A}` in this window. Its missing volume is at most `mu |Q1|`. PH1's bad projection has measure at most `2 mu |Q1|/|U|`. The normalized PO bound therefore makes its expected occupation at most `T0/4` if mu is chosen sufficiently small. PH1 then gives a positive probability phit, independent of m, of reaching G before the end of the window and before exit.

Starting at any point of the stack, run the backward process to time `-1/2`. The time available belongs to `[1/2,m+1/2]`. CB2 gives a uniform positive probability, depending on m, of arriving in the central half of W x U without exiting a fixed enlarged box. Conditional restart and the preceding PH1 bound give a probability at least `p_support(m) phit` of hitting G. Nonnegativity and the stopped supersolution comparison give (CB3.2) with this product as kappa_m. This also handles stack times arbitrarily close to t0: the hitting window is separated from t0 by a fixed fraction of the cylinder time length.

At a threshold boundary one may use `g>=A` by continuity or increase/decrease the threshold slightly and pass to a limit. Only an open receiving set and bounded stopping times enter the comparison. All velocity exits are retained in the stopped representation and have nonnegative g-values; they are never discarded with an unjustified zero boundary value.

## CB4 — A high cylinder cannot have a large radius when a later value is small

Choose m later as in CB5. There is a sufficiently small fixed `rstar>0` and an early cylinder

\[
 Q^-:=Q_{r_*}(-3/4,0,0),
 \qquad Q^+:=Q_{r_*}(0,0,0),
\]

such that all enlarged cylinders used below lie inside `(-1,0] x B_(3/4) x B_(3/4)`. Nonnegativity is required at all velocities at the same admissible time-space points. Decrease rstar after fixing m and the finite support constants so that `m rstar^sigma`, every expansion-chain duration, and all enlarged spatial and velocity radii fit with a fixed margin. These are finitely many structural inequalities, so such an rstar exists.

There are constants `c>0,p>0` such that, for any `Q_r(z0) subset Q^-`,

\[
 |\{g>A\}\cap Q_r|\ge(1-\mu)|Q_r|
 \quad\Longrightarrow\quad
 \inf_{Q^+}g\ge c A r^p.
 \tag{CB4.1}
\]

Here is the full scale argument. Apply CB3 with stack length one. At the time `t1=t0+r^sigma`, g is at least `kappa_1 A` on a position-velocity box of radius comparable to r, centered on the characteristic with velocity v0. From a box of radius `2r` at time `t1+(2r)^sigma`, CB2 connects backward to that earlier positive box with a probability pg>0 independent of r. The same applies at each doubling. Thus after n doublings, g is at least `kappa_1 pg^n A` on the box of radius `2^n r` at the corresponding later time.

Stop when `2^n r` lies between `rstar/2` and `rstar`, with n=0 if r is already in this range. The total added time is at most

\[
 C_\sigma r_*^\sigma,
 \qquad C_\sigma<\infty,
\]

by a geometric sum. All intermediate paths stay in a structural enlargement of the largest box, hence within the chosen interior margin. From any point in Q+ a final CB2 connection, over a time bounded above and below by positive constants, reaches this last box. The centers and velocities of all last boxes belong to a fixed small compact neighborhood, so the final probability pf>0 is uniform. Consequently

\[
 \inf_{Q^+}g\ge p_f\kappa_1p_g^n A
 \ge c A r^p,
 \qquad p=\frac{-\log p_g}{\log2}>0,
\]

after absorbing powers of rstar into c. If necessary replace pg by a smaller number in (0,1), so p is strictly positive. This proves CB4.1. In particular, if `inf_(Q+) g<=1`, every such high-density cylinder satisfies

\[
 r\le C A^{-1/p}.
 \tag{CB4.2}
\]

This radius restriction, rather than an unexplained boundary truncation, controls the leakage in the covering step.

## CB5 — Verified geometric input and the complete level-set recurrence

The geometric input is Imbert–Silvestre, *The weak Harnack inequality for the Boltzmann equation without cut-off*, arXiv:1608.07571v3 (21 February 2019), Section 10, **Corollary 10.2**, with cylinders (10.1): [primary text](https://arxiv.org/html/1608.07571v3#S10). It applies to bounded measurable sets, with no PDE or kernel hypothesis. Its statement and the union-of-stacks argument in Lemma 10.9 were inspected. The exponent is exactly `sigma=2s` in (0,2); translations and kinetic scalings are the ones above.

The precise form needed here is: if `E subset F`, `E subset Q1`, and every `Q_r subset Q1` with `|E cap Q_r|>=(1-mu)|Q_r|` has `r<r0` and its entire stack (CB3.1) contained in F, then

\[
 |E|\le a_m\bigl(|F\cap Q_1|+C m r_0^\sigma\bigr),
 \qquad a_m=\frac{m+1}{m}(1-c_0\mu).
 \tag{CB5.1}
\]

The constants c0,C depend only on d,sigma. The larger x-radius in the stack is essential for different center velocities. The application below satisfies the assumption for every cylinder, including ones whose stack exits Q1. An inverted factor in one intermediate line of the online corollary proof is not used: its displayed statement and the preceding union bound give the factor `(m+1)/m` in (CB5.1). No weak Harnack or regularity theorem from that paper is being applied to the present kernels.

Choose the integer m so large that `a_m<1`; mu was already fixed independently of m. Now fix rstar as in CB4, and choose `M>max(2,2/kappa_m)`. Suppose g is a bounded nonnegative homogeneous supersolution with `inf_(Q+) g<=1`. Let

\[
 E_k=Q^-\cap\{g>M^k\},\qquad e_k=|E_k|/|Q^-|.
\]

For any cylinder Q contained in Q- with `|Q cap E_(k+1)|>=(1-mu)|Q|`, CB4.2 bounds its radius, relative to rstar, by

\[
 r/r_*\le C_0M^{-(k+1)/p}=:r_k.
\]

CB3 and the choice of M give `g>=kappa_m M^(k+1)>M^k` throughout its entire stack. Define F to be `{g>M^k}` in one fixed bounded interior region containing Q- and every such stack. Then `E_(k+1) subset F`, and `F cap Q^-=E_k`. For all sufficiently large fixed k the number rk is less than one. After scaling Q- to Q1, (CB5.1) gives

\[
 e_{k+1}\le a_m e_k+C_1 b^k,
 \qquad b=M^{-\sigma/p}\in(0,1).
 \tag{CB5.2}
\]

Increase that finite starting index, if necessary, so that also `m r_k^sigma<=1`. This is the small-thickness regime in the geometric leakage estimate; its constants are then uniform in k. All constants, including the starting index, are independent of g and of the kernel. Choose `q in (max(a_m,b),1)`. Then

\[
 e_k\le C_2q^k\quad(k\ge0).
 \tag{CB5.3}
\]

For completeness, choose C2 large enough for the finitely many initial indices and for `C2(q-a_m)>=C1`. If the bound holds at k, then

\[
 e_{k+1}\le a_m C_2q^k+C_1b^k
 \le (a_mC_2+C_1)q^k\le C_2q^{k+1}.
\]

This proves the recurrence without an unspecified ink-spots iteration or an assumption that the level set fills a macroscopic cylinder.

Choose a fixed integer k0 with `C2 q^k0<1/2`, and put `cstar=(2M^k0)^(-1)`. If

\[
 |\{g\ge1\}\cap Q^-|\ge\tfrac12|Q^-|,
\]

then necessarily

\[
 \inf_{Q^+}g\ge c_*.
 \tag{CB5.4}
\]

Indeed if the infimum were smaller, `g/cstar` would have late infimum less than one, while its set above `M^k0` would contain the displayed half-measure set. This contradicts CB5.3. This is the required half-measure-to-point implication.

## CB6 — Oscillation, the source, and the nonlocal tail

Let u satisfy the OS hypotheses: `|u|<=1` on `[-1,0] x B1 x R^d`, `Au=h` in Q1, and `|h|<=epsilon0`. In Q-, at least one of `{u>=0}` and `{u<=0}` has measure at least half. Choose the corresponding sign and define

\[
 g=1\mathbin{\pm}u+\varepsilon_0(t+1).
\]

This function is bounded, nonnegative at every velocity throughout the required time-space strip, and satisfies `Ag>=0`. On the selected half of Q- it is at least one. CB5.4 therefore gives, on Q+,

\[
 1\mathbin{\pm}u\ge c_* -\varepsilon_0.
\]

Choose `epsilon0<=cstar/2`. The original opposite bound on u then yields

\[
 \operatorname{osc}_{Q^+}u\le2-c_*/2
 =2(1-c_*/4).
\]

Thus OS holds with `rho=rstar` and `delta=cstar/4`. Every successful comparison path lies inside the compact spatial equation region; paths exiting it or jumping to exterior velocities contribute only nonnegative values of g. There is no unprescribed spatial boundary datum or assumption of a zero velocity tail.

Finally apply NB2 in `nonlocal_bridge.md`, whose conditional tail clipping and scaling proof has an independent audit in `partial_audit.md`. That argument reduces the oscillation in nested kinetic cylinders, controls the clipping source from exterior velocities using the two-sided stable upper bound and an exponent below sigma, and converts the kinetic modulus to a Euclidean Holder exponent below one on the exact interior set in the target. It requires precisely OS with a globally bounded velocity strip, which CB6 supplies. No additional cancellation, kernel continuity, or velocity moment assumption enters this final step.

## Remaining status

If the written CB2–CB6 proof passes audit, the probabilistic route has the explicitly isolated analytic requirements E and PO. Both remain additional hypotheses. The earlier failure of full-joint forward uniform integrability does not prove or refute PO. This conditional theorem is not a resolution of the user’s exact question until those hypotheses are established for every kernel in the target class, or another complete route is supplied.

## CB7 — For classical solutions, a finite-perturbation approximation removes E

**Status: CANDIDATE strengthening, proposed by the root worker and written out here; separate audit requested.** Under the classical regularity specified below, the independent evolution premise E is unnecessary. It is enough to establish PO uniformly for the following explicitly constructible subclass:

\[
 k_\delta(t,x,v,w)=\lambda\quad (|w|<\delta),
 \qquad \lambda\le k_\delta\le\Lambda\quad (|w|\ge\delta),
 \qquad k_\delta(w)=k_\delta(-w),
 \tag{CB7.1}
\]

where `delta>0` may vary arbitrarily and the coefficient above delta is merely measurable. The modulus in PO must be independent of delta and of that coefficient. This is still an unproved substantive requirement, not a conclusion of the construction.

The classical domain used here is local `C^1` regularity in t,x and `C^2` regularity in v, with these derivatives continuous on compact interior sets. More generally the proof uses continuity of the kinetic derivative and of the function, together with locally uniform absolute second-difference integrability and a small-increment integral tending uniformly to zero. Local `C^(sigma+epsilon)` velocity regularity is another sufficient formulation when interpreted with the usual derivatives at integer thresholds. If the word classical is instead intended to permit only conditionally convergent principal values with none of this local uniform absolute control, this strengthening does not assert that extension.

### CB7a: an explicit evolution for the subclass

For a fixed delta, take an additive symmetric Levy process in velocity with measure `lambda 1_(|w|<delta) |w|^(-d-sigma)dw`. Independently take a Poisson proposal measure for `|w|>=delta` with intensity `Lambda |w|^(-d-sigma)dw dt`, and independent uniform acceptance marks. Its total rate is finite. Between proposal times set `dX=V dt` and add only the prescribed small-jump Levy increments to V. At each proposal of w accept with probability `k_delta(t,X,V,w)/Lambda`.

There are finitely many proposals on every bounded interval, so this is an explicit recursive measurable construction even when the acceptance function is arbitrary measurable in the state. Between proposals the additive evolution is unique. The resulting time-inhomogeneous family is strong Markov by restart of the independent noises; no stochastic-flow regularity is being inferred. It has the displayed jump compensator, no continuous martingale part, and zero velocity drift under symmetric truncation. Evenness cancels every finite annular compensation term. Stable upper bounds give nonexplosion on bounded intervals. The construction works after arbitrary measurable admissible extensions outside the comparison region and for backward spatial drift as well.

For a bounded function classical on a compact comparison region, stopped Dynkin comparison follows from the Levy jump formula there and finite-proposal recursion. When its velocity extension has compact support inside the classical region, the jump formula has no exterior-regularity issue. This is precisely the situation constructed next.

### CB7b: remove an essential-source representative and select a kernel

First handle the essential norm of the solution itself. Put `M=||f||_(L infinity(D))`. Interior continuity gives `|f|<=M` at every equation point; the values at exterior velocities need not be continuous or satisfy this pointwise bound. Replace f globally by its pointwise clipping to `[-M,M]`. This leaves f and its derivatives unchanged in the equation region. The clipping changes f only on a joint Lebesgue-null subset of D. By Fubini, for almost every `(t,x)` it changes f on a null set of receiving velocities, so the collision integral at every fixed interior base velocity is unchanged there. In the compact comparison region the altered receiving velocities are separated from the base velocity, making this an ordinary absolutely convergent tail integral. Thus the equation is preserved almost everywhere, with the same essential source bound. The original and clipped solutions agree throughout the interior set where the final Holder norm is asserted. If M=0, interior continuity already gives the trivial zero conclusion.

Normalize this clipped function, using the essential source norm as well, to obtain a classical interior solution u with `|u|<=1` pointwise on the entire velocity strip and `H=||h||_(L infinity)<=epsilon0`. For either sign set

\[
 g=1\mathbin{\pm}u+H(t+1).
\]

It is nonnegative at all velocities, and `Tg-L_Kg>=0` almost everywhere on the equation region. The essential norm is used here; a pointwise bound on an arbitrarily chosen representative of h is not assumed.

Take a smooth velocity cutoff `0<=chi<=1` which equals one on a neighborhood of the closed ball `B_(3/4)` and vanishes outside `B_(9/10)`, and put `G=chi g`. All early, late, support-chain and stopping regions used above can be fixed strictly inside `B_(3/4)`. At each such base point, `G=g`, `TG=Tg`, and nonnegativity gives

\[
 L_KG\le L_Kg.
\]

Define the translation-invariant lower extremal operator

\[
 \mathcal M^-G
 =\frac12\int
 \left[\lambda(\delta_wG)_+-\Lambda(\delta_wG)_-\right]
 |w|^{-d-\sigma}\,dw,
 \quad
 \delta_wG=G(v+w)+G(v-w)-2G(v).
\]

Then `TG>=M^-G` almost everywhere on the compact comparison region. Both TG and `M^-G` are continuous there. For the latter claim, use a common quadratic second-difference bound at small w, boundedness at large w, and dominated convergence; the cutoff keeps all nonzero velocity values inside the classical region. A continuous function nonnegative almost everywhere on an open set is nonnegative everywhere. Therefore

\[
 TG\ge\mathcal M^-G\qquad\hbox{at every comparison point}.
 \tag{CB7.2}
\]

This is the required repair for the essential-L-infinity source convention. It does not use avoidance of joint Lebesgue-null sets by an unknown rough evolution.

Choose the measurable even minimizing coefficient

\[
 k_{\min}(t,x,v,w)=
 \begin{cases}
 \lambda,&\delta_wG\ge0,\\
 \Lambda,&\delta_wG<0.
 \end{cases}
\]

Its operator on G is exactly `M^-G`. Replace this coefficient by lambda for `|w|<delta`, leaving it unchanged above delta, and extend it admissibly outside the comparison region. This produces a kernel of the explicit class CB7.1. On a fixed compact comparison region K, for delta smaller than its velocity margin,

\[
 0\le L_{k_\delta}G-\mathcal M^-G
 \le C_{d,\sigma}(\Lambda-\lambda)
       \|D_v^2G\|_{L^\infty(K')}\delta^{2-\sigma}
 =:\varepsilon_\delta\longrightarrow0.
 \tag{CB7.3}
\]

Here K' is a slightly larger compact region still inside the classical domain. The error constant may depend on this individual solution. It is sent to zero before taking any final estimate, and is not part of the uniform Holder constant. Under the more general absolute-integrability formulation, use the corresponding uniform small-increment integral instead of the displayed quadratic bound.

The function

\[
 G_\delta=G+\varepsilon_\delta(t+1)
\]

is bounded, nonnegative at all velocities, and satisfies `T G_delta-L_(k_delta)G_delta>=0` everywhere needed. The added term is independent of velocity, so its collision operator is zero. Although G has compact velocity support, this added constant presents no difficulty for the Levy jump formula. The construction and CB2–CB5 are therefore valid for G_delta without an independent assumption E.

### CB7c: pass to the original supersolution and obtain OS

On the fixed early and late cylinders the cutoff is one. If the selected sign has `{u>=0}` or `{u<=0}` on at least half of Q-, then `G_delta>=1` on that half. Assuming PO uniformly for CB7.1, the half-measure conclusion CB5.4 gives

\[
 g(t,x,v)+\varepsilon_\delta(t+1)\ge c_*
 \qquad\hbox{on }Q^+,
\]

with cstar independent of delta and of u. Sending delta to zero gives `g>=cstar` there. Taking `H<=cstar/2` now yields precisely the oscillation estimate in CB6, with the essential source norm. The audited NB2 argument then provides the stated target norm bound under this sole remaining PO premise.

Thus, in the usual classical domain, the completed conditional route has one substantive analytic bottleneck: a projected occupation modulus uniform over the explicit finite-perturbation class CB7.1, including arbitrary deterministic starting points and arbitrary measurable dependence of the finite-rate remainder on x. Neither that modulus nor the unconditional target estimate is proved here.
