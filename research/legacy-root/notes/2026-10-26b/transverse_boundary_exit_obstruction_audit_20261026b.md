# Audit of the narrowing transverse-tube obstruction

Date: 2026-10-26.

**CANDIDATE_VERSION:** `transverse_boundary_exit_obstruction_20261026b.md`,
Git blob `1043bc310dec00c45d6ecc27cb7b9cab72acbc10`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Direct written review by the separate
LLM worker `/root/entropy_flux/boundary_injection_audit`, assigned by
`/root/entropy_flux`. The complete frozen TBO candidate was read and its
geometry and probability argument were reconstructed. The BEO input had
already been inspected and reconstructed by this same reviewer in the
preceding review; its exact source hash was verified again, rather than
relying on an unverified summary. The supporting full-history child
`/root/entropy_flux/boundary_injection_audit/exit_timechange_check` checked
the extension separately, assuming BEO, and found no material gap. This
child contribution is additional direct scrutiny, not a fresh-context
independence claim. No unrelated prior review was consulted. No formal
verification, numerical computation or external theorem lookup was used.

At the observed timestamp 2026-10-26T19:23:36Z the source hashes matched:

- TBO: `1043bc310dec00c45d6ecc27cb7b9cab72acbc10`.
- BEO: `0fd0fd2514a5b94ac9bf6fca83529fe8536c0f0e`.

**SCOPE_CHECKED_AND_NOT_CHECKED:** TBO1--2 and the stated measure-level
obstruction, using the previously reconstructed BEO/IM2 process, phase
mixing, invariant concentration and small-time confinement input. No
original-source realization of the deterministic boundary record, no
near-extremal solution colors, and no target Holder counterexample are
claimed or certified. No individual joint exit-density assertion is used.

**VERDICT: NO_GAP_FOUND.**

**ISSUES:** No material gap found. The conclusion is failure of a uniform
absolute-continuity modulus for generic prescribed-record exit measures.
Calling it non-uniform integrability of individual joint densities would
require an additional density statement; the candidate deliberately does
not do so. The displayed injection is smooth in velocity and bounded in
time, with the stated time indicator.

## Most fragile step reconstructed

Let the absolute launch time be r in (0,L), and use s for the base velocity
clock. On a path remaining in

    J=(19/32,11/16),

the multiplier a(Z_s)=Z_s gives physical age
B(s)=integral_0^s 1/Z_q dq and literal displacement s. Thus, prior to
velocity exit,

    X(r+B(s)) = L-r/2-s,
    b0(r+B(s))-X(r+B(s)) = s-B(s)/2.

Since Z>19/32, one has B(s)<=(32/19)s and hence

    s-B(s)/2 >= (3/19)s > 0  for s>0.

This directly proves entrance and no return to the moving right boundary.
Equivalently, its inward relative physical speed is U-1/2>=3/32. At
injection, H0 is supported in (5/8,21/32), giving the stronger speed lower
bound 1/8 and incoming phase density at most 8||H0||_infinity.

The high boundary is fixed at zero. Therefore its first hit, on surviving
paths, occurs at the deterministic base time

    s_r=L-r/2 in (L/2,L).

Its absolute physical time is r+B(s_r), with

    r+B(s_r)
      <= r+(32/19)(L-r/2)
       = (32/19)L+(3/19)r
      <= 35L/19 < 2L.

Thus the desired high hit occurs before tube collapse. The first-hit
argument does not silently ignore an earlier spatial terminal event:
the left distance is positive until s_r, and the right distance was shown
strictly positive for every intermediate s. A preceding velocity exit is
a separate killed channel and is excluded by the survival event.

## Uniform probability and measure calculation

The change of J and H0 preserves a fixed positive distance between
supp H0 and J^c. BEO's even-kernel maximal estimate therefore again gives

    P(tau_J>L) >= 7/8

after choosing one sufficiently small positive L. Its constant may depend
on these new fixed intervals and the fixed stable upper bound, but not
on N, epsilon_N or the finite shell frequencies.

For every deterministic s in [L/2,L], the rescaled circle process has
elapsed time s epsilon_N^(-sigma). The selected epsilon_N and invariant
concentration estimate give, uniformly over this entire time interval,

    P(Z_s/epsilon_N mod 2 pi in E_N) >= 1-1/16-1/16 = 7/8.

Combining the two estimates at s=s_r yields

    P(tau_J>s_r, Z_(s_r) in A_N) >= 3/4.

This is an intersection bound; no independence between survival and phase
is assumed. It is valid for every launch time because s_r is deterministic
once r is fixed. In particular, mixing is not applied at a random,
phase-dependent stopping time.

The fixed-period counting estimate remains

    |A_N| <= |J| H(E_N)+4 pi epsilon_N <= C/N.

Integrating the fresh receiver laws against launch measure dr over (0,L)
therefore gives total high-exit mass at least 3L/4 in

    [0,35L/19] x A_N.

Those rectangles have Lebesgue measure at most C L/N, tending to zero,
whereas the total injection mass is L. Consequently no modulus
omega(e)->0 can bound the outgoing mass of every reference-measurable
set of measure e uniformly over the constructed family. A uniform
pointwise density domination would imply such a modulus and is also
excluded. This argument remains valid even without absolute continuity
of each individual joint exit law.

## Constants, admissibility and exact scope

The source-boundary velocities are V_low=1/2 and V_high=0. Their
relative velocity is 1/2, inside [13/32,19/32], and the positive tube
width decreases at that fixed rate. During the open injection window
it lies strictly between L/2 and L, as asserted with l=L/2.

The multiplier a is fixed, positive, bounded and smooth, equal to v on
a neighborhood of the closure of J. Therefore the original kernels
a(v)k_(N,epsilon_N) have one fixed ellipticity tuple determined by its
positive bounds and lambda0,Lambda0. They remain increment-even and
time/position independent. The actual process construction and bounded
time change are the BEO construction; only the fixed intervals and
deterministic boundaries changed. All such choices, the inflow and the
observation window are fixed while N varies.

The word "source" in the boundary-velocity description is geometric.
These deterministic records are not shown to occur with positive
probability under an original source-pair law, and their boundary values
are not assigned opposite near-extremal PDE colors. The generic
prescribed-record obstruction therefore does not refute a comparison
that uses those additional constraints. The candidate states this
limitation correctly, and the unrestricted target remains unresolved.

Only this audit file was written. The candidate, BEO source, checkpoint,
SUMMARY and README were not edited; no commit or push was made.
