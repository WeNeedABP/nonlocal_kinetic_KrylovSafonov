# Independent audit of killed upper-source cohorts

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Verdict: **NO_GAP_FOUND**, within the source's explicitly conditional scope.

Exact source:
research/2026-11-13-continuation/notes/killed_upper_source_current_and_intermediate_age_trace.md,
KLC v1, blob 3521311fd439bd58eabdd9e7de03e01bc4a7321f.

I fetched and read the full source. I reconstructed the mild law, the
one-posterior birth/death current, the native Fubini bounds, the
same-classifier decomposition, and both scoped calibrations. I used the
already read exact LCP v2 648b60757b8a97b5c3246fbb844c3058e4225924,
LKB v2 370bddce4075afc00690479bd4b027b43a1d878c, STB v2
8a30f8d9d82ae97508e65ba65730ba696582dc91, SAC v1
8cb7aba2f85ab5f2476d59afb802e22eeabde1df, PCB v1
baf9ee27beb960309a751597b31b319747d9d51a, and LFT v1
5f5cc9d684c412384c09b203d8d293236b22860b.
I authored LFT, so the present audit is independent of KLC's derivation,
not an independent re-audit of that input's proof.

## 1. Actual law and exact survival

Forward physical time increases z=Z(L-c), with dz/dc=1/(L-c).
Integrating the killing rate delta/[(L-c)z] between s and c gives
delta log[z/Z(L-s)]. Its exponential is exactly the survival factor
[Z(L-s)/z]^delta in KLC1. Differentiating the positive mild law gives
the full unchanged forward operator, the literal source f B, and
the negative killing term in KLC2.

At a fixed positive floor, the marked-path sum KLC3 is Campbell's
formula with this deterministic survival probability. It changes
neither the receiver law nor any survivor's subsequent Q row.
For a unit ordinary cohort, substituting r=Z(L-s) gives
\[
 \int_{Z(L)}^z \sigma r^{\delta-1}z^{-\delta}\,dr
 ={\sigma\over\delta}\left[1-(Z(L)/z)^\delta\right].
\]
All finite inherited source masses multiply this expression;
no individual birth fiber is normalized.

## 2. One-posterior current and clock

The literal upper birth is the same colored observation density as
LKB's upper boundary. Thus its negative reverse-time source cancels
that positive boundary before any posterior optimization. Reverse
killing contributes +delta L_M/(tau z), with L_M evaluated at the
ONE posterior of the combined unrevealed population.

The ordinary branch contributes
[L_0-(sigma+1)L_lo]/(tau z). Summing the common copy/physical
translation operator over both branches yields -c_1 D_tot; there
is no componentwise posterior cancellation. The complete residual
M current is retained as J_(M,delta).

Multiplying LKB's pointwise kernel lower bound by the same nonnegative
loss gives precisely KLC6. If 0<delta<=1, then
L_0+delta L_M<=E_delta and C_1 L_0<=C_1 E_delta.
The integrating factor is e^(-C_1 tau)z because
d(log z)/d tau=-1/(tau z). No normalization derivative is needed:
the unnormalized population already has bounded mass.

For delta>1 the direct coefficient is delta, giving z^delta and a
finite reciprocal fine-floor integral. The source does not claim an
improvement of that coefficient.

## 3. Age distribution and actual-path non-UI

The unnormalized log-age density is sigma r^(delta-1)/z^delta.
For fixed old birth intervals its mass is of order z^(-delta).
The physical-age beta moment is bounded by
\[
 C z^{-\delta}\int_{Z(L)}^z e^{-\beta r}r^{\delta-1}\,dr
 \le C_\beta z^{-\delta}.
\]
The small distinction between age a and a+tau only improves this
upper bound. This verifies why a typical r proportional to z cannot
be substituted for an exponential moment estimate.

For fixed L the actual rate-kappa count before L is finite almost
surely, with no event at L. Each path-sum summand is a finite constant
times z^(-delta). The sum tends to zero almost surely while its mean
tends to sigma/delta. Hence uniform integrability fails exactly as
claimed. This is a path-weight statement and does not contradict a
native field-specific or projected bound.

## 4. Native fidelity and work

At each fixed tau, first integrate the true horizon against the
literal birth potential e(s). The integral of the resulting killed
kernel in L-s is at most sigma/delta. This proves KLC9 from the
same baseline U/F conditional future-error identities and their
literal receiving budget.

For the amplified native additive work, the survival factor is
between zero and one. Dropping it reduces the estimate to LCP's
positive birth/future-work Tonelli bound. The amplification is z
when delta<=1, so KLC10 has the stated C d_j z_max cost.
This step does not estimate the signed physical current J_(M,delta).

## 5. Fine decomposition and calibrations

One STB classifier J_z is used on all branches. The fixed-ell_+
full path moments and bounded killed mass make current displacement
summable. For ages a<=tau^eta, the parent displacement is also
summable and the source kernel mass is bounded by sigma/delta.
The horizon-to-true-parent change occurs before the ordinary
threshold layer cake.

For a>=a_0, the kernel is bounded by C_(delta,a_0) z^(-delta).
The actual current-time count is retained, and SAC16 gives the
claimed C z_-^(-delta) bound by the same current-time layer cake.
Together with the ordinary LKB fine budget this yields KLC12.

For the intermediate band, replacing a+tau by a is legitimate up to
fixed factors because a>=tau^eta>>tau. The substitution r=Z(a)
therefore produces exactly the remaining r^(delta-1)/z^delta
source-trace kernel, with all actual descendants retained.

For LFT's scalar first-event pulse, the explicit kernel integral is
sigma/(delta z^delta) times the difference of the two delta powers
in KLC14. On z in [M_alpha/2,M_alpha],
Z(tau+tau^eta)/z tends to eta, whereas
Z(tau+alpha/2)/z tends to zero. The lower bound c_delta M_alpha
follows. The source carefully limits this to the scalar-interface
threshold, not an actual native spatial posterior or kinetic
counterexample.

Finally, with general killing d(z)/(tau z), a fixed old cohort has
survival proportional to 1/K(z), while the direct comparison
amplification G(z) is at least K(z). The independent-bit calibration
has risk exactly one quarter of its component mass, and homogeneous
Brier risk of the full sum is at least that component risk.
Thus the generic clock-versus-survival comparison is valid. Its
failure of native near-bit hypotheses is explicit.

## 6. Scope of the verdict

KLC proves a genuine improvement over un-killed LCP at the current
level: bounded mass and a coefficient-one clock coexist with exact
upper-source cancellation when delta<=1. It does not prove a fine
budget for the intermediate native ages, nor a bound for the complete
continued-source physical current. Both remain necessary obligations.

The exact positive-floor, source, full-tail, same-predictor, and
native-limit conventions are preserved throughout. No material gap
was found in this scoped construction.
