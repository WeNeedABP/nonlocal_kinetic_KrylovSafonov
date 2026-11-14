# Independent audit of balanced physical replacement with uniform color deaths

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Source: BUD v1, `a0e42f909d24d5f7b7c0df864ca3932d45220224`,
`notes/balanced_physical_replacement_with_uniform_color_deaths.md`.
Outcome: **PASS**, conditional on the exactly bound CBR inputs and
within BUD's stated auxiliary scope. No correction requested.

This is an independent reconstruction of the normalization, death
current, small-risk gain and first-crossing barrier. The auditor
authored the CBR source construction but did not design BUD's
uniform-color death rule or derive its population theorem.

## 1. Initial normalization and actual physical population

The original population at the one common postbirth time t_0 has
structural positive receiving-g mass in each color. Uniform per-cohort
moments and the positive centered reference kernel give a common
compact-output coarse lower bound after the two structural color
rescalings. Thus both P_i=P/2 and the coarse risk floor are valid,
uniformly over the retained compact terminal-time interval.

The physical q continuation is unchanged. CBR's marked source has
receiving-g mass beta R in EACH color. Subtracting delta_i M_i with
delta_i=beta R/P_i cancels that mass exactly. The further scalar
correction c_i M_i uses c_i=(int L_qg dM_i)/P_i, so it cancels the
full original ground-potential contribution, with the displayed sign.
Because |L_qg|<=C_g g, |c_i|<=C_g. These facts prove P_i'=0 without
assuming that g was conserved by the original q law.

At a positive fine floor, beta is bounded. The denominators P_i remain
positive and constant. The source map's weighted total-variation
Lipschitz estimate from CBR and the bounded maps for R and c_i provide
the claimed local mild construction; mass preservation extends it
through the whole fixed prefix. CBR's unweighted source-rate estimate
and Gronwall keep the unweighted mass finite there. This audit does
not promote that floor-dependent unweighted bound to a uniform moment
estimate.

## 2. Exact death loss and replacement gain

The death is uniform within its physical color, so its observed loss
is delta_i R_i. After P_i=P/2, both principal death coefficients are
2 beta R/P, and the total death loss is exactly 2 beta R^2/P.
It is not the selected-parent product from BCP.

The two freshly observed birth colors are identical. Their loss
against the SAME posterior u lies between beta m_tau R/2 and
beta m_tau R. Subtracting the exact death term gives

    S_add-S_die >= (beta m_tau R/2)[1-4R/(m_tau P)].

Since the output mass is m_tau P, the Brier bound R<=m_tau P/4
proves nonnegativity. On R<=m_tau P/8 the lower bound is
beta m_tau R/4. The bounded scalar corrections contribute
+sum_i c_i R_i in reverse time, of absolute size at most C_g R.
I checked all three source, death and correction signs separately.

## 3. Complete current and the c/z barrier

CBR's centered reaction is A_c/tau with 0<=A_c<=m_k R. Taking
beta=4m_k/(m_- tau) therefore cancels the ENTIRE reaction whenever
R<=m_- P/8. The full negative small square, full large receiving loss
and lower-age face remain those of the ACTUAL total population.

With z=log(tau_*/tau), the resulting upper reverse current implies

    d_z[z exp(-C tau(z))R]>=0

inside that small-risk region. Choose the proposed barrier
b(z)=c exp(C tau(z))/z below the actual coarse risk and below
m_- P/16. A first crossing from above must occur within the region
where the displayed monotonicity holds, which is impossible. The
fixed-prefix absolute continuity already available for the complete
current justifies this a.e. argument. The barrier constant is
structural and independent of the terminal fine floor.

The generic common multiplier L(F) is also algebraically correct:
replace the per-color birth mass beta R by beta A_L. The death
cost becomes 2 beta A_L R/P, giving BUD16 exactly. This is the
interface used by the separate reaction-weighted multiplier; no
unbounded-multiplier existence claim is needed for that bounded case.

## 4. Preserved limitations

The receiving-g physical mass is now exactly fixed and the replacement
has a positive net Brier gain at small risk. These do not prove native
linear fidelity for the new selected receivers. The conditional field
work has its own actual receiver values and cannot inherit the Brier
sign. The population remains terminal-time dependent, and its physical
moment/displacement bounds and horizon fine integration require a new
argument. BUD states all of these obligations explicitly.

Accordingly this is a valid mass-conserving physical auxiliary
construction with a critical fine lower barrier. It is not a proof of
the original constant fine upper bound for that population, and not a
resolution or refutation of the authoritative target.
