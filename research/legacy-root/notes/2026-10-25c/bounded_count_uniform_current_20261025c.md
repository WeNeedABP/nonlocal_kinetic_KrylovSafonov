# Uniform current bounds for bounded-count, arbitrarily intense resets

Date: 2026-10-26. Author: /root/solution_overlap.
Status: precise extension of FGC/BFC, author checked; review requested.
This concerns actual time occupation, not a singular reset-event trace.

Keep the original full even kernel K. Let the actual added kernel J have
bounded receiving marks, and disable additions after at most N actual
tagged resets. Each member of the family has a finite bounded rate, but
there is no uniform bound on this instantaneous rate across the family.
Write r_J(t)=integral J(t,V_t,du). The tagged compensator gives

    E integral r_J(t)dt=E N_tag<=N.                   (BCU1)

The same bound holds conditionally from every stopping time, since at
most N tags remain pathwise. This replaces every occurrence of J_max T
in the integrated bounded-mark arguments below.

## Uniform pressure and clock-current constants

For any test phi bounded on the stopped source and receiving ranges,

    |J phi(V)|<=2 sup_source/receiving |phi| r_J(t).

Thus its integrated absolute added-generator cost is at most C_phi N.
The regularized VS/SVB positive-power barriers, their endpoint Lyapunov
tests, and FGR's odd-power tests are uniformly bounded on these ranges.
Their added-J errors therefore have uniform integrated bounds independent
of the maximum reset intensity. Original stopping overshoots are still
paid by the unchanged original stable-tail Lyapunov argument. The same
statement applies after a stopping time using the conditional version
of BCU1.

Consequently the BFC inverse occupation estimate and fractional pressure
BV bounds have constants depending on N and the bounded receiving range,
not on sup r_J. The receiving-parameter derivative remains an algebraic
identity for the same law; its external receiving parameter does not
change J or the pre-observation stop. The pressure phase density is
uniformly L-infinity, and the ordinary Galilean time-occupation phase
density has the same weak L^((p+1)/p) bound from GSB.

For the clipped integrated observable A_F in GCT, |J A_F|<=C||F|| r_J.
Its total signed phase source has mass at most C N||F||. The clock-weighted
version costs the same times the bounded physical clock. Thus the
positive clock tensor's row-divergence bounds and its clock-variance
interaction estimate also remain uniform in the instantaneous reset
rate. The original K supplies the positive flux throughout.

## Uniform actual energy-weighted current error

The bounded integrated observable satisfies

    E integral Gamma_K(A_F)dt <=C T||F||_infinity^2,
    E integral Gamma_J(A_F)dt <=C N||F||_infinity^2.

Hence the full product-rule cross term is bounded by

    C sqrt((T+N) E_total)||F||_infinity,
    E_total=E integral Gamma_(K+J)(f)dt.              (BCU2)

The additional term A_F Jf is bounded in expectation by
C sqrt(N E_total)||F||_infinity, by Cauchy--Schwarz in the actual J
compensator. The term f J A_F remains an explicit bounded signed source
of mass at most C N||F||. The original receiving-label substitution and
its gradient-test error remain as in FGC/BFC; no source term is deleted.

Applied to the bounded-count entropy construction BCE, E_total tends to
zero at the displayed logarithmic scales, while these occupation-current
constants remain uniform. This supplies the same-law currents without a
factor growing like the strip reset intensity 1/l.

It does not give a uniform density for the RESET-EVENT observation, whose
compensator includes r_J, nor a spatial translation estimate for f under
that trace. Conflating ordinary time occupation with the intensely
weighted successful reset law would erase the remaining SRE6 obligation.
