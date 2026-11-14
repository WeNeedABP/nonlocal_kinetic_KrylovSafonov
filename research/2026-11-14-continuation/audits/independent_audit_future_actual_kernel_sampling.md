# Independent audit of future actual-kernel sampling

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Source: FOK v1, `614a362d7bc7141b57123b585efe676eeb96247a`,
`notes/future_actual_kernel_sampling_preserves_native_fine_budget.md`.
Outcome: **PASS**, within the source's stated auxiliary scope.
No correction requested. The cross-prior calibration is not closed.

## 1. Exact kernels, mass and native fine geometry

I reconstructed the future sampling kernel from its hazard density and
actual terminal atom. Its total sampling mass is exactly one. The
transition is the SAME original q transition started at the current
parent; future first-source births are absent from this kernel.

The observation mass at a future state is at most C g(V_s). The
original ground potential bound gives P^q_(t,s)g<=exp(C(s-t))g,
so integrating the actual future law and its probability sampling
measure proves the required CURRENT-parent domination C g(V_t).
This pays the sharp-decoder bad-parent indicator with the unchanged
linear native fidelity. It neither treats g as a conserved original
mass nor conditions on a rare future event.

I checked the moment argument against PME v1,
`1f641d29c99f84b4187d8cc7f23164539dfb0820`, Section 2.
For 0<p<min(1,sigma), its per-cohort original small-martingale and
large-jump estimates give a uniform maximal velocity p-moment.
Consequently |X_s-X_t|^p<=tau^p sup_(t<=r<=T)|V_r|^p supplies FOK9.
The two other displacement terms are tau_s W_s and epsilon Z, and
IRA's complete convolution bounds apply to both k and |W_s|^p k.
Since tau_s<=tau, FOK10 follows uniformly over the sampling measure.
No unweighted first velocity moment is used.

The mass and displacement bounds are exactly the native classifier's
two inputs. Hence the stated constant fine budget uses the current
physical time and current parent X, and remains uniform in the hazard
and the positive terminal floor. I also checked the h=1 specialization
against RFM v1, `1951095a5668be709884e1e06e2d21cfcbed7d55`, Section 1;
its finite mass, compact source floor and fixed-floor chain rule are
available without an output weight.

## 2. Literal source floor and its parameter dependence

Under FOK12, restrict the initial receiver to a fixed velocity ball.
Uniform original phase moments put a positive fraction of each future
law in one fixed phase ball. On the retained age, phase and output
sets, the complete independent reference kernel has a positive
minimum. Equivalently change variables to W=(f-x-epsilon Z)/tau_s
and restrict |Z|<=1. This proves the displayed common-output source
floor separately for each retained color, without a propagated phase
density lower bound.

For kappa=c/(tau z), direct integration gives survival
(z(tau)/z(tau_f))^c and coarse stop probability
1-(z(tau)/z(c_0 tau))^c. The latter is positive on the fixed birth
strip and tends to zero with c. The source correctly preserves this
dependence. No conclusion is drawn by taking c to zero while holding
the floor fixed.

## 3. Complete current and source-free Jensen identity

Differentiating the lower time limit of the future integral gives
-kappa H. Differentiating its survival factor gives kappa Z, including
the terminal atom. The exact backward equation is therefore

    D_q Z=kappa(Z-H),  Z(t_b)=H(t_b).

Pairing with the forward original population gives
tilde p_i'=kappa(tilde p_i-p_i)+s_tilde_i. The literal birth source
appears once. The Brier perspective has bounded gradient
(tilde u^2,(1-tilde u)^2), yielding the reverse current

    tilde R_tau=kappa[R-tilde R+C(p|tilde p)]-S_tilde.

The cross-prior calibration has the displayed PLUS sign. Fixed-floor
L1 absolute continuity and the perspective concavity sandwich justify
the chain rule, including zero or one-color times.

After all original births, M_tP^q_(t,s)=M_s, so the density mixture
FOK19 is valid. Its Jensen excess E equals the positive averaged
squared posterior discrepancy, including the terminal atom. Subtracting
the scalar resolvent current gives E_tau=kappa(C-E). Therefore

    C=E-(z/c)E_z,
    int_(z0)^M C=(1+1/c)int_(z0)^M E
                   -[M E(M)-z0 E(z0)]/c.

The sign of the upper boundary and its vanishing at the actual terminal
atom are correct. Since 0<=E<=tilde R, the uniform finite fine integral
of calibration follows. Before the source-free strip this mixture
formula would need the missing future births; the source explicitly
does not use it there.

## 4. Scope retained by the audit

FOK proves a new positive observation construction with a uniform
native fine budget, genuine source floor, exact current and finite
cross-prior fine calibration budget. That budget need not vanish with
the native error. It cannot be discarded from the upper current or
identified with a separately fitted posterior at one future time.
The source states these limits correctly. This audit establishes no
new signed-current inequality or resolution of the exact target.
