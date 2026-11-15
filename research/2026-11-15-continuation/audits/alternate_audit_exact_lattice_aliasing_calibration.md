# Independent audit of the exact lattice aliasing calibration

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.
Audited source: `../notes/exact_lattice_aliasing_calibration_for_the_common_row_probe.md`,
blob `9660814d0d825220c03aa4a2629397c472b13181`.
Verdict: **NO_GAP_FOUND** in the finite-model identities and stated
calibration scope. No continuum separation or convergence is certified.

The complete LAC note, original forward/adjoint script, calibration script,
and saved calibration output were read. The revised script's transport,
physical mark-band, compact receiver and refinement definitions were also
inspected. The auditor had independently noticed the unresolved velocity
scale and ballistic residue issue before receiving LAC; the exact Nyquist
formula and its recorded calibration are the root author's calculation.

## Exact reconstruction

At spatial frequency pi/dx, backward transport multiplies the test by
(-1)^j in velocity index j. Since the velocity grid has even size, that
parity is preserved by its periodization. The zero and pi velocity
characters alternate. With even Nt, each occurs Nt/2 times and the
initial velocity character is constant. The initial velocity law
therefore plays no role in LAC3.

For the full lattice measure the symbol is

    psi(pi)=-2 c_sigma hv^(-sigma)
                         sum_(ell odd, ell in Z) |ell|^(-1-sigma)
            =-4 c_sigma hv^(-sigma)
                         (1-2^(-1-sigma)) zeta(1+sigma).

At sigma=1, c_sigma=1/pi and zeta(2)=pi^2/6 give exactly
psi(pi)=-pi/(2hv). A collision substep multiplies the active character
by 1+ds psi(pi), proving LAC3 in the actual collision-then-transport
ordering. The recorded positive brackets avoid any ambiguity about
signs. For a general bracket, the signed power is the coefficient and
its absolute value enters the norm bound.

The two spatial translates have Nyquist coefficients A and -A. Testing
their difference by this bounded character gives probability TV>=|A|.
Cauchy--Schwarz against the sum of the two probability measures, of
mass two, gives D>=(2A)^2/2=2A^2. Continuous collision substepping at a
fixed mesh gives exp(H psi(pi)/2); it does not fix transport aliasing.

The stated diagonal has dx=hv^2/16. Thus hv=4 sqrt(dx), while the
sigma=1 kinetic velocity scale of the tested separation dx is sqrt(dx).
This verifies that the cutoff does not resolve the relevant small
marks. The calibration does not claim that this diagonal alone
disproves convergence at every fixed positive separation.

For the separate unwrapped constant model, the stochastic integral
has characteristic exponent H^(1+sigma)|xi|^sigma/(1+sigma).
At sigma=1 its Cauchy scale is a=H^2/2, and the translation TV is
2 arctan(delta/(2a))/pi. Convolution with H V_0 contracts TV, giving
LAC6. The note correctly distinguishes this comparison from the
velocity-periodic finite prototype.

## Computational cross-check and limits

Without modifying the root-owned output, the auditor imported the
original solver and replaced the initial velocity law by a fresh
nonuniform positive random probability vector. At level zero, radius
four, four collision substeps, and sigma=.7,1,1.3, the independent
full-zeta formula and the observed Nyquist coefficient agreed with
absolute errors 0, 5.56e-16, and 3.34e-16, respectively. This checks
the advertised independence of the initial receiver and the general
sigma formula. It is a float64 consistency check, not interval
certification; the identities above are exact algebra.

The reported equality of TV with |A| for three original runs is
correctly labeled observed rather than deduced from LAC4. The remap's
local variance bound dx^2/4 is the variance of its unbiased two-cell
rounding increment; summing these local martingale variances gives
the reported sqrt(Nt) dx/2 scale. It is not a strong error bound
between the state-dependent controlled process and its continuum
limit. LAC explicitly keeps that distinction and all full-small-mark,
smooth-realization, fixed-tuple and all-exponent gates.

This audit supplies no inference from the optimized old-grid TV to
the exact target. The artifact is already present for the constant
row, and increasing only collision substeps retains it.

