# Exact reset-label moment and dissipation identities

**Status: AUXILIARY DERIVATION, author checked; no observability inequality claimed.** This note records the actual two-law identities behind the proposed refreshment route. It does not replace the shared dynamics by Brownian motion, assume receiving-density uniform integrability, or assert that finitely many moments close the target problem. The principal estimates are uniform in a microscopic finite-activity cutoff; the missing spatial mixing implication is stated explicitly.

The setting below uses actual finite-rate jump processes so that the relative-variance identity has the already checked finite-activity justification in `finite_activity_overlap.md`. Extending a prospective final observability estimate to CB7's infinite small-jump baseline would be a separate approximation/interface step. No such estimate is proved here.

## RL1 — Exact model and moment bounds

Work in one spatial and one velocity dimension, with periodic position `x in T` and real velocity. Fix `0<sigma<2`, `0<epsilon<L<infinity`, and a Borel even increment density

\[
J_\epsilon(t,x,v,w)
=k(t,x,v,w)|w|^{-1-\sigma}
   \mathbf1_{\{\epsilon\le|w|\le L\}},
\quad \lambda\le k\le\Lambda.
\]

The upper jump cutoff L is fixed in this note. Fix `q>0` and add a rate-q velocity reset to a fixed compactly supported probability density `rho_*(u)`, with

\[
\int u\rho_*(u)du=0,\qquad
\kappa_*=\int u^2\rho_*(u)du>0.
\]

The generator on classical tests is

\[
\mathcal B_t\phi
=v\partial_x\phi
+\int[\phi(x,v+w)-\phi(x,v)]J_\epsilon(t,x,v,w)dw
+q\left(\int\phi(x,u)\rho_*(u)du-\phi(x,v)\right).
\tag{RL1.1}
\]

There is an explicit nonexplosive process: finite original-jump proposals, deterministic transport, and independent rate-q reset marks. All claims below concern this same actual generator for both labels. Assume initial densities with finite sixth velocity moment whose equal mixture is strictly positive almost everywhere. The individual labeled densities need not be positive everywhere and may have disjoint supports. The finite jump kernel and reset gain preserve absolute continuity, and the transport is volume preserving. The no-proposal term gives `p_t(x,v)>=exp[-(Q_epsilon+q)t]p_0(x-tv,v)>0` almost everywhere, where `Q_epsilon=Lambda int_{epsilon<=|w|<=L}nu(dw)`. Thus the posterior is defined uniquely up to a receiving Lebesgue-null set.

Set

\[
a_2(t,x,v)=\int w^2J_\epsilon(t,x,v,w)dw,
\qquad
a_4(t,x,v)=\int w^4J_\epsilon(t,x,v,w)dw.
\]

Uniformly in epsilon,

\[
0\le a_2\le A_2:=\frac{2\Lambda}{2-\sigma}L^{2-\sigma},
\qquad
0\le a_4\le A_4:=\frac{2\Lambda}{4-\sigma}L^{4-\sigma}.
\tag{RL1.2}
\]

When `epsilon<=L/2`, a_2 also has a positive lower bound depending only on lambda,sigma,L. Increment evenness gives the exact identities

\[
\mathcal B_t v=-qv,
\qquad
\mathcal B_t v^2=a_2+q(\kappa_*-v^2),
\]

\[
\mathcal B_t v^4=6v^2a_2+a_4
 +q\left(\int u^4\rho_*(u)du-v^4\right).
\tag{RL1.3}
\]

Velocity cutoffs followed by the bounded-jump moment recursion justify these tests. In particular

\[
\mathbb E V_t^2
\le e^{-qt}\mathbb E V_0^2
+(\kappa_*+A_2/q)(1-e^{-qt}),
\tag{RL1.4}
\]

and fourth and sixth moments are bounded on every fixed interval by constants independent of epsilon. The original jumps have no affine-velocity source. This exact cancellation, rather than a diffusion-limit approximation, is the reason the first moment is useful.

## RL2 — Two labels and the reset dissipation

Let `mu_t^0,mu_t^1` be two probability laws of (RL1.1). Put

\[
P_t=\tfrac12(\mu_t^0+\mu_t^1),\qquad
Q_t=\tfrac12\mu_t^1,
\quad b_t=\frac{dQ_t}{dP_t},\quad0\le b_t\le1,
\]

