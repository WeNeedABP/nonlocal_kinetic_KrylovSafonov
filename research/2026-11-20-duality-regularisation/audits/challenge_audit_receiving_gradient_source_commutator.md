# Independent audit of the source-paid receiving-gradient current

Date: 20 November 2026. Reviewer: `/root/native_challenge`.

Reviewed the complete RGC34 source
`notes/mollification_receiver_gradient_native_source_commutator.md`,
exact **a47ba4fd2251f5514fc4b9310dd16af008b35851**. Its load-bearing
receiver derivative RFD34 **23960b06970d64b9cfc76a75f115405c27a212d2**
was independently audited in
`challenge_audit_receiver_differentiable_flux_gauge.md`, exact
**d776054e70acd947a61e53668aae8e465498df68**. The following is a
direct reconstruction; no generic adjoint density is used.

**Verdict: NO_GAP_FOUND in the stated full-Riesz or separately
localized current-estimate scope.**

For d+sigma>2, the scalar kernel |w|^(2-d-sigma) is decreasing at
infinity and locally integrable. Its integral over any ball of radius
R is at most C R^(2-sigma), uniformly over the departure point.
This proves G4 and almost-everywhere finiteness of the receiving
potential for a finite source measure.

The square Cauchy--Schwarz factor in G7 is exact:
`|grad N|^2/K <=C |w|^(2-d-sigma)`. The original row remains at the
source in both the energy and complementary factor. Integrating gives
G8; Cauchy--Schwarz against the local potential mass gives G9 with
power R^(1-sigma/2). For small/large displacement truncations the same
inequality applied to their differences, followed by monotone energy
exhaustion, makes the currents Cauchy in the weighted L2 space. Thus
the compensated current is genuinely defined, not just formally PV.

For sigma>=1, the current distribution uses the symmetric source-value
subtraction. In the difference J_(g mu)-g J_mu, testing the second
term against g times the test gives exactly the same subtraction
g(u)psi(u) as the first. They cancel, leaving the ordinary compensated
receiving integral G11. No symmetry exchanging u and v is inserted.
This proves G12 and the receiver-weighted G13, with its actual receiver
weight still inside the source integral.

The inverse-power scalar inequality G14 follows from the tangent
inequality for a^(-p/2):
`p(a-1)+2(a^(-p/2)-1)>=0`. Hence the receiving square is paid by the
original F(u)=u^(-p) Bregman jump for every p>0. Disintegration in
(t,x) is legitimate even for a singular spatial marginal; it does
not replace that marginal by Lebesgue measure.

In the one-dimensional complementary range, the localized potential
mass bound follows because the exponent 2-d-sigma is nonnegative.
On a receiving B_R and sources outside B_L with L>=2R, the odd
current kernel is bounded by C L^(1-d-sigma), giving G15 after
multiplication by the bounded colour difference and receiving volume.
That is a real retained far-source term, not an unasserted moment.

The note correctly distinguishes this covariant current from a full
derivative of the zeroth coloured flux defect, and from the remaining
product g J_mu. Neither generic phase density nor kinetic spatial
transport control follows from these verified estimates.
