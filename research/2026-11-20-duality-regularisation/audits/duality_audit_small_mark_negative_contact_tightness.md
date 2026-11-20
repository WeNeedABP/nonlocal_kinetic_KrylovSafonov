# Audit of small-mark negative contact tightness

Date: 20 November 2026. Auditor: /root/duality_bridge.
Candidate: mollification_small_mark_negative_contact_tightness.md,
exact blob f6ff021fb7d7ac2ba80c854f20a017efb73dee67.
Verdict: NO_GAP_FOUND in the hard fixed-height FHC experiment.
The full candidate and FHC's source/dual ledger were read.

## Negative test curvature

TDP's relative first and second derivatives imply
D_v^2 log phi>=-C h^(-2/sigma). The corresponding two
exponential Taylor bounds add to
2phi exp(-C|w|^2h^(-2/sigma))cosh(grad log phi.w).
Dropping the cosh gives N1 with its essential negative
part, globally in w. This does not bound positive
receiving mass by a sender value at large scaled marks.

Integrating the radial stable measure gives

    int_(|w|<rho) min(1,|w|^2h^(-2/sigma))nu(dw)
      <=C h^-1 min(1,(rho h^(-1/sigma))^(2-sigma)).

Euler pairing and the negative-part triangle inequality
therefore prove N2 on the literal actual source measure.

## Uniform fine-age rate

The hard-core classifier M(t,h)<=C_M0 h turns N2 into
an ordinary scalar age integral. Below h=rho^sigma its
size is O(rho^sigma). Above it the integral is

    rho^(2-sigma) int_(rho^sigma)^H h^(1-2/sigma)dh.

This gives respectively rho^sigma, rho log(1/rho),
and rho^(2-sigma) for sigma<1, sigma=1, and sigma>1.
The finite physical horizon is included in the constant.
All rates are independent of the fine floor and U.

## Support-function comparison and multiplier

At the actual frozen flow use k on small controlled marks,
ell on large controlled marks during the objective horizon,
and zero relative control outside that horizon. This is
a legal support-function test without any feasibility claim.

The trial objective is the nonnegative common ell-b action
plus the small-mark (k-ell)c correction. Its negative part
is paid by N3. In the source term, global nonnegativity
and live F_I<M0 imply delta^2F_I>=-2M0; the large-mark
negative source is at most C tau M0 rho^-sigma.
The exterior reference term remains inside the already
positive d-C_ref margin. Thus N4 is correct.

Choosing rho=tau^(1/(2sigma)) for sigma<1 and
rho=sqrt(tau) for sigma>=1 gives the stated N5, with
the harmless logarithm at sigma=1. Hence a fixed
negative dual value excludes tau approaching zero.
No uniform bound for a fixed-band derivative envelope
is imported.

## Negative height-curvature estimate

For s=(delta^2F_I)_- the scalar relation
tau chi s<=R_++c_- is exact. Dividing by the proved
positive tau lower bound and the physical-time
gap chi>=Delta, then applying FHC's support estimate
and N3, proves N8 with the correct literal-height
normalization.

The note retains the negative exterior-curvature
debt before exhausting the original marks. It does
not infer convergence of positive curvature or
a receiving-centre contact property.

The occupation-only restriction is necessary:
a uniform integral of M/h does not give uniform
integrability at small h. N3 must not be transferred
to OHC from that total bound alone. The candidate
states this limitation explicitly.