and write `p(t,x,v)` for the density of P. The quadratic posterior functional

\[
R(t)=\int b_t^2\,dP_t
\]

obeys the finite-activity identity

\[
R(s)-R(t)=\int_s^t\mathcal E(u)du,
\qquad \mathcal E=\mathcal E_J+\mathcal E_R\ge0,
\tag{RL2.1}
\]

where

\[
\mathcal E_J(t)=\int p(t,x,v)\int
 J_\epsilon(t,x,v,w)[b_t(x,v+w)-b_t(x,v)]^2\,dw\,dx\,dv,
\]

\[
\mathcal E_R(t)=q\int p(t,x,v)\int\rho_*(u)
 [b_t(x,u)-b_t(x,v)]^2\,du\,dx\,dv.
\tag{RL2.2}
\]

This is the outgoing-weight identity from FA1 for the full finite-rate kernel, now including the reset. The reset is not increment-even, but the posterior identity requires no such symmetry. Use the same Borel posterior representative in the incoming values and the identity, as specified there; positive mixture densities eliminate an ambiguity on receiving Lebesgue-null sets. The transport term cancels under its volume-preserving flow. No Lebesgue lower bound on p is used.

At a point `(t,x)` with positive projected density define

\[
\rho=\int p\,dv,\quad
\beta=\rho^{-1}\int b p\,dv,\quad
\overline b=\int b(t,x,u)\rho_*(u)du,
\]

\[
F=\int(b-\beta)^2p\,dv.
\]

The exact reset variance decomposition is

\[
\frac{\mathcal E_R(t)}q
=\int_{\mathbb T}\left[
F+\rho\operatorname{Var}_{\rho_*}(b)
+\rho(\beta-\overline b)^2\right]dx.
\tag{RL2.3}
\]

Hence, in addition to the weighted conditional variance F, it controls a fixed receiving-velocity law:

\[
\int F\,dx\le\mathcal E(t)/q,
\qquad
\int\rho\int(b(t,x,u)-\beta)^2\rho_*(u)du\,dx
\le\mathcal E(t)/q.
\tag{RL2.4}
\]

For `rho=0` set beta and all density-weighted quantities equal to zero; the formulas retain their meaning. These estimates are exact for the actual pair and uniform in epsilon.

## RL3 — The coupled moment system and controlled defects

For P set

\[
m=\int vp\,dv,\quad S=\int v^2p\,dv,\quad
T_3=\int v^3p\,dv,\quad A=\int a_2p\,dv.
\]

For Q use the same integrals with `bp`. The rigorous weak moment equations, as distributions in `(t,x)`, are

\[
\partial_t\rho+\partial_xm=0,
\qquad
\partial_tm+\partial_xS=-qm,
\]

\[
\partial_tS+\partial_xT_3
=A+q(\kappa_*\rho-S),
\tag{RL3.1}
\]

and exactly the same equations for Q, with its own moments and source. No derivatives of k or conditional means occur.

Define actual label defects

\[
j=\int v(b-\beta)p\,dv,\quad
\vartheta=\int v^2(b-\beta)p\,dv,\quad
\zeta=\int v^3(b-\beta)p\,dv,\quad
\xi=\int a_2(b-\beta)p\,dv.
\]

Then the exact labeled system can be written without differentiating beta:

\[
\partial_t(\beta\rho)+\partial_x(\beta m+j)=0,
\]

\[
\partial_t(\beta m+j)+\partial_x(\beta S+\vartheta)
=-q(\beta m+j),
\]

\[
\partial_t(\beta S+\vartheta)
+\partial_x(\beta T_3+\zeta)
=\beta A+\xi+q(\kappa_*\beta\rho-\beta S-\vartheta).
\tag{RL3.2}
\]

All products here are integrable functions defined by the displayed moments. Thus (RL3.2) is valid for merely measurable coefficients and densities in the stated finite-activity model; it is not formal multiplication of a distribution by a nonsmooth beta.

Pointwise Cauchy–Schwarz gives

\[
|j|^2\le SF,\quad
|\vartheta|^2\le M_4F,\quad
|\zeta|^2\le M_6F,\quad
|\xi|^2\le A_2^2\rho F,
\tag{RL3.3}
\]

