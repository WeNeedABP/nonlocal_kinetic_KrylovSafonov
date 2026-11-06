# Audit of the fixed finite temporal degree gap

## CANDIDATE_VERSION

Complete `finite_harmonic_gap.md`, FHG1–FHG5 and its exact-scope paragraph,
Git blob `c87e9c45d3ef9e5573bce4729663128de0555998`.
The source was verified unchanged before review.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Written separate-worker review by `/root/profile_reviewer`, 2026-10-24.
The reviewer read the complete frozen candidate and reconstructed the
energy, support, phase-exclusion, interpolation, and final comparison.
The reviewer has extensive prior repository context and reviewed HEG,
TP, and related actual-process arguments. The parent supplied the proposed
mechanism and requested fragile steps. This is not a blinded review.

`/root/theorem_interface` separately read and reconstructed the complete
frozen FHG1–FHG5 and reported NO_GAP_FOUND. Its disclosed provenance is
that the author had sent the mechanism before freeze, it checked the
energy and geometry during that discussion, and then reviewed the whole
frozen proof. Its report was available to the present reviewer. These
are written LLM checks, not formal verification or expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

Checked: one position and one velocity dimension, every fixed
`0<sigma<2`, every fixed ellipticity interval, every fixed temporal
degree `N>=1`, arbitrary positive fundamental frequency, bounded real
global classical profiles with the stated local continuous derivatives,
and the global essential extremal sandwich with defect `e`.
The realizing kernel is allowed to depend on temporal phase.
The conclusion is

`osc_(q,K)(U)^2 <= C_(K,N) e/min(omega^(4N),1)`.

No bound uniform in N, no arbitrary-periodic-profile theorem, no
higher-dimensional crossing statement, and no resolution of the full
measurable-kernel Hölder target are asserted by this review.

## VERDICT

**NO_GAP_FOUND** in the complete frozen scope.

## ISSUES

No material gap found. In the one-passage minus event, continuation to
the common fixed horizon is included in the required compact-path event:
after the designated crossing, exclude additional large proposals and
keep the small-jump convolution small while following bounded OU flow.
This finite continuation has positive structural probability and fits
inside an enlarged fixed comparison rectangle. It does not impose an
extra hypothesis or change the proof's constants or frequency dependence.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. Real contacts give an energy budget without autonomous realization

The extremal interval is pointwise realizable by the stated clipped
convex weight between its two even bang-bang coefficients. Both
extremal values and that weight are Borel. This gives
`|(-partial_q-B+L_k)U|<=e`; the coefficient may depend on q.
Continuity of the extremals follows from compact local Hessian bounds,
boundedness for the tails, and dominated convergence, so the original
essential sandwich holds at contact points as well.

For `Phi=(1+(X+V)^2+V^2)^(p/2)`, `0<p<min(1,sigma)`,
the drift diagonalizes in `(X+V,V)` and the collision part is uniformly
bounded. Hence `A Phi<=C0-c0 Phi`. At either global contact of
`+/-U-e Phi`, the generator is nonpositive but is at least
`e c0 Phi-Ce`. This places both contacts in a fixed compact set,
independently of N and frequency. The phase circle is compact even
when its length depends on frequency.

After selecting the fixed comparison rectangle, replacing the collision
coefficient by lambda below a sufficiently small zeta changes its action
on U by at most e uniformly on that rectangle and the phase circle.
The resulting process has the full stable baseline and finitely many
residual proposals. It is an actual process, not an assumed rough limit.

At the upper contact let `Y=c_+-U` on the process stopped at exit.
Global contact gives `Y>=-e Phi`, while `|Y|<=2` and Dynkin gives
`|E Y|<=2eT`. Thus

`E Y^2 <= 2 E|Y| = 2 E Y+4 E(Y)_- <= C_T e`.

The stopped Lyapunov bound includes the exit jump. A higher moment
exponent strictly between p and `min(1,sigma)` gives uniform
integrability for removing spatial localization; no bounded exit
overshoot is assumed. The chain rule is exactly

`A(c_+-U)^2 = Gamma(U)-2(c_+-U) A U`.

Dynkin and the bounded source yield `E integral Gamma<=C_T e`.
The quadratic bracket of the U martingale is this same Gamma integral,
with no factor one half. Doob plus the source drift gives the claimed
maximal squared deviation. Applying this argument to -U gives the lower
contact estimate. No temporal derivative bound enters these constants.

