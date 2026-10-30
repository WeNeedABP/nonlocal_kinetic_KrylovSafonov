# Independent audit of the critical mark Sobolev extension

Date: 2026-10-29. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the entropy theorem and stated local classical corollary.**

Complete source: `coupling_critical_mark_sobolev_entropy.md`,
`6eb65bf51ef6c5830d713226ca219a5dbd142e3f` (CMS).
The complete REO, BCS, RSH and their separate original-classical
and comparison/closure audits were reconstructed before this check.

At most two geometric shell indices contribute to the difference
a(psi_r(z))-a(z). For a contributing small-mark shell, u=M_j z
belongs to one fixed enlarged annulus. Its exact deformation is
u/(1+u/(M_j r)). Inversion y=1/u converts this to translation
y to y+1/(M_j r), with weight |y|^(sigma-1), uniformly comparable
to a constant on the support of the translated difference.
Thus the displayed upper bound by the L2 translation norm is exact
at the needed scale; it does not differentiate the profile.

The geometric Fourier multiplier sum is bounded by C|xi|^sigma
uniformly in the starting shell scale. Splitting where |xi|/(M_j r)
crosses one gives convergent geometric sums with exponents sigma
and 2-sigma. This includes the cases where one sum is empty.
Plancherel pays the whole infinite family with ONE common
H^(sigma/2) seminorm. It would not justify summing a merely uniform
norm bound for unrelated profiles at different indices.

Inversion on slightly enlarged positive/negative annuli is bi-Lipschitz
with bounded Jacobians. The Gagliardo double integral proves preservation
of H^theta for 0<theta<1; cross-component and exterior interactions
are separated and paid by L2. This covers every theta=sigma/2 here.
The bounded Jacobian row remainder has square cost int z^2 nu.
Small-mark row comparability converts that square estimate to both
entropy directions. Cauchy--Schwarz with int z^2 nu pays the first
mark moment. The unchanged off-zero pole and tail estimates need
only boundedness of the profile.

The small-mark rate ratio lies in a fixed positive compact interval.
Its log square and compensated log remainder are controlled by the
finite square cost even without a pointwise O(z) estimate. Clamp
levels larger than that interval leave all small marks unchanged.
The REO entropy-uniform-integrability argument and finite log then
give a true strictly positive likelihood, exact PV drift cancellation,
and the entropy bound C times the clock length. Past conditioning
does not change the constants.

For the classical corollary, a finite original shell's mark substitution
u=M_j w/v^2 moves the entire rough profile into a FIXED bounded annular
integral. The compact smooth test and the prefactors vary continuously
with the base. On the velocity cutoff support the Jacobians are bounded.
Dominated convergence therefore proves finite-head generator continuity
off the clock's exceptional levels even for a merely Borel profile.
The bounded-profile C2 tail estimate is unchanged. This pays RSH2's
exact state-law and a.e. classical source interface; it does not assume
pointwise convergence of rough profile samples under a changing scale.

BCS still applies, and the short-clock entropy comparison has precisely
the error required by RSH3--5. Their two conditional limits and local
communication give the claimed local proper-class Holder estimate,
with constants allowed to depend on a bound for the common profile's
H^(sigma/2) norm. An annular indicator qualifies exactly for sigma<1,
as its boundary Gagliardo integral shows. No necessity statement for
variable phase amplitudes, and no unrestricted theorem, is inferred.

