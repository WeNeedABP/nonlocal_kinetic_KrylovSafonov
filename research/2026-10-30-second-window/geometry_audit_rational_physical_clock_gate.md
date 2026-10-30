# Independent audit of the rational physical gate with the clock retained

Date: 2026-10-30. Auditor: `/root/matrix_source_trace`.
Outcome: **NO GAP FOUND in the stated physical gate, including its
extended-clock version.** This is not an audit approval of the remaining
finite-strip-to-diagonal estimate, which is explicitly unproved.

## Source versions and independent reconstruction

Read in full:

- RDG, `clock_rational_discounted_log_gate.md`, current blob
  `6fefb9c7a7ffa56877e9e6583cae62a15ab2f27f`.
- RAC, `clock_rational_observation_signed_strip.md`, blob
  `cfbbe4cef08b0236dff37c99cf3d53e2e18c8ca3`.
- NAC, `clock_reduced_nonbirth_clock_entropy.md`, blob
  `a276284c7743b09a5f5513ab4143300db90e35be`.
- DBP, `clock_disjoint_birth_probe_channels.md`, blob
  `0232fe7c171b01ec675076e2812631088fec4909`.

The current RDG differs from bridge's earlier audited frozen version
only in its opening scope paragraph, as confirmed by its author: it
now correctly distinguishes unconditioned RDG1--5 from the explicitly
clock-labeled RDG6. No equation or proof changed in that clarification.
The reconstruction below independently checks the CURRENT statement.

## RPG1. Physical collision and transport terms are matched to one fixed noise

The rational kernel is centered and has covariance R^2 Id. Its relative
Hessian and polynomial shift moderation give a centered increment bound
by C_R |w|^2 Omega_R(w) times the original kernel. For q<=q_max,
Gaussian rescaling under the bounded endpoint tilt gives
E_q[|w|^2 Omega_R(w)]<=C_R q uniformly in incoming history. Integrating
q against the truncated clock intensity is finite. The resulting
pointwise two-sided collision bound is valid componentwise before
mixing distinct weighted history rows; it does not assume those rows
agree or assert a polynomial moment for the full stable tail.

The spatial flux identity J_f=v f-(z p_R)*g_f is exact. The common
v term cancels in relative entropy, so RDG9 is the required physical
signed current. Its Cauchy-kernel representation uses
z p_R=-R^2 grad C_R but never identifies the two observed densities.
The quadratic current estimate uses only the finite variance of p_R,
not of C_R. Common Gaussian position noise bounds the relative spatial
Fisher at each fixed positive width, making the signed pairing finite.

The entropy source/death algebra also checks directly:

    D_time=h P+h collision-h integral r S_all
             +integral S log r+L-mass_time(n)-h D_terminal.

Dropping the favorable whole-source term and bounding only the positive
source logarithm gives exactly RDG12. The unit source and death masses
have canceled before estimation. DBP's fixed terminal source margin
pays their remaining difference exponentially in 1/h.

## RPG2. The exact-base source comparison supports the ordered limit

DBP's accepted source uses the original incoming state and a receiver
with bounded increment. Its position is unchanged. Rational moderation,
b<=W_pre/2, and the fixed A rate therefore give source domination
S_R<=C_R 1_E m_R at exact base observation. This is the actual source;
no replacement kernel or source is introduced. The escape estimate
N_h(E)<=C h+C exp(-h_0/h) then pays the positive source logarithm by
Holder on the fixed finite old measure.

At fixed h, both recent and source ratios are bounded relative to that
ONE old measure. A common position convolution is a noisy observation
of those ratios. Bounded-continuous approximation on the underlying
finite Radon measure proves the ordered entropy and source-log limits
as the noise vanishes. No regularity of E or simultaneous e/h choice
is required. The source/death inequality consequently passes with the
liminf of the signed current, as claimed.

The exact-base entropy must diverge in the singular-source scenario.
Otherwise its bounded negative part and a bounded positive-entropy
subsequence give uniform integrability of recent densities relative to
the fixed old measure. Weak L1 convergence permits 1_E as a test,
whereas the actual narrow source limit has positive mass on E and
the recent escape has vanishing mass there. This is the contradiction
used in RDG16; the fixed rational velocity observation preserves it.

## RPG3. Revealing only the non-A clock preserves the needed physical equations

NAC's causal partial-clock argument leaves the A clock Poisson with its
original deterministic rate and actual endpoint law, conditional on the
complete non-A clock. DBP's physical weights 2-W and Z_h are unchanged
at every non-A atom: those atoms are not births. Their preweights are
therefore predictable through an actual SDK bridge for that atom.

With the FIXED product observation gamma_e p_R, there is no future
Gaussian covariance decrease and no terminal-Doob weight current.
RAC's bridge identity consequently has theta=0 and J=0, giving the
exact endpoint entropy jump bound

    |Delta H_j^omega|<=C_R q_j N_j^omega.

The conditional accepted-birth rate bounds N_j^omega<=a_max. Expected
absolute summability follows from the retained cutoff's E sum q_j<infinity.
Centered endpoint second moments also make smooth conditional state
tests converge under the small-q reconstruction. Thus this passage
contains transport, finite A terms, and actual non-A entropy jumps;
it does not silently add or discard a continuous entropy production
on the physical clock range.

The A collision, whole source, accepted source, and discount death keep
their physical conditional forms. Exact-base rational source domination
holds on the clock/state product space. Holder is applied AFTER
integrating clock, time, and phase, so only the original averaged escape
is needed. No separate escape estimate for every clock is assumed.

## RPG4. Keeping the clock label repairs the nonlinear-mixture interface

The extended entropy and current are formed conditional on the SAME
static full non-A clock and only then averaged. This matches the
conditioning convention of RAC's fixed-terminal strip. The finite
non-A entropy sum costs O(h) in the discounted inequality, and all
other physical terms are paid as in the unconditioned gate. The
ordered position-noise limit is taken on one finite extended old
measure, with the clock retained as an unobserved-by-convolution but
visible base coordinate.

Forgetting that coordinate is a common observation. Convexity of
n log(n/m) gives the CORRECT direction

    D_ext(h,0)>=D_unconditioned(h,0).

Both negative parts are bounded, so unconditional divergence forces
extended divergence. The extended physical entropy inequality then
forces h P_ext(h,*) to tend to positive infinity. No equality between
the current of mixed measures and the average conditional current is
used or needed.

This is a substantive repair of the old clock-mixture mismatch. The
remaining open statement is a spatially uniform comparison between
RAC's fixed-terminal conditional strip and THIS SAME labeled physical
diagonal, retaining the terminal-weight change, future Gaussian heat
loss, and source/death terms. PWH's exact plus-sign heat loss remains
part of that comparison. The current gate does not prove the missing
upper bound P_ext<=C_R/h and therefore does not resolve the target.
