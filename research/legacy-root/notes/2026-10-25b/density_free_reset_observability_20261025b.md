# Density-free reset energy for terminal prediction labels

Date: 2026-10-25. Author: `/root/extremal_profiles`. Status: complete auxiliary argument and explicitly conditional observability interface; separate audit requested. The exact target remains unresolved.

The repository's `reset_label_observability.md`, frozen baseline blob `955f6be41187618dcc24a1425aa9d038d6564c11`, already gives forward-posterior variance identities, moment defects, and a spatial-overlap transfer for finite-activity laws with positive mixture densities. Its RL6 supplies the related terminal-prediction martingale. This note isolates the **finite reset component** of that martingale by a direct Poisson covariance calculation. The original noise may have infinite activity, and no density or forward-posterior chain rule is required. It does not prove the missing spatial observability inequality.

## DFR1. Actual law, labels, and reset marks

Assume a specified nonexplosive kinetic Markov process with the original actual noise and an independent Poisson velocity-reset clock of rate \(q>0\). Each clock mark draws a velocity \(u\) from a fixed probability law \(H(du)\). The reset sends \((x,v)\) to \((x,u)\); the original state-dependent dynamics continue afterwards. They are not frozen or replaced by free flight. The argument works for either sign of the kinetic transport and uses no symmetry of the original kernel.

One may stop at exit from a fixed comparison region. In that case retain the exit time and full exit state as a frozen absorbing record, rather than merging unrelated exits into one cemetery point. Disable resets after exit. Require that resets from an alive state remain in the alive region; a receiving velocity ball strictly inside a cylindrical velocity domain has this property. A global Poisson proposal clock is still used, with the identity update at an absorbed record. Let \(\tau\leq T\) denote the active lifetime, with \(T\) also the fixed terminal observation time.

The underlying construction must have fresh original noise after a reset and the usual Markov conditional-expectation property. This holds for explicit independent-proposal/interlacing constructions, including the repository's actual linear-baseline approximants. No existence theorem for arbitrary raw measurable kernels is asserted. In these independent-driver constructions the original driving jump measures and the reset clock have no common time atoms: check this first on finite jump annuli, then take a countable union. Acceptance depending on the current state does not create new proposal times. The original state path itself is not claimed to be independent of the reset clock. These are the actual-noise and reset interfaces used below.

Let \(L\in\{0,1\}\) be an initial binary label of equal probabilities, with conditional initial laws \(\mu_0^0,\mu_0^1\). Include \(L\) in the initial filtration \(\mathcal F_0\). The two labels use the **same** subsequent dynamics. Let
\[
 B=\mathbb E[L\mid Z_T],\qquad
 D=\mathbb E(B-L)^2\in[0,1/4],
 \tag{1}
\]
where \(Z_T\) includes the frozen exit record if stopped. Conditional expectations are defined on standard Borel state spaces and need no receiving Lebesgue density.

Choose the bounded Borel Markov version
\[
 u(t,z)=\mathbb E_{t,z}[B(Z_T)],\qquad
 U_t=u(t,Z_t)=\mathbb E[B\mid\mathcal F_t].
 \tag{2}
\]
Here \(B(z)\) denotes a chosen Borel version of the terminal posterior. The conditional future law from every state used in a reset is the specified actual Markov law; this specifies receiving values, rather than evaluating an arbitrary equivalence class at new states. Any terminal-posterior null-set version gives the same expressions on the actual paths and reset-event compensators below.

Conditional Jensen immediately gives
\[
 \mathbb E(U_t-L)^2\leq D\quad(0\leq t\leq T).
 \tag{3}
\]

## DFR2. Reset energy from Poisson covariance, without a chain rule

Let \(\mathcal N(dt,du)\) be the independent reset-mark measure, of compensator \(q\,dt\,H(du)\). Put
\[
 g_t(u)=1_{\{t\leq\tau\}}
       [u(t,X_{t-},u)-u(t,X_{t-},V_{t-})],
 \tag{4}
\]
with value zero at absorbed records. The first \(u\) in \(u(t,x,u)\) denotes the function in (2), and its last argument denotes the reset mark. This is a bounded predictable integrand in the marked Poisson integral. Then
\[
 \boxed{\quad
 \mathbb E\int_0^T\!\int |g_t(u)|^2q\,H(du)\,dt\leq D.
 \quad}
 \tag{5}
\]

Here is a direct proof that avoids identifying the full jump quadratic variation of a possibly rough posterior field. For any bounded predictable mark test \(a_t(u)\), define
\[
 I_a=\int_0^T\!\int a_t(u)
                  [\mathcal N(dt,du)-q\,dt\,H(du)].
\]
The finite reset intensity and the Markov property at each reset event give
\[
 \mathbb E[B I_a]
 =\mathbb E\int_0^T\!\int a_t(u)
  [u(t,\mathcal R_u Z_{t-})-u(t,Z_{t-})]q\,H(du)\,dt,
 \tag{6}
\]
where \(\mathcal R_u\) is the reset map, equal to the identity on absorbed records. To verify (6), condition \(B\) on the full filtration just after each reset: its conditional expectation is \(u(t,\mathcal R_u Z_{t-})\). Apply the Poisson compensation formula to the resulting predictable function of pre-state and mark. In the compensator term condition at a deterministic time before the mark, giving \(u(t,Z_{t-})\) for \(dt\)-almost every time. Countably many original jump times have zero \(dt\)-measure. All integrands are bounded, so the finite clock rate justifies these steps directly.

