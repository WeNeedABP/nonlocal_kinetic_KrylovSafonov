# Full-mark fixed-envelope rows inherit the small-contrast spatial column bounds

Date: 2026-11-15 UTC.
Author: /root/lag_flux.
Abbreviation: **CFE**, version 1.
Status: exact extension of the audited CFR/AFC calculation through the audited MTE and MTS interfaces; fresh audit requested.

Provenance: /root proposed combining the two existing interfaces after the fresh CFR audit. The author checked the positive-word routing and the actual-law limit below. CFR v1 and its audit remain frozen. MTE's shared provenance and MTS's existing fresh audit are retained in their own notes.

## 1. Statement with the complete row

Let d>=1, 0<sigma<2, a_0>0, and let nu_sigma be the complete symmetric stable reference measure with symbol |eta|^sigma. Fix finitely many vectors xi_j,zeta_j in R^d. Let gamma_j(w)>=0 be fixed Borel even functions with

    sum_j gamma_j(w)<=1.

Let a_j(r,w) be complex Borel functions, even in w, with

    |a_j(r,w)|<=gamma_j(w)

for all physical times on the finite strip under consideration. Define the ORIGINAL row

    q(r,x,v,w)=a_0+epsilon Re sum_j a_j(r,w)
                     exp(i[xi_j.x+(zeta_j-r xi_j).v]).        (CFE1)

All physical marks are included. In particular neither the gamma_j nor the a_j need have support of finite nu_sigma intensity. The global transport is X'=V on R_x^d times unwrapped R_v^d. There is no periodic-velocity or modified-transport substitution.

There is a structural epsilon_*>0, depending only on d,sigma,a_0, such that if |epsilon|/a_0<=epsilon_*, the actual conservative law from any finite signed phase measure of total variation at most M has an a.e.-time spatial density satisfying, on every fixed strip h<r<2h,

    integral_h^(2h)||rho(r)||_(H^s_x)^2 dr <= C_s M^2,
                                  0<=s<1/8,                (CFE2)

and

    ||rho||_(L^q_r C_b^alpha_x)<=C_(q,alpha) M,
    1<=q<1+1/(4d),
    0<=alpha<(d+1/4)/q-d.                                  (CFE3)

The constants are independent of the finite template count, all phase centers, all temporal and mark variation of the a_j, and all initial positions, velocities and moments. They retain the structural and strip dependence of CFR/AFC.

For positive initial data this also gives the arbitrary-measurable-set spacetime upper bound

    integral_h^(2h) mu_r^X(E_r) dr <= C M |E|^(1/2),          (CFE4)