where `M_k(t,x)=int |v|^k p(t,x,v)dv`. If

\[
D_{s,t}=R(s)-R(t),
\]

then (RL2.4), the velocity moment bounds, and Cauchy–Schwarz in spacetime imply

\[
\int_s^t\!\int (|j|+|\vartheta|+|\zeta|)\,dx\,du
\le C\sqrt{(t-s)D_{s,t}/q},
\]

\[
\int_s^t\!\int|\xi|\,dx\,du
\le A_2\sqrt{(t-s)D_{s,t}/q}.
\tag{RL3.4}
\]

The first constant uses the appropriate uniform sixth-moment bound. Thus small actual label loss forces the labeled moments to be proportional to the unlabeled moments, with quantitative errors. Unlike a free-standing moment model, these defects are tied to the outgoing jump dissipation of the same two forward laws.

If beta and the moments are additionally smooth and rho is positive, one may legitimately subtract beta times (RL3.1). With `u=m/rho`, this yields

\[
\rho(\partial_t\beta+u\partial_x\beta)=-\partial_xj,
\]

\[
\left(S-\frac{m^2}{\rho}\right)\partial_x\beta
=-(\partial_t+q)j-\partial_x\vartheta+u\partial_xj.
\tag{RL3.5}
\]

These last differentiated formulas are **only** the smooth-case interpretation. In the general case (RL3.2) is the valid statement; no product involving a distributional derivative of beta or u is asserted.

## RL4 — What is still missing

For equal binary initial labels with disjoint initial supports, `R(0)=1/2`. Set `D_t=1/2-R(t)`. The exact conditional-variance decomposition is

\[
\int\rho\beta(1-\beta)\,dx
=D_t+\int F\,dx.
\tag{RL4.1}
\]

The spatial overlap of the two label laws is

\[
O_t=2\int\rho\min(\beta,1-\beta)dx.
\]

Consequently a lower bound on this overlap, averaged in time, would combine with RL2 and the already checked RV6 mechanism to force a positive actual label loss. Conversely, if the total loss is tiny, RL4.1 says that the projected posterior beta is almost binary in the actual projected measure, while RL3.4 says that its moment flux defects are small.

The second-moment equation supplies a positive reset temperature `q kappa_* rho`, but it does **not** by itself give a lower bound on the conditional variance `S/rho-(m/rho)^2`, or justify differentiating a nonsmooth conditional mean. The uncontrolled transport of the stress remains in RL3.1. Therefore neither (RL3.5) nor the unconditional velocity variance bound can be promoted to a spatial Poincare or observability inequality by this note.

In particular the following conclusion is not proved: a structural lower bound on label loss over a fixed time interval for all nearby opposite starts of the reset dynamics, uniform in epsilon and in the full coefficient. Weak convergence of a large-q position rescaling to Brownian motion would also not establish it, because microscopic label separation can disappear under weak convergence. A successful continuation must use the actual coupled identities and dissipation to exclude that separation, not only identify the unlabeled limiting moments.

The truncations and global reset used here must also be handled explicitly before any target consequence: removing original jumps larger than L has a uniform finite-rate path error `O(Lambda T L^{-sigma})`, while the global compact-destination reset has a bounded likelihood ratio relative to the original stable kernel only on bounded incoming velocities, as recorded in FR3–FR6. The lower finite-activity cutoff was chosen for the rigorous posterior chain rule; no cutoff passage is silently assumed.

## RL5 — A quantitative consequence: spatial overlap transfers without velocity tails

The reset gives an exact improvement of the general fiber estimate used in RV6/FA3. No velocity-radius truncation or omitted-small-jump error is needed in this step. For arbitrary overlapping initial labels put

\[
A_0=\tfrac12-R(0),\qquad D_t=R(0)-R(t).
\]

For any measurable `I subset [0,T]`,

\[
\boxed{\quad
(|I|+q^{-1})D_T
\ge\frac14\int_I O_t\,dt-|I|A_0.
\quad}
\tag{RL5.1}
\]

Indeed variance decomposition and `beta(1-beta)>=min(beta,1-beta)/2` give

\[
\frac{O_t}{4}
\le\int\rho\beta(1-\beta)dx
=A_0+D_t+\int Fdx
\le A_0+D_T+\mathcal E(t)/q.
\]

