# Independent audit: real-space nonconcentration and kinetic rescaling

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Status: **CHECKED / NO_GAP_FOUND at QFR's stated finite-row scope.**

Exact source: `../notes/lag_real_space_nonconcentration_and_kinetic_rescaling_closure.md`,
QFR v1, blob `ab4f2535159c194c7d61fa66488c0eb59b669efc`.
This reviewer did not participate in the extension. The underlying
QFO v1 `4803815e5e442ad691e9ffce1324793d1bf28d3e` was independently
reviewed in `spatial_audit_quantitative_full_law_fourier_nonconcentration.md`,
blob `39459250541cf21f11c08d29bab48c12318ad923`.

## Checks

1. FIO's common component budgets use only norms, affine clocks and
   actual disjoint mark integrals. The observed frequency and the
   prefix shifts need not be integer vectors until the final lattice
   summation. For a SINGLE real frequency k in a dyadic block, the
   same large-prefix/time-projection versus small-prefix/exponential
   dichotomy bounds the time integral by C_K/N without any lattice
   sum. The quantitative QFO iteration and amplitude truncation
   therefore apply. Retaining QFO's larger polynomial K factor is
   harmless. Constant phase shifts contribute only unit-modulus
   factors to individual words and leave all absolute bounds intact.

2. The tensor sinc-squared kernel is nonnegative, integrable and
   bounded below by c_d N^d on the stated reciprocal-scale ball.
   Its Fourier transform is a bounded tensor triangular function
   with compact support of volume O(N^d). Fourier inversion against
   an arbitrary finite measure is justified by the integrable
   Fourier integrand. Cauchy--Schwarz and the kernel lower bound
   give precisely the N^(-d) normalization in QFR4. The low-frequency
   volume is O(N^(d/2)); on the complement the normalized volume
   cancels and Psi(sqrt(N)) is comparable to Psi(N). This proves
   the displayed small-ball modulus without a density premise.

3. Substitution of the kinetic change of variables into the phase
   gives

       r^(1+sigma) xi_j.y
        +[r(zeta_j-t_0 xi_j)-s r^(1+sigma)xi_j].u
        +theta_j+xi_j.x_0+(zeta_j-t_0 xi_j).v_0.

   The two terms proportional to s xi_j.v_0 cancel exactly. Thus
   all four transformed parameters in Section 4 are correct.
   Stable scaling cancels the common r^(-sigma) time/operator factor,
   leaving a_0 and epsilon unchanged. Mark evenness, disjointness
   and finite union intensity are preserved, with the full baseline
   on the complement.

4. Taking the velocity scale tau^(1/sigma) converts a time interval
   [tau,2tau] to [1,2] and the position scale to tau^(1+1/sigma).
   The dt Jacobian is tau. Hence QFR5 has the correct time prefactor
   and the correct argument of Psi. The constants are uniform in a
   deterministic restart because every translated/rescaled row
   remains in the same real-frequency, constant-phase class.

## Scope

The result is on full real space with unwrapped velocity and global
linear transport. It permits arbitrary finite initial measures and
requires no velocity moment. Positivity is used for the small-ball
conclusion; the single-frequency bound permits signed initial data.
The extension does not cover every measurable stable-comparable row,
nor arbitrary-small-volume sets, colored overlap, spatial density,
TV translation, or the target Holder bound. Those limits are stated
correctly in QFR and are retained in this audit.
