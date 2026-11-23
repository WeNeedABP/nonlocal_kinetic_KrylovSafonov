# The actual native spatial occupation trace and its missing transport step

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **SOT37**.
Status: proved same-law finite-cap receiving/occupation estimates and a
conditional closing interface. No positive spatial communication theorem
or completed observer-current estimate is asserted.

## 1. Exact law and relationship to the inherited receiver work

Use the full actual cap/source ledger PGC35,
`../../2026-11-22-rigorous-transfer/notes/contact_pooled_cap_gray_height_and_all_exponential_sources.md`,
exact `d51f6af0382a6a33828fdc439d07c9addbe04fd8`, with audit
`80b91d9b118cb35215c0cd1029a93376a3f517d7`; DCC35,
`communication_direct_capped_common_calendar_law.md` in the same directory,
exact `5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6`, with audit
`971f57c4998fad5e06cdca9f182b39d5b36fb543`; and the full NSC37 source,
`challenge_native_spatial_compression_curvature.md`, exact
`3c25002c75675c48ebf4cf181153d97e07787417`.
These sources and their stated actual-law interfaces were read in this run.

The inherited CBO36 source,
`../../2026-11-21-communication/notes/direct_common_receiver_log_scale_brier_overlap.md`,
exact `cff69f993c07d0d5ea11845a2d0d7746cfda86fd`, and its matching
review `bca30e5543e09b737357dc522b4da14cfc9f8037` were re-read before
this derivation. They already establish common-receiver spatial
overlap budgets on their different native particle/height carriers.
No carrier or law from that theorem is imported here. This note
states a direct finite-cap consequence for the 22/23 November
ordinary source-feasible law, and isolates its temporal trace gate.

Fix one such actual common row q, with full even stable bounds
0<a<=q<=b<infinity, on a fixed time interval I=[0,S]. Let mu_i(t)
be the two PROBABILITY cohort marginals, with immutable entrance
tag i. Their average is the selected common prior used in the
observation functionals. No posterior-resampled pair is assigned
a physical evolution.

Write 0<=f_i<=H, max(f_0,f_1)=H and h_i=f_i+u>=0, with the genuine
buffer and the source inequality

    A_q h_i+delta J_i<=-eta,
    J_i=(1/2)int_ALL |delta_w^2 f_i|nu(dw).             (T1)

Assume the actual entrance own heights have expectation at most M_0,
uniformly in the native cap stage. True-receiver Dynkin and honest
optional sampling then give, for each cohort,

    sup_(t<=S) int f_i(t,z)mu_i(t,dz)<=M_0,
    int_0^S int J_i(t,z)mu_i(t,dz)dt<=M_0/delta.       (T2)

These are the same native own-height statements already available
from the actual source ledger. The first formula is a supremum of
expectations, not an asserted expectation of the path supremum.
The associated honest-stop inequality is retained when discussing
actual receiving records below.

## 2. A common receiving trace paid by the original source measure

For R>=1 let psi_R be the centered Student probability density

    psi_R(v)=c_(d,sigma) R^(-d)
                          (1+|v|^2/R^2)^(-(d+sigma)/2).

For any nonnegative original field f, any source |v|<=R, and every
spatial point x, reflection about v and the full second increment give

    int psi_R(u) f(t,x,u)du
       <=2 f(t,x,v)+C R^sigma J_f(t,x,v).             (T3)

Indeed the receiver is bounded by its sum with the reflected
nonnegative value. After subtracting 2f(t,x,v), its density at
u=v+w satisfies psi_R(v+w)|w|^(d+sigma)<=C R^sigma.
This is NSC's exact receiving argument with its sender velocity
restricted to a declared compact. It retains the entire Student
tail and the entire original stable curvature.

Define the truncated spatial marginal

    rho_i^R(t,dx)=int_(|v|<=R) mu_i(t,dx,dv)

and its product receiving trace

    B_i^R(dt,dx,du)=dt rho_i^R(t,dx) psi_R(u)du.        (T4)

This is a measure defined from the ACTUAL source law, not a new
post-refresh physical history. T2--T3 prove the genuine bound

    int f_i(t,x,u)dB_i^R
                   <=2M_0 S+C R^sigma M_0/delta.      (T5)

The same finite receiving measure can be realized, up to a fixed
rate factor, by thinning the ACTUAL physical jump records on the
declared sender-velocity compact. The selected finite channel need
not be even in the increment; only the unchanged total row q has
that requirement. This interpretation is not needed for T5 and
does not replace the actual future by a new refresh dynamics.
Neither interpretation asserts that its descendants retain a
product receiving-velocity law at positive age.

## 3. A quantitative SAME-TIME spatial-overlap bound

Let omega_t^R=rho_0^R(t) wedge rho_1^R(t) be the greatest common
submeasure. Standard disintegration of mu_i on its position
marginal supplies the conditional source velocities at omega_t^R-
almost every x. Apply T3 in each cohort and integrate against this
common submeasure. Its domination by each rho_i^R preserves the
original own-height and J integrals.

At the identical receiving (t,x,u), complementarity gives exactly

    f_0(t,x,u)+f_1(t,x,u)>=H.                         (T6)

