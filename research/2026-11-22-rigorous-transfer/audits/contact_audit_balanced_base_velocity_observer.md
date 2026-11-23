# Audit of the balanced base clock and actual-source velocity observer

Date: 22 November 2026. Auditor: `/root/contact_envelope`.

Reviewed source:
`../notes/communication_balanced_base_clock_and_velocity_observer_domination.md`,
exact Git blob **72ae0e9d9b54803536b6d2fecfb458e43e7f9c50** (BVO35).

Verdict: **NO_GAP_FOUND in the stated finite-law scope.** The exact base
measure equality, killed/full resolvent comparison, full-row Gaussian
minorant, original-source domination and localized anti-hyperplane bound
all reconstruct. No spatial source transfer, posterior identification,
or scale-independent conditional spread follows, and none is claimed.

The author supplied the candidate; this audit reconstructs its arguments
independently. The auditor authored OPR35, an ancestor of its exponential
observation interface, and has already audited PRR35 and BPC35. This is
not a claim of independent origin for the construction.

## 1. Exact law and source scope

The cited IPB35 source is the corrected
**8de427d5326bea10958946dce12d203798c73ef0**, independently audited by
`/root/proof_challenge` at
**29520e2030ec3b64091fafabbf7681af60e7ffd1**. The previous complete
IPB text **ceb5293be81d2b5170bbdd1caa4a105484b80663** was read in full;
its correction is the narrow distinction between a height-threshold
exit paid by K/H and the separate source-box or velocity exits. BVO
retains all those exits in its actual killed law and introduces no
additional assumption about their probabilities.

In particular each residual row is constant throughout its held piece,
and was selected before the preceding physical noise. Its source guard
can depend on the frozen base and the original height. This makes the
killed resolvent a kernel depending on the starting source; it is not
asserted to be translation invariant. Only the full, un-killed residual
semigroup is translation invariant.

## 2. Counts give equality of base measures

For a nonnegative phase observable f, the compensator of a fresh
physical exponential observation gives

    E sum_(actual auxiliary starts with I) f(t,X,V)
        =(1/h) int f dn_I.

This uses the strictly live physical occupation. Within a held piece,
the true guard-exit time is a function of its driver and past, and its
independent exponential clock has a continuous distribution. They
therefore do not coincide with positive probability. Calendar clipping
is included in the same statement. This verifies V1 with the actual
endpoint and its correct held index.

Every residual start produces exactly one successful residual return or
the unique whole-experiment residual exit. The base is unchanged in
either case. The residual exponential compensator gives successful
return base count a_bar/h. Hence, as nonnegative measures,

    n_bar/h=a_bar/h+kappa,
    a_bar=n_bar-h kappa,
    m_bar=2n_bar-h kappa.

This proves V2--V4, including `0<=h kappa<=n_bar`. The initial physical
birth is not mistakenly counted as an auxiliary return. The formula is
valid for each initial color separately and for arbitrary nonnegative
base tests, including measures having calendar atoms.

## 3. Full and killed resolvents

Conditional on an actual residual start, its live expected occupation is

    int_0^infinity exp(-s/h) P_s^(I,killed) ds
        =h R_h^(I,killed).

Multiplying its start-count measure n_I/h proves V6. Continuing this
same constant Levy row after a true residual exit creates the full
comparison occupation V7. The difference e_h is nonnegative.

On the event of true exit before the clock rings, exponential
memorylessness makes the expected remaining duration exactly h,
conditional on the true exit information. Frozen base then gives

    (e_h)_bar=h kappa,       ||e_h||=h P(auxiliary exit).

The source is never evaluated on that continuation as if it were a live
PDE path. Its use in V13 is solely through a bounded observable on a
specified legal compact. The actual terminal jump is retained in the
original experiment and in kappa.

## 4. Uniform Gaussian lower bound

For a constant even row in [eta0,M], split off an independent isotropic
eta0/2-stable process S. The remaining constant even row obeys the
stable maximal estimate, so

    P(|Z_u|<=L u^(1/sigma))>=1/2

for one structural L. This does not require regularity of the angular
or radial coefficient.

The Brownian-subordinator representation of the isotropic stable process
is legal for every 0<sigma<2. A positive sigma/2-stable random time is
strictly positive and finite almost surely. Some compact interval in
(0,infinity) therefore carries positive probability. Restriction of its
Gaussian mixture to that interval yields

    p_S(u,z)>=c u^(-d/sigma)
                   exp(-C |z|^2/u^(2/sigma)).

Convolution against the preceding bounded-probability event for Z
preserves this form, with changed structural constants. For u in [h,2h]
it dominates one fixed Gaussian of covariance tau0 h^(2/sigma)I.
The probability-resolvent weight on that interval is e^(-1)-e^(-2).
This proves V9 with a constant independent of the held row or library.

Positivity and summation over I then give the exact measure inequality

    c0 J_h^* n<=a+e_h.

All original action and energy integrands used in V13 are evaluated at
the resulting phase point. A merely measurable original row is bounded
by its continuous full paired-curvature or energy majorant. On a fixed
source compact that majorant has a finite stage-dependent supremum.
The permitted choice of h after the fixed classical stage can enforce
both the original IPB errors and `h B_K=o(alpha)`. The observer width
is still tied to that same h; no uniform observation radius is obtained.

## 5. Local spread and stopping

For every unit direction, the constant-row projected exponent has real
part at least c|xi|^sigma. Its projected density is therefore bounded
by C s^(-1/sigma), by Fourier inversion. On a fresh residual duration
in [h,2h], every interval of radius r0 h^(1/sigma) has probability at
most 1/4 once r0 is fixed sufficiently small. This bound is uniform in
the starting velocity, offset, direction and held row.

The direction and offset in V14 are fixed after conditioning on the
actual residual start because its base stays fixed. They may depend on
the deterministic law but not on its future noise. Multiplying the
conditional full-endpoint estimate by its base weight and summing over
starts is legitimate. Each failed residual piece subtracts at most one
weighted endpoint, and there is at most one such whole-law failure.
Successful residual endpoints are part of the operational observation
stream, whose intensity is 1/h. This yields V14 with the exact single
debit `h int w d kappa`.

The final Radon--Nikodym statement follows from h kappa<=n_bar: the set
where its density exceeds p0/2 has n_bar mass at most
`2h P(auxiliary exit)/p0`. This is an actual localized measure estimate,
not a statement about the limiting velocity disintegration.

## 6. Audit boundary

The result genuinely strengthens the clock information and supplies an
actual source-paid velocity observer. Its scale tends to zero with the
implementation mesh, and its actual auxiliary phase measure need not
equal the physical phase measure. In particular neither a weak limiting
graph contradiction nor a spatial Gaussian transfer can be inferred by
projecting V12 backward or replacing the native feature by a posterior.
These remain explicit obligations in the reviewed source.
