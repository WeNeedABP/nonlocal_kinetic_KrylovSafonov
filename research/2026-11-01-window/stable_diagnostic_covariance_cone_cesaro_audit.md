# Audit of the signed covariance-cone Cesaro cancellation

Date: 2026-11-02. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_covariance_cone_cesaro.md`, Git blob
`c0a4102d57731dbccb93f405200b84c1dd15ec4d`.
CCF's exact weighted divergence formula was reread and the angular
surface scaling was reconstructed directly.

**Verdict: NO_GAP_FOUND for CCC1--5 under its fixed-family, common
radial/lateral fine-limit and trace/weak-divergence hypotheses.** The
actual current/covariance-average interface remains unproved here.

## A. Surface-vector scaling and finite angular masses

In independent coordinates (x,z,y), kinetic dilation has degrees
beta+2,beta+1,beta. Its determinant is r^(3beta+3). The y component
of oriented surface measure consequently scales with degree
m_*=3beta+3-beta=2beta+3. This proves the radial identity for f_s(r)
exactly, without an unspecified Euclidean surface-area power.

One can check both finiteness and the lateral normalization explicitly.
Use Frobenius-orthonormal coordinates (x,y,u), u=sqrt(2)z. On the
radial surface phi=1, write x=a^(beta+2), y=(1-a)^beta, 0<a<1.
Its positive y surface-vector component gives

    c_rad=2 sqrt(2)(beta+2)
       integral_0^1 a^(3beta/2+2)(1-a)^(beta/2) da.

Both endpoints are integrable. On the two rank-one faces
u=+/-sqrt(2xy), the combined negative y surface-vector component
is sqrt(2x/y) dx dy. Put

    x=r^(beta+2)a^(beta+2),
    y=r^beta(1-a)^beta.

Multiplying this surface component by phi^(-m_*) yields dr/r
times the finite positive angular measure

    sqrt(2) beta(beta+2)
          a^(3beta/2+2)(1-a)^(beta/2-1) da.

Its endpoint exponents are greater than -1 for beta>0, hence in
particular for the target beta=2/sigma>1. The beta-function recurrence
shows its total mass is (2beta+3)c_rad=m_* c_rad. Using the unscaled
z coordinate changes both constants by the same harmless metric
factor. This independently verifies CCC2 and the logarithmic radial
measure, including near the lateral axes.

## B. Common fine limits imply signed Cesaro cancellation

The integrable bound C_h(s) and finite angular masses let dominated
convergence pass the common fine limit in L1(I) separately through
the radial and lateral angular integrals. Thus their limits are
c_rad q0(s) and m_* c_rad q0(s). The radial fine limit alone would
not justify the second conclusion; the stated lateral trace limit
is essential.

The L1(I) function m_* f_s(r)-l_s(r) therefore tends to zero as
r->0 and has a common integrable envelope. With r=R exp(-u), its
logarithmic mean tends to zero by the elementary Cesaro lemma.
The two normalized radial endpoints are uniformly L1 bounded and
vanish after division by log(R/epsilon). Substituting these facts
into the EXACT weighted CCF divergence formula gives CCC5, with
the displayed signs. The lateral flux is not discarded.

The conclusion is only a signed o(log(R/epsilon)) statement.
The unnormalized divergence may still grow without bound, and the
individual positive bulk and negative lateral contributions can
both have nonzero leading logarithmic terms. No absolute-variation
estimate follows from the argument.

## C. Fixed actual family versus a cutoff-dependent calibration

CCF5 chooses a different radial cutoff chi for each epsilon. Its
common fine limit for each separate member does not make the family
one fixed q(S), so it does not contradict CCC5. For one fixed
bounded q with the asserted common fine limit, arbitrarily slow
convergence is sufficient for the signed Cesaro conclusion; a Dini
rate is unnecessary.

An application must still identify a SAME covariance field whose
derivative is the physical coefficient divergence in CCF. If an
additional spatial observation or prior is changed as a function
of the covariance radius, its derivative is part of partial_y q
and cannot be omitted from that interface. Likewise a sequence of
different actual priors or cutoff-dependent potentials is not the
fixed-family hypothesis merely because each has a fine limit.
The source explicitly leaves the physical covariance/current
matching and the actual positive Fisher/time/source faces to a
separate argument. Subject to that limitation, the geometric
Cesaro lemma is correct.