and the mixed-norm occupation bound against tests in L^(q')_r L^1_x supplied by CFE3. These remain upper column estimates, not lower overlap or the repository's Holder target.

The fixed positive envelope and fixed phase centers are hypotheses. A mere timewise bound sum_j|a_j(r,w)|<=1 need not provide these envelopes. No replacement of those hypotheses by the distinct PTF/FMR single-frequency hypotheses is made here.

## 2. Finite physical activity: exact positive routing

First suppose all the amplitudes vanish outside a fixed set of finite physical intensity. The actual perturbation is then a bounded finite-rate perturbation of the complete stable baseline, so the exact finite-row Dyson expansion applies to the same original law.

For each label define its nonnegative full-symbol envelope

    A_j(eta)=integral gamma_j(w)[1-cos(eta.w)]nu_sigma(dw).

Then sum_j A_j(eta)<=|eta|^sigma. The complex coefficient associated with either sign of the j-th spatial/velocity phase is bounded in absolute value by A_j(eta)/2. This is the same OUTGOING-frequency symbol and factor one-half as in MTE; the time-dependent complex amplitude is inside the physical mark integral before taking this bound.

Thus the complete positive-word majorant uses the full probability mark kernel

    P_eta(dw)=[1-cos(eta.w)]nu_sigma(dw)/|eta|^sigma,

followed by the label j with probability gamma_j(w) and an independent fair sign. The unassigned probability kills the word. Overlapping templates introduce no extra total mass because their gamma weights sum to at most one.

This routing is independent of the latent joint frequency-time input once the sampled physical mark is recorded. The fixed xi_j,zeta_j determine the prefix update. Time dependence of a_j has already been removed by the single fixed envelope majorant, so no unrecorded physical-time variable enters the reference label kernel.

Consequently every CFR step remains unchanged: its convex partition, complete holding/mark reference, exact horizon halfspace, negative-volume potential, full-input likelihood moment and joint block localization. The constants depend on the envelope only through sum gamma_j<=1. In particular the small-contrast threshold does not deteriorate with the number or overlaps of templates.

CFR5, including its FIRST absolute-Fourier block estimate, therefore holds in this finite-activity envelope class. CFR's density identification and AFC's scalar time interpolation and Fourier inversion give CFE2--4.

## 3. Full activity is an actual-law passage

For delta>0 set

    a_(j,delta)(r,w)=1_(|w|>delta) a_j(r,w),
    q_delta=a_0+1_(|w|>delta)(q-a_0).                        (CFE5)

This restores the baseline at small physical marks. It does not delete those marks from the law. Since nu_sigma{|w|>delta}<infinity, Section 2 applies to q_delta with constants uniform in delta.

The row CFE1 is globally state-Lipschitz on every finite physical time strip. Indeed, for z=(x,v), z'=(x',v'),

    |q(r,z,w)-q(r,z',w)|
       <=|epsilon| sum_j gamma_j(w)
          |xi_j.(x-x')+(zeta_j-r xi_j).(v-v')|
       <=L_H |z-z'|,                                      (CFE6)

where L_H is finite because the list of centers is finite and r is in a finite strip. No derivative or continuity in r or w is required. L_H may be arbitrarily large; it will not enter the final estimate.

The original rows q and q_delta are both even in the physical increment and share the structural bounds a_0-|epsilon| and a_0+|epsilon|. Thus the audited MTS radial coupling applies exactly to CFE5. For each fixed k, finite horizon H and initial state, it gives convergence of the ACTUAL Fourier observable:

    E exp(i k.X_r^delta) -> E exp(i k.X_r),

uniformly for r<=H and initial states, with an error bounded by
C_(L_H,H)(1+|k|) delta^((2-sigma)/2). Integrating against an arbitrary signed initial phase measure gives the same convergence with its total-variation factor M. This is a coupling of original rows and complete tails; no projected generator or independent surrogate law is used.

For a fixed dyadic frequency annulus, pointwise convergence in (r,k) and Fatou's lemma pass both uniform CFR5 bounds:

    integral_h^(2h) integral_(N<=|k|<2N)|Phi_q(r;k)| dk dr
                                      <=C M N^(-1/4),
    integral_h^(2h) integral_(N<=|k|<2N)|Phi_q(r;k)|^2 dk dr
                                      <=C M^2 N^(-1/4).     (CFE7)

There is no need for a k-uniform coupling estimate over all frequencies, and no summation of its frequency-growing error. The individual Lipschitz constant is used only to obtain the fixed-k limit before Fatou. The resulting constants in CFE7 are the uniform finite-activity constants and hence do not depend on L_H.

Finally use total-variation contraction |Phi_q|<=M, CFR's Fourier/measure identification and the same dyadic summations. This proves CFE2--4 for the full-mark actual law.

## 4. Scope and continuation

CFE removes finite physical activity and permits overlapping fixed positive envelopes with arbitrary Borel time/mark amplitudes. This is a genuine full-tail actual-law conclusion, uniformly in every finite phase library.

It does not show that an arbitrary bounded measurable row has a fixed positive Fourier envelope with the required small total amplitude. It does not treat arbitrary time-dependent centers in the joint-frequency reference. It does not assert that the initial phase density exists, nor that its spatial density is uniformly bounded at each time. The asserted norms are essential in time.

A separate future extension to an infinite library or a continuum Fourier kernel would require its own fixed-envelope finite-approximation or direct positive-word argument and actual-law stability. It is not inferred merely from a uniform bound on a formal Fourier series.

## Exact source bindings

- CFR v1, alternate_common_convex_frequency_time_reference_gives_small_contrast_spatial_density.md,
  2e3a9f0d9fbad985aba2f755fc876d95b40967ec.
- Fresh CFR audit, lag_audit_common_convex_frequency_time_column_estimate.md,
  d364de737e1cfd4dc1c6dacb68d2d269c0e047d7.
- AFC v1, alternate_absolute_fourier_columns_give_mixed_time_spatial_holder_density.md,
  e8911003f79a18cefee97b453b59452e7c199a2e.
- MTE v1, lag_fixed_positive_mark_envelopes_allow_arbitrary_time_coefficients.md,
  9fabdc59f96d7ca4a7ddca780af55255cd94c800;
  fresh alternate audit 6eae2be2c055a5c14824ac42fea6e233e4a31dcc.
- MTS v1, lag_radial_coupling_removes_the_finite_physical_activity_restriction.md,
  829a206ea3694248868a90b38d7df827371eae99;
  fresh spatial audit 1437fad6ad13a5a79856cc45a7700f0ec481678e.

This new note was created directly through the authorized GitHub connector after executor access became unavailable. It is not claimed to have been written to the inaccessible local checkout. The fixed research deadline remains 2026-11-16 00:37:22 UTC.
