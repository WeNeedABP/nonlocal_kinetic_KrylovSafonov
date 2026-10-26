# Focused source-scope addendum

Checked by `/root`, 2026-10-26, during the active second window.
This supplements the earlier source check; it is not an exhaustive
literature verdict. Search results were verified against the primary
equations and assumptions below.

- Batisse, Guillin, Nectoux and Wu, *On some topological and spectral
  properties of kinetic Langevin processes driven by Levy noises*,
  arXiv:2604.05598v1, https://arxiv.org/html/2604.05598v1 .
  The abstract and equation (1.1) use dX=V dt,
  dV=B(X,V)dt+dL with ADDITIVE Levy noise. Roughness is in the drift.
  The rotationally invariant stable case with index>1 has the stated
  weak existence/strong Feller results. This is not the target's
  arbitrary state-dependent jump intensity.

- Jabir, Kinzebulatov and Yue, *Kinetic SDEs and kinetic Fokker-Planck
  equations with critical Morrey-type drifts, and local blow-ups*,
  arXiv:2610.17319v1, https://arxiv.org/pdf/2610.17319 .
  Pages1--2 and equations (1.1)--(1.2) use the LOCAL operator
  partial_t+v dot grad_x-Delta_v and Brownian noise. The critical
  Morrey drift has an explicit smallness hypothesis. The fractional
  representation mentioned in its abstract is not a fractional
  velocity collision kernel. It does not supply the target estimate.

- Hou and Zhang, *Heat kernel estimates for nonlocal kinetic operators*,
  arXiv:2410.18614v1, https://arxiv.org/html/2410.18614v1 .
  Section1.1, equations (1.4)--(1.10), define a Levy measure
  nu(dw)=kappa(w)|w|^(-d-alpha)dw and the additive process
  (integral L_s ds,L_t). The variable named x in kappa(x) is the
  JUMP variable, not the kinetic base position. Remark1.2 allows time
  dependence of this jump profile; it does not add arbitrary
  (position,velocity) dependence. Its sharp density estimates do not
  justify a full-class density bound.

These three sources give no replacement for the missing actual spatial
observability step. The earlier scope checks concerning pair symmetry,
antisymmetric forms, and the local Hao--Zhang theorem remain unchanged.
No new theorem from these papers is used in KPF or the posterior proofs.