There is no exceptional spatial-crossing time and no assertion
about an independently selected velocity fiber. The same ordinary
time and receiving velocity are integrated using the actual
dominated source traces. Consequently, at almost every t,

    H ||omega_t^R||
       <=2 sum_i int f_i(t,z)mu_i(t,dz)
                   +C R^sigma sum_i int J_i(t,z)mu_i(t,dz). (T7)

Every discarded source restriction was applied to a nonnegative
integrand. Integrating ordinary time and using T2 yields

    int_0^S ||rho_0^R(t) wedge rho_1^R(t)||dt
                 <=[C M_0(S+R^sigma/delta)]/H.        (T8)

Equivalently T8 bounds the total overlap of the two space-time
spatial occupation measures dt rho_i^R(t,dx). Their common time
marginal is Lebesgue measure, so this equivalence is a direct
disintegration identity. It does not identify spatial overlap
with full phase-space overlap.

## 4. Removing the velocity cutoff at a fixed row upper bound

For any fixed 0<p<sigma, the ordinary stable Lyapunov function
(1+|v|^2)^(p/2) has a uniformly bounded absolute full even
increment integral. This follows by splitting at |w| comparable
to 1+|v|, using its quadratic increment in the inner part and
p-power growth in the exterior. Hence q<=b and the actual
martingale problem give

    sup_(t<=S) int |v|^p mu_i(t,dz)<=C_(p,b,S,entrance). (T9)

No velocity density is required. Let rho_i be the full spatial
marginal. The elementary Lipschitz property of the overlap under
removing positive submeasures gives

    ||rho_0 wedge rho_1||
       <=||rho_0^R wedge rho_1^R||
             +sum_i mu_i(|v|>R).

Combining T8--T9 and choosing R=H^(1/(sigma+p)) proves, for H>=1,

    int_0^S ||rho_0(t) wedge rho_1(t)||dt
                         <=C H^(-p/(sigma+p)).         (T10)

The constant may depend on the declared FIXED upper row bound b.
This estimate is not uniform under an untracked b(H)-to-infinity
choice. The cutoff-free conclusion can alternatively be read in
the honest order: fix R, send H to infinity, then send R to infinity.

Thus the hypothetical native failure sequence forces asymptotic
mutual singularity of its same-law space-time spatial occupation
marginals. This is a consequence of the native source ledger,
not a construction of an actual singular kinetic process.

## 5. A precise conditional temporal closing interface

A uniform lower trace of the form

    int_(I_*) ||rho_0^R(t) wedge rho_1^R(t)||dt>=c_*>0  (T11)

on one fixed nontrivial time strip, at one fixed finite R, for the
SAME native actual law and its two entrance cohorts, would contradict
T8 as H tends to infinity. Constants in T11 must be uniform in the
native stage and must retain any actual exits. It would suffice to
prove T11 only for the source-feasible native class under analysis;
no density or overlap theorem for arbitrary predictable kinetic
controls is required by this implication.

This is weaker in its conclusion than a pointwise full-phase heat
kernel lower bound, but it is still a substantive temporal assertion.
Ball upper bounds, half-space spreading, phase tightness, and the
existence of common receiving velocities do not imply T11. The
cohort spatial marginals can be different singular measures at a
fixed time, and coupling their observed outputs does not manufacture
a common physical spatial submeasure.

This is a quantified finite-cap instance of the original-law
spatial-segregation gate recorded as A03 in the maintained
`docs/research/APPROACHES.md`. The difference is its declared
22/23 November ordinary capped law and the explicit T8--T10 rate;
it does not solve A03's common-occupation problem. It also does
not supply A06's covariance/pressure-to-exact-current estimate:
T8 is a physical common-submeasure estimate, with no inference
from covariance to Borel conditional fields or inverse pressure.
The physical time coordinate is retained throughout, as required
by the separate A07 crossing/occupation warning.

## 6. The exact receiving-to-transport trace that is not supplied

The measure B_i^R in T4 has a known velocity density and the honest
height bound T5. Transporting it for a positive deterministic time
would create useful spatial averaging. The source ledger, however,
controls Y f_i and J_i on the ORIGINAL physical cohort. It does
not automatically control them on the free-flight image of B_i^R.

For example, replacing the actual future after a receiving point by
(x+s u,u) introduces the difference

    f_i(t+s,x+s u,u)-f_i(t,x,u)
           =int_0^s Y f_i(t+r,x+r u,u)dr.             (T12)

The right side is tested against a NEW transported measure. PGC's
actual-history integral of |Y f_i| cannot be inserted there without
a new domination or commutator estimate. Conversely, if one keeps
the genuine q future, the receiving product structure does not
persist and the deterministic spatial averaging is unavailable.
Neither choice is a harmless reinterpretation of T5.

An honest estimate transferring the normalized native color/height
trace through this short transport step, with all receiver and exit
terms paid, could supply T11 or an equivalent communication test.
This is the concrete temporal trace that remains missing here.

AWC's fixed-prior amplitude/age copy budget does not provide T12:
it varies an observation at fixed actual time, whereas T12 moves
the physical source in time. The distinction is the same one that
prevents a finite observation-scale budget from being promoted to
positive-age communication in CBO/CLC. No copied law, posterior
particle history, or omitted chronological boundary is introduced
by the present source estimates.