Take \(a=g\). Since \(L\) is initially measurable and a compensated Poisson integral is a martingale, \(\mathbb E[L I_g]=0\). Equation (6), Poisson isometry and Cauchy–Schwarz give
\[
 E_g:=\mathbb E\int_0^T\!\int g_t(u)^2q\,H(du)dt
 =\mathbb E[(B-L)I_g]
 \leq\sqrt D\sqrt{\mathbb E I_g^2}
 =\sqrt D\sqrt{E_g}.
\]
Thus \(E_g\leq D\). No square integrability of an original collision-energy random variable is used. Infinite original jump activity contributes neither a divergent likelihood nor an omitted reset term to this proof.

## DFR3. Exact conditional variance decomposition

Let \(P_t^{\rm live}\) be the alive sublaw of the equal mixture. Disintegrate it as
\[
 P_t^{\rm live}(dx,dv)=\eta_t(dx)\pi_{t,x}(dv),
\]
where \(\pi_{t,x}\) is a probability for \(\eta_t\)-almost every \(x\). Define
\[
 a(t,x)=\int u(t,x,w)H(dw),\qquad
 \beta(t,x)=\int u(t,x,v)\pi_{t,x}(dv).
\]
For each such base, the identity for two independent draws is
\[
 \iint[u(t,x,w)-u(t,x,v)]^2H(dw)\pi_{t,x}(dv)
 =\operatorname{Var}_{\pi_{t,x}}u
  +\operatorname{Var}_H u+(\beta-a)^2.
 \tag{7}
\]
It follows from (5), in particular, that
\[
 \int_0^T\!\int\eta_t(dx)
       \int|u(t,x,v)-a(t,x)|^2\pi_{t,x}(dv)\,dt
 \leq D/q.
 \tag{8}
\]
The conditional-velocity variance and the fixed receiving-law variance in (7) have the same budget. All measures may be singular in position or velocity. This is the density-free analogue of the reset part of RL2, applied to the terminal-prediction martingale rather than a forward label posterior.

## DFR4. Projected occupation overlap forces terminal label loss

Let \(\nu_i\) be the alive spacetime-position occupation measure for label \(i\):
\[
 \nu_i(A)=\mathbb E\!\left[\int_0^\tau
       1_A(t,X_t)dt\,\middle|\,L=i\right],\qquad i=0,1.
\]
Its total mass is at most \(T\). Equations (3) and (8), remembering that the mixture weights are \(1/2\), give
\[
 \int a^2\,d\nu_0+\int(1-a)^2\,d\nu_1
 \leq4(T+q^{-1})D.
 \tag{9}
\]
Indeed the two label-conditioned contributions of \((U-L)^2\) sum to at most \(2TD\), and those of \((u-a)^2\) sum to at most \(2D/q\); apply \((r+s)^2\leq2r^2+2s^2\).

For any two finite measures, the common-part inequality in ESO4 says
\[
 \tfrac12\|\nu_0\wedge\nu_1\|
 \leq\int a^2\,d\nu_0+\int(1-a)^2\,d\nu_1.
\]
Consequently
\[
 \boxed{\quad
 D\geq\frac{\|\nu_0\wedge\nu_1\|}{8(T+q^{-1})}.
 \quad}
 \tag{10}
\]
The corresponding terminal full-state overlap \(O_T\) satisfies
\[
 O_T=2\mathbb E\min(B,1-B)\geq2\mathbb E[B(1-B)]=2D.
 \tag{11}
\]
For originally distinct point starts, (10) therefore has no initial-overlap correction and no positive-initial-density hypothesis. The same inequality remains valid for arbitrary initial laws, with their initial prediction uncertainty already included in \(D\). The constants are uniform in any regularization of the original noise for which the actual reset construction is defined.

## DFR5. Concrete observability obligations and scope

A structural lower bound \(\|\nu_0\wedge\nu_1\|\geq c_*>0\) for selected nearby comparison starts would close (10), and the finite-rate comparisons in `refreshment_probe.md` or the classical-solution interface in FRE would transfer that gain to the original equation. This lower overlap is still unproved.

There is a direct martingale formulation that avoids postulating receiving Lebesgue densities. For equal **deterministic** point starts and the terminal posterior in (1),
\[
 \mathbb E[B\mid L=1]=1-2D,\quad
 \mathbb E[B\mid L=0]=2D,\quad
 \operatorname{Var}(U_0)=\tfrac14(1-4D)^2,
 \quad\operatorname{Var}(B)=\tfrac14-D.
 \tag{12}
\]
For example, the genuinely additional observability estimate
\[
 \operatorname{Var}(U_0)
 \leq C_{\rm obs}E_g+\theta\operatorname{Var}(B),
 \qquad 0\leq C_{\rm obs}<\infty,\quad 0\leq\theta<1,
 \tag{13}
\]
uniform for one structural stopped region, time, reset law and class of nearby starts, would force positive label loss. Indeed (5), (12), and \((1-4D)^2/4\geq1/4-2D\) imply
\[
 D\geq\frac{1-\theta}{4(C_{\rm obs}+2)}.
 \tag{14}
\]
Equation (13) is an explicit **unproved premise**, not a consequence of the bracket budget. It asks the kinetic transport to make initial positional information visible to the reset velocity channel. The arbitrary residual collisions have been retained in \(u\) and in the actual law throughout.

The already checked RCI example shows why a fixed cost per isolated spatial crossing is false, and the RL moment identities show why a positive corrected-position martingale bracket alone is insufficient. Weak proximity of spatial laws, even to a common diffusion limit, gives no common part and proves neither (10)'s missing premise nor (13). This note removes the density/finite-original-activity chain-rule interface; it does not establish structural observability or the exact target.
