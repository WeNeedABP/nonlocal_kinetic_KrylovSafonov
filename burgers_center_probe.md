# One-sided transport signs in the moving-center barrier

Version BC1, 2026-10-23. This refines the auxiliary PS3a barrier. It does not identify the conditional mean velocity of a kinetic law with an entropy Burgers solution. That identification, or an alternative low-variance estimate, remains unproved.

## BC1 — Smooth Burgers centers need only an upper derivative bound

**Status: CHECKED direct refinement of PS3a by its author.** Retain all process, stopping-region, and kernel hypotheses of PS3a. Suppose the bounded \(C^1\) center \(a\) solves \(a_t+aa_x=0\), and only its positive derivative satisfies \(a_x\le A\), \(A\ge0\). No lower bound on \(a_x\) enters the following estimate:
\[
\mathbb E\int_0^\tau\mathbf1_{\{|V_t-a(t,X_t)|<r\}}dt
\le C(1+AT)r^\kappa,
\qquad 0<r\le1.
\tag{BC1.1}
\]
Here \(\tau\le T\), velocities and the center are bounded before stopping, and the positive exponent and constants have the VS4/PS3a dependencies.

Indeed at every base point the uncapped part of the velocity barrier is
\[
W_r=c_*r^\kappa[M-\phi_r(y)],\quad
y=v-a(t,x),\quad \phi_r(y)=(r^2+y^2)^{p/2},
\]
where \(p>0\) and the cap lies outside the fixed base-coordinate region. Exactly,
\[
YW_r=c_*r^\kappa\phi_r'(y)y a_x.
\]
Since \(0\le y\phi_r'(y)\le C\) on that region, this gives the one-sided estimate \(YW_r\le Cr^\kappa A\), regardless of the negative part of \(a_x\). Combine it with \(-L_KW_r\ge\mathbf1_{|y|<r}\), and apply the same bounded stopped Dynkin formula as PS3a. If derivatives are not globally bounded on the open region, localize first to compact subregions where they are bounded; the upper estimate has constants independent of this localization, and bounded convergence removes it whenever those subregions exhaust the stopped path.

Thus compression has a favorable sign for this barrier. An estimate using \(\|a_x\|_\infty\) is stronger than necessary in the smooth case.

## BC2 — The exact sign across a downward Burgers shock

**Status: CHECKED algebraic/distributional sign, not a stochastic testing theorem.** Let a smooth shock curve \(x=\gamma(t)\) separate smooth Burgers states \(a_-(t)>a_+(t)\), with Rankine–Hugoniot speed
\[
c(t)=\gamma'(t)=\tfrac12(a_-(t)+a_+(t)).
\]
At a fixed velocity \(v\), write the two traces of the same barrier as
\[
W_\pm(v)=c_*r^\kappa[M-F_r(v-a_\pm)],
\]
where the capped radial function \(F_r(y)\) is even and nondecreasing in \(|y|\). The transport derivative has a shock contribution
\[
(v-c)[W_+(v)-W_-(v)]\,\delta_{x=\gamma(t)}.
\tag{BC2.1}
\]
This contribution is nonpositive. If \(v>c\), then \(|v-a_+|\ge|v-a_-|\), so \(W_+\le W_-\); if \(v<c\), both inequalities reverse. At \(v=c\) the product vanishes. This reasoning remains valid when the cap makes the monotonicity non-strict.

The sign agrees with BC1: a downward shock is a concentrated negative spatial derivative, so it should help the upper generator inequality. An upward shock has the opposite sign and cannot be discarded.

## Why this is not yet the rough-center lemma

The distributional inequality in BC2 cannot automatically be integrated against an arbitrary singular projected occupation measure. In particular, the value of the center and barrier on the shock itself must be specified; paths may meet or follow that curve, and the composition with a discontinuous center is not covered by the ordinary smooth Dynkin formula. A monokinetic mass moving on the shock would have velocity \(c\), whereas the two traces are \(a_-\) and \(a_+\). Defining the center on the shock to be \(c\) raises the barrier at \(v=c\) from its common trace \(M-\phi_r((a_--a_+)/2)\) to \(M-\phi_r(0)\), ignoring its positive prefactor. Thus this value is not obtained simply by taking either one-sided barrier trace. A proof for BV entropy centers needs a justified approximation/composition argument, including any time spent on the shock. Neither BC2 nor a heuristic viscous approximation supplies that argument as written.

More fundamentally, MI2 only proves that a singular projected component is monokinetic with a measurable conditional mean. It gives no entropy admissibility, one-sided derivative bound, or decomposition into regular Burgers shocks for that mean. Consequently, even a full BV version of BC1 would not by itself close the low-variance remainder. BC1 and BC2 provide exact signs for a prospective structural argument, and no projected uniform-integrability conclusion is claimed.
