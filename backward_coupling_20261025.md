# First affine-phase capture for arbitrary kinetic coefficients

Date: 2026-10-25. Author: `/root/backward_coupling`.

**Status: written auxiliary proof, self-checked; separate review requested.**
The estimate below applies to the full coefficient class at every finite small-jump cutoff. It stops at its first phase meeting. It does not supply an endpoint contraction, a synchronous continuation after that meeting, or the target Holder estimate.

## BC25.1 — Actual full-class setup

Write sigma=2s, nu_d(dw)=|w|^(-d-sigma)dw. Let a globally extended Borel increment coefficient satisfy lambda<=k_delta<=Lambda, increment evenness, and k_delta=lambda on |w|<delta. The forward kinetic law is

    dX_t=V_t dt,
    velocity compensator k_delta(t,X_t,V_t,w) nu_d(dw)dt.

It exists by the full additive lambda-stable baseline plus finite accepted residual proposals, as constructed in SK2 of `same_kernel_coupling_bridge.md` (8534bd3914824215dbe715243d7f41e839c21089). No spatial or velocity continuity is required. A backward law is obtained by the usual time and velocity reflection; the calculation here is written forward.

Fix T>0 and two deterministic starts. Put

\[
 a(t)=T-t,\qquad Y_t^i=X_t^i+a(t)V_t^i,
 \quad D_t=Y_t^1-Y_t^2,\quad A_t=V_t^1-V_t^2.
\]

Up to T/2, a lies in [T/2,T], and dD_t=a(t)dA_t. The two instantaneous jump kernels of Y are even and between lambda a(t)^sigma nu_d and Lambda a(t)^sigma nu_d. They may depend on the entire corresponding kinetic state. They are NOT asserted to define a closed Markov process in Y.

Use the reset/doubling baseline coupling from SCP2 and FC5 at every state D!=0. In velocity increments its two channels use shift D/a(t): they send the phase difference D to zero or 2D with equal rates

\[
 c_{d,\sigma}\lambda a(t)^\sigma |D|^{-\sigma}.
\]

Synchronize the remaining common intensity and use the even unmatched residuals. Stop this coupling at its first phase meeting

\[
 \tau=\inf\{t\ge0:D_t=0\},
\]

or at T/2. After that stop any ordinary valid joint continuation may be used, for example independent copies. Nothing below describes the difference after the stop.

The exact marginal and compensation calculations are those of SCP2/FC5; they need only the two instantaneous even kernels, not closure in the phase variable. Actual construction is also unchanged up to tau. Residual proposals occur at a bounded rate depending on delta. Between them, D changes only by resetting or doubling; the doubling rates decrease geometrically and the deterministic factor a(t)^sigma remains bounded on [0,T/2]. Thus no off-diagonal event explosion occurs before the stop. The common velocity Levy increments have their ordinary well-defined construction. This establishes an actual pair of kinetic laws, not only a formal difference generator.

## BC25.2 — Uniform capture and maximal estimates

The FC5 positive-second-difference bound supplies structural gamma in (0,min(1,sigma)) and c>0 such that, for D!=0 and t<=T/2,

\[
 \mathcal L^{pair}_t |D|^\gamma
 \le -c a(t)^\sigma |D|^{\gamma-\sigma}.
 \tag{BC25.1}
\]

Indeed the reset/doubling contribution is
c_(d,sigma)lambda a^sigma(2^gamma-2)|D|^(gamma-sigma), whereas the unmatched even residual is at most C_(d,sigma)gamma(Lambda-lambda)a^sigma|D|^(gamma-sigma). Choosing gamma small gives the inequality. Transport of D vanishes exactly.

Absorb D at tau for estimating it; this is only an auxiliary stopped difference, not a claim about either marginal after tau. The annular localization and nonnegative-supermartingale argument of SCP5 apply. Consequently, with

\[
 M_D=\sup_{0\le t\le\tau\wedge T/2}|D_t|,
\]

one has, for 0<t<=T/2,

\[
 \mathbb P(\tau>t)
 \le C\min\left\{1,
 \frac{|D_0|^\gamma}{T^\gamma t^{\gamma/\sigma}}\right\},
 \tag{BC25.2}
\]

and, for 0<p<gamma/sigma and 0<q<gamma,

\[
 \mathbb E(\tau\wedge T/2)^p
 \le C_p(|D_0|/T)^{\sigma p},
 \qquad \mathbb E M_D^q\le C_q|D_0|^q.
 \tag{BC25.3}
\]

For completeness, stop additionally at |D|>=R. Since gamma-sigma<0, BC25.1 bounds the mean stopped duration by C T^(-sigma)|D_0|^gamma R^(sigma-gamma); the supermartingale maximum gives exit probability at most |D_0|^gamma R^(-gamma). Choosing R proportional to T t^(1/sigma), and integrating the resulting tail, proves BC25.2--3. All constants are independent of delta and of coefficient oscillations. If D_0=0, tau=0 and the displayed formulas have their zero interpretation.

