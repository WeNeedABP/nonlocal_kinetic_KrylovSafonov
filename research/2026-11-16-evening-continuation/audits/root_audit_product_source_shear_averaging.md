# Independent review of product-source shear averaging

Date: 2026-11-16 UTC. Reviewer: `/root`.
Source: `notes/native_product_source_shear_averaging_and_stable_mark_cost.md`,
PRA26 v1, blob `2c03d3eb05def107765b3e4e00e99bf0ff0be097`.

Verdict: **NO_GAP_FOUND after the harmless normalization C_F>=1 is made
explicit.** The endpoint projection estimate and smooth-comb outgoing
energy obstruction are valid in their stated product-snapshot scope.
No actual propagated native coefficient-current bound is proved.

## Constant clarification

The low-frequency proof of PRA4 uses total probability mass, so its
displayed constant C C_F requires C_F>=1. This is already explicit in
the inherited PFC hypothesis. Without this convention the R<1 assertion
is not generally valid for arbitrarily small C_F. Replacing C_F by
max(1,C_F) resolves this issue and changes none of the conclusions or
uniformity of the comb example. The high-frequency application itself
uses R>=1. The author has been asked to preserve v1 before this revision.

## Endpoint estimate reconstructed

Let g(x,v)=b(x,v)eta(v). Its v-Fourier transform is square integrable
against mu(dx)d zeta, with norm squared at most
||eta||_infinity integral |b|^2 d(mu tensor eta). The Fourier slice at
slope r is the x-Fourier transform of ghat(x,rk)mu(dx).

Changing variables zeta=rk in the averaged homogeneous H^(beta/2)
square leaves a k-weight |k|^(beta-1). On the cone r0<=zeta/k<=r1,
this is at most C|zeta|^(beta-1). The Frostman--Schur estimate on
|k|<=|zeta|/r0 contributes precisely the inverse power
|zeta|^(1-beta). They cancel. Integrating the remaining v-Fourier L2
mass once proves the endpoint; there is no unjustified constant-per-
dyadic-band summation. Low frequencies are bounded by total mass and
Cauchy--Schwarz. All these arguments permit complex labels and general
measurable bounded b by L2 approximation.

On a compact y interval a fixed positive eta and fixed compact mass of
mu give a uniform lower bound on rho_r. Bounded eta' gives a uniform
Lipschitz bound for rho_r. Multiplication by a smooth compact cutoff
divided by rho_r is therefore bounded on the asserted fractional
Sobolev space. This proves the local posterior conclusion, not a
global weighted one.

For a separate label b_w at every mark the uniform translation bound
costs |w|^beta. Integrating |w|^(-1-sigma) gives exactly the threshold
and logarithmic endpoint in PRA10. For one mark-independent label the
fractional-energy integral instead belongs to its single Sobolev norm;
the equality beta=sigma is then allowed. The source distinguishes these
two quantifier orders correctly.

## Comb obstruction reconstructed

With M=floor(N^beta/100), the normalized M bumps of width N^-1 have
uniform beta-Frostman mass bounds: below their width use the density
bound N/M; between width and separation use O(1/M); beyond separation
use O(h). Constants cover bounded N and M=1.

For b(v)=cos(Nv), the Fourier numerator has the exact two shifted eta
factors in PRA13. Positivity of the Student Fourier transform follows
from its positive Gaussian mixture. For k in [0.6N,0.9N], a slope
interval of length c/N lies inside [1,2] and makes rk-N small. The
other Fourier term cannot cancel it. The spatial grid has O(N/M)
disjoint peaks of fixed width in that band, each with uniformly
positive squared Fourier size; the divisor 100 also supplies such
peaks when beta=1. Multiplying by k^sigma yields N^sigma/M.

The passage to the actual posterior is legitimate. The reference
rho_r is a mixture of fixed Student translates and therefore has
uniform L-infinity and full H^(sigma/2) bounds. The exact product
difference f=rho B implies PRA17 using |B|<=1. Since rho^2<=C rho,
the large numerator energy forces the claimed outgoing rho-weighted
posterior energy. The change u=rw contributes r^sigma, bounded on
[1,2]. All marks and the original fixed ellipticity endpoints remain.

## Scope and inherited interfaces

The complete PRA26 source was read. The reviewer also reopened PFC's
Frostman--Schur proof, CPC's full conditional concentration argument,
and NLA1--3 through its bounded whole-prefix density NLA7. These
support the stated literal-birth application. In particular CPC's
written exponent is below sigma, and the bounded NLA prefix transfers
the original-law upper concentration to its specified natural-law
product-born population. A later reset is product at its birth; it
does not make the future evolved population product.

The calibration uses smooth product snapshots and a smooth scalar
even row at fixed contrast. It neither maintains the comb under
physical evolution nor satisfies the full repeated-source/native-work
package. Its divergence cannot be called a counterexample to a
physical-time current estimate or to the target Holder theorem.
