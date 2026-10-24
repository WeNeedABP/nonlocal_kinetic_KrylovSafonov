# Holder continuity across one prescribed closed focus

Status: complete candidate, root2026-10-24; independent audit pending. This is a proper subclass of the target, including the terminal-concentration example, not a theorem for arbitrary independent x,v dependence.

## CFH1 — Partial theorem

Fix any real T_*. In addition to the target hypotheses suppose, for t!=T_*,

\[
 K(t,x,v,v+w)=b(t,x+(T_*-t)v,(T_*-t)w)|w|^{-d-\sigma},
 \qquad \sigma=2s,
 \tag{CFH1.1}
\]

where b is measurable, even in its last argument, globally defined in its phase variable, and between lambda and Lambda. At t=T_* any admissible kernel is allowed. There is no need to define b at zero increment. Then the target Holder estimate holds, in the local C1(t,x)/C2(v) classical domain specified in XH1/CB7, with constants only d,s,lambda,Lambda, independent of T_* and every coefficient oscillation scale. The solution and source need not have the special phase dependence. Their norms remain essential norms; exterior receiving values are bounded measurable.

The substantive dependency is CFO1–CFO6 in `closed_focus_occupation.md`, frozen `89101a60b6afba1373f5c74e6b8c69d73a740373`. The remaining interfaces are checked below.

## CFH2 — Actual cutoffs and null sets

Choose a Borel representative of b, symmetrize and clip it to[lambda,Lambda]. For t!=T_* the maps y=x+(T_*-t)v and z=(T_*-t)w preserve null sets in the relevant variables. Fubini therefore preserves the original collision equation at almost every base. Changing the coefficient at the single focus time to lambda is also harmless for the a.e. equation and essential bounds.

Extend b globally in its phase variable and in time, retaining CFH1.1. Extending the coefficient by lambda outside a base-velocity ball would generally destroy closure and is not used. Use the physical increment cutoff k_delta=lambda for|w|<delta and the original represented coefficient otherwise. CFO3 verifies that this cutoff retains closed phase, with transformed threshold delta|T_*-t|.

The global actual process is full additive lambda-stable velocity noise plus accepted independent finite proposals of intensity(Lambda-lambda)1_(|w|>=delta)|w|^(-d-sigma)dw dt. Its full phase-space endpoint law is absolutely continuous at every positive elapsed time by XH2/TR3's last-proposed-jump argument. Position dependence does not affect that argument: after conditioning on the whole finite proposal configuration, the state after its last proposal uses only the past baseline, while the final independent integrated baseline increment has a density. Thus full and stopped occupation avoid every spacetime null set from every deterministic start, including a start at the focus. No uniform joint density estimate is asserted.

## CFH3 — Occupation and supersolution comparison

CFO4–CFO6 prove the normalized PO modulus

\[
 \mathbb E\int_0^{1\wedge\tau}1_E(r,X_r)dr
 \le\min\{1,C|E|^{1/(D+1)}\},\qquad
 D=d(1+\sigma)/\sigma,
 \tag{CFH3.1}
\]

uniformly over all real focuses, deterministic starting points, cutoffs and forward/backward conventions. They use the spatial density bound C min(elapsed time,distance to focus)^(-D) away from two time layers of total length at most3epsilon. No density at the focus is needed. CFO6 proves closure under Galilean scaling, with new focus(T_*-t0)/r^sigma, so the same modulus is available in every comparison cylinder.

Use XH4's actual-kernel comparison, not CB7b's extremal selection. After clipping exterior values to the essential solution bound and normalizing, let|u|<=1 on the full velocity strip and H be its essential source bound. For either sign g=1+/-u+H(t+1) is nonnegative and Tg-L_k g>=0 almost everywhere. Take a smooth velocity cutoff0<=chi<=1 equal to one on all comparison velocities and supported inside the classical region, and put G=chi g. There TG=Tg and L_kG<=L_kg. The actual cutoff error satisfies

\[
 |L_{k_\delta}G-L_kG|
 \le C_{d,\sigma}(\Lambda-\lambda)
 \|D_v^2G\|_{\infty,\mathrm{compact}}\delta^{2-\sigma}
 =e_\delta\longrightarrow0.
 \tag{CFH3.2}
\]

Therefore G_delta=G+e_delta(t+1) is nonnegative and TG_delta-L_(k_delta)G_delta>=0 almost everywhere on the comparison bases. CFH2 gives zero actual occupation to its exceptional set. The classical stopped jump formula gives supersolution comparison from every start. Nonnegative spatial cutoffs equal to one on the comparison geometry justify global testing; velocity overshoots retain nonnegative values. No exterior differentiability or pointwise representative bound on h is used.

CB2–CB5 now apply with full ellipticity, uniform confinement/open-box support, actual Markov restart, CFH3.1 and this comparison. Their half-measure-to-point constant c_* is independent of delta. Sending delta to zero for each fixed test removes only e_delta. Taking H<=c_*/2 gives CB6's one-scale oscillation improvement for this subclass.

## CFH4 — Iteration and scope

NB2's tail clipping changes the source, not the coefficient. CFO6 proves that kinetic scaling and Galilean translation preserve CFH1.1, with an arbitrary transformed real focus and the same ellipticity bounds. Hence every iteration step remains in the class just treated. Its intrinsic exponent beta0 in(0,min(1,sigma)), fixed interior covering and Euclidean conversion give alpha=beta0/(1+sigma) and

\[
 \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C\bigl(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}\bigr).
 \tag{CFH4.1}
\]

No limiting rough process is used: only each classical test's cutoff error tends to zero. Continuity includes interior focus-time points despite the a.e. coefficient repair there. This improves the earlier single-focus-horizon coupling to a Holder theorem on every interval, including intervals crossing the focus. It is consistent with concentrated terminal marginals at exactly the focus, a time of zero occupation length. The closed Markov phase Y=X+(T_*-t)V remains an additional hypothesis; the unrestricted target is unresolved.