### 2. Finite controlled crossings have uniform inverse-speed separation

For the finitely many speeds `u_j in [1,2]`, choose disjoint small closed
intervals around their reciprocals. On a sufficiently short OU passage
across `I=[-ell,ell]`, V changes by O(ell) and `aX=O(ell)`, so the
inverse speed remains in the assigned interval. Positive-velocity
returns and prescribed jumps join the passages. Their finite number
allows strict margins for endpoints, speeds, and the whole compact path.
The initial two-jump support stage works uniformly over the contact
compact set; phase dependence of the coefficient is harmless because
all prescribed marks are in the guaranteed lambda component.

Condition on the complete independent large-proposal configuration,
including the absence of unprescribed large proposals. Small accepted
jumps still have zero drift, because acceptance is predictable and
increment-even. Their conditional quadratic variation is bounded by
`C Lambda T_N r^(2-sigma)`. Choosing the fixed r small makes their OU
convolution error smaller than all margins with conditional probability
at least one half. This does not condition a compensator on the final
success event. The same construction gives the independent minus path.

The spatial path is absolutely continuous despite infinitely many small
velocity jumps. Speeds bounded away from zero imply absolutely
continuous inverse crossing times. Each `t_j'` lies in its assigned
reciprocal-speed interval, so every difference has a fixed sign and
absolute value between positive constants `m_N,M_N`.

### 3. Separation and interpolation, including the random good set

For `H=t_j-t_l`, the inverse change of variables bounds the preimage of
the phase corridors by

`|B_jl| <= (delta M_N |I|/pi+4 delta/omega)/m_N`.

The factor 4 accounts for the two possible boundary corridors. Taking
`delta=c_N min(1,omega)` and then choosing c_N sufficiently small for
the finite number of pairs gives `|G|>=|I|/2` pathwise on every successful
upper trajectory. All nodes `exp(i omega(q_+-t_j(x)))` are separated
by at least `2 delta/pi` for x in G.

For fixed x, multiply `g(q,x)-c_+` by `z^N`, with `z=exp(i omega q)`.
This is an ordinary polynomial of degree at most 2N. Its 2N+1-node
Lagrange factors have 2N numerator factors bounded by 2 and 2N
denominator factors bounded below by `2 delta/pi`. Squaring and using
Cauchy--Schwarz yields the exact loss `C_N delta^(-4N)` uniformly for
every phase q, not only for a prescribed target phase.

On controlled path segments, the full lower stable coefficient gives
`Gamma>=c_R |U-g|^2` by integration over receiving velocities [-1,1]
and Jensen. Changing variables from time to x costs at most D_N.
Summing the disjoint designated passages, and combining the energy
budget with the maximal deviation estimate, proves the two expected
error inequalities FHG5.1–FHG5.2.

The random good set depends on the upper trajectory. This causes no
conditioning problem: interpolation holds for all q on that set, so
the lower trajectory's phase can be substituted pointwise. On the
intersection of the two independent success events, integrate the
squared constant difference over G. For the right side enlarge G to I
and discard the other path's indicator. The remaining expectations are
bounded by the unconditional error inequalities. The left side is at
least `p_N^2 |I| |c_+-c_-|^2/2`. This proves FHG5.3.

Finally `nu<=c_+-c_-+2e sup_K Phi`, and squaring gives the claimed
estimate because `e^2<=e` for `0<e<=1`. For e>=1 use boundedness.
For e=0 use every positive error parameter and let it decrease to zero;
only the harmless actual cutoff depends on this parameter. All support
and interpolation constants remain fixed.

## SOURCE_AND_HYPOTHESIS_CHECKS

The unchanged exact target and procedure were checked against
`mathematical_research_goal.md`, blob
`64805277286a091ae28f0cbea6b485e5fb8ce8d3`, after SUMMARY-first recovery.
The full target remains open.

The load-bearing Lyapunov, actual finite-proposal, and conditional
small-noise arguments were reconstructed above. Their previously
reviewed workspace versions are `harmonic_energy_gap.md`
`d69e84bccf91096ae165d9d20d87ef871b98af1d`,
`stationary_crossing_gap.md` `fc8c32f0e09710a61a838c2486fe350408dd276f`,
and `temporal_profile_probe.md` `b3f822bbc2b38a37beda157ed6cca444e0ae7c24`.
No autonomous multiharmonic kernel realization, uncontrolled conditional
compensator, external regularity theorem, or target conclusion is used.