Integrating and using (RL2.1) proves (RL5.1). Thus, if a separate argument supplied `int_I O_t dt>=o |I|` and `A_0<=o/8`, the actual modified process would satisfy

\[
D_T\ge\frac{o|I|}{8(|I|+q^{-1})}>0.
\tag{RL5.2}
\]

Its two full phase-space endpoint laws would then have overlap at least `2(A_0+D_T)`, since

\[
1-\|\mu_T^1-\mu_T^0\|_{\rm TV}
=2\int\min(b_T,1-b_T)dP_T
\ge2\int b_T(1-b_T)dP_T
=2(A_0+D_T).
\]

This conclusion concerns the actual shared reset generator, including its arbitrary original state-dependent jump coefficients. It is uniform in epsilon. The finite-rate likelihood comparisons in FR1–FR6 could then transfer the resulting common part back to the original dynamics after their bounded-base and truncation interfaces were checked. The required positive spatial overlap is still not established here; (RL5.1) isolates exactly what remains rather than replacing it by a weak diffusion limit.

## RL6 — An exact martingale corrector and its label budget

Lift the periodic spatial path continuously to the real line, writing `Xtilde_t=Xtilde_0+int_0^t V_s ds`; the coefficients are still evaluated modulo the spatial period. Define

\[
Z_t=\widetilde X_t+V_t/q.
\]

This is a square-integrable martingale after subtracting its initial value. Indeed transport contributes V to its drift, the original even jumps contribute zero, and reset contributes `q E[(U-V)/q]=-V`. Its predictable quadratic-variation density is exactly

\[
\frac{d\langle Z\rangle_t}{dt}
=\frac{a_2(t,X_t,V_t)}{q^2}
 +\frac{\kappa_*+V_t^2}{q}
\ge\frac{\kappa_*}{q}.
\tag{RL6.1}
\]

The finite second-moment bound RL1.4 justifies the square-integrable statement and optional conditional second-moment identity. In particular, for deterministic `s<t`,

\[
\mathbb E[(Z_t-Z_s)^2\mid\mathcal F_s]
\ge\kappa_*(t-s)/q.
\tag{RL6.2}
\]

There is also a precise forward-martingale formulation of the posterior-label loss. Let the binary initial label be `L in {0,1}` with equal probabilities and conditional initial laws `mu_0^0,mu_0^1`; include L in the initial filtration. At terminal time T let `B=b_T(X_T,V_T)=E[L|X_T,V_T]`. Then

\[
\mathbb E(L-B)^2=\tfrac12-R(T)=A_0+D_T.
\]

Let `U_t=E[B|F_t]`, a bounded forward martingale in the full labeled filtration. The Markov property says its value after time zero depends on the current state through the common future evolution; its initial value need not equal L. Conditional projection gives

\[
\mathbb E(U_t-L)^2\le A_0+D_T,
\qquad
\mathbb E\langle U\rangle_T
=\mathbb E(B-U_0)^2\le A_0+D_T.
\tag{RL6.3}
\]

For this finite-jump model both martingales have jump quadratic covariation; transport introduces no martingale part. The Cauchy–Schwarz inequality for their predictable bracket measures therefore yields

\[
\mathbb E\operatorname{Var}_{[0,T]}\langle U,Z\rangle
\le\sqrt{(A_0+D_T)\,\mathbb E\langle Z\rangle_T}.
\tag{RL6.4}
\]

One can verify this directly at the jump kernel: the cross density is the rate integral of `(Delta U)(Delta Z)`, its absolute value is at most the geometric mean of the two squared-increment rate integrals, and Cauchy–Schwarz is then applied in expectation and time. The upper bracket in RL6.1 is controlled by RL1.4. These facts retain the actual shared generator and do not require a Markovian projection of Z alone.

The lower variance (RL6.2) still does not imply label observability. Z is a martingale with hidden coordinate V, and `Xtilde=Z-V/q`; microscopic information in that correction cannot be discarded for arbitrary bounded receiving tests. For instance an instantaneous test depending only on X has zero increment at every velocity jump, even though Z has the strictly positive bracket (RL6.1). Transport subsequently generates velocity dependence, but a quantitative estimate for that transfer is exactly the missing step. Thus neither RL6.2 nor a weak Brownian limit is being substituted for RL5's spatial-overlap premise.