## BC25.3 — Exact hidden-velocity bound at the capture time

Integration by parts before tau cap T/2 gives

\[
 A_t=A_0+\frac{D_t}{T-t}-\frac{D_0}{T}
       -\int_0^t\frac{D_u}{(T-u)^2}du.
\]

On S={tau<=T/2}, use D_tau=0 and D_0=Delta X_0+T A_0:

\[
 A_\tau=-\frac{\Delta X_0}{T}
         -\int_0^\tau\frac{D_u}{(T-u)^2}du,
 \qquad
 \Delta X_\tau=-(T-\tau)A_\tau.
 \tag{BC25.4}
\]

There is no coefficient derivative and no Markovian-projection step in this identity. For every

\[
 0<\beta<\frac\gamma{1+\sigma},
\]

Holder's inequality with exponents (1+sigma)/sigma and 1+sigma, followed by BC25.3, yields

\[
 \mathbb E[1_S|A_\tau|^\beta]
 \le \frac{|\Delta X_0|^\beta}{T^\beta}
 +C_\beta\frac{|D_0|^{(1+\sigma)\beta}}
                 {T^{(2+\sigma)\beta}}.
 \tag{BC25.5}
\]

The strict beta range ensures both required moments are strictly below their endpoints: beta(1+sigma)/sigma<gamma/sigma for the stopped time and beta(1+sigma)<gamma for M_D. In detail,
E[(tau cap T/2) M_D]^beta <= C (|D_0|/T)^(sigma beta)|D_0|^beta, and |T-u|>=T/2 supplies the factor T^(-2beta).

Set

\[
 r=|\Delta V_0|+|\Delta X_0|^{1/(1+\sigma)},
 \quad T=Ar^\sigma,\quad A\ge1.
\]

For r>0, |D_0|<=(1+A)r^(1+sigma), so

\[
 \mathbb P(S^c)\le C A^{-\gamma/\sigma},\qquad
 \mathbb E[1_S|\Delta V_\tau|^\beta]
 \le C_\beta A^{-\beta}r^\beta.
 \tag{BC25.6}
\]

Thus arbitrary full-class coefficients admit a high-probability first affine-phase capture whose hidden velocity discrepancy is small. This generalizes only the stopped part of FC1--FC2; FC3's endpoint conclusion still needs its closed-phase hypothesis.

## BC25.4 — The exact obstruction to treating this as contraction

The spatial identity in BC25.4 gives, using BC25.5 at exponent beta/(1+sigma),

\[
 \mathbb E[1_S |\Delta X_\tau|^{\beta/(1+\sigma)}]
 \le C_\beta r^\beta.
 \tag{BC25.7}
\]

There is no decaying power of A: the factor T^(beta/(1+sigma)) from the remaining flight cancels the A-decay of the smaller velocity power. Capture leaves the pair on the infalling manifold Delta X=-(T-t)Delta V, rather than near the full diagonal in the kinetic metric.

A proposed proof must not synchronize the two laws after capture. Equal Y values need not make their full coefficients agree; the hidden velocities and positions still differ. At fixed cutoff the unmatched residual may immediately split the phase again, and its rate is not uniformly bounded as delta decreases. Nor can one prescribe a finite-rate reset at the predictable instant Delta X crosses zero (KP3).

The elementary open-ball steering alternative also does not automatically imply a fractional-distance contraction. If a block proof supplies only probability p(epsilon) of distance<=epsilon r and a failure distance bound Mr, its estimate is p(epsilon)epsilon^beta+(1-p(epsilon))M^beta. Its derivative at beta=0 is p(epsilon)log epsilon+(1-p(epsilon))log M, whose sign is not controlled by p(epsilon)>0. In particular a power-small steering probability as epsilon tends to zero does not force that derivative negative. This is a calculation about that coarse bound, not an impossibility theorem for endpoint couplings.

## BC25.5 — Remaining precise research question

Can the infalling relation at BC25.4 be used in a renewed capture/flight construction that decreases the FULL kinetic distance, while retaining the actual unmatched residual at every stage? The stopped estimates above provide the first stage and quantify both its success and its hidden error. They do not establish that renewal estimate. Broad instantaneous angular-profile searches remain parked; no previous failed search is being promoted to a no-go theorem.

Load-bearing proofs inspected: SCP1--6 in `scalar_coupling_probe.md` (45292c4a2feb92d0188446803beb88193493c48b); FC1--FC5 in `focusing_coupling_probe.md` (d23a8fa861a6001693c303b3f300c2a46d23c454); SK1--4 in `same_kernel_coupling_bridge.md` (8534bd3914824215dbe715243d7f41e839c21089). No external theorem is needed for this stopped extension. The current exact target remains unresolved.
