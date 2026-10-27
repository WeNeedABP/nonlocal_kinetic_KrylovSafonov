# Independent reconstruction of the weighted characteristic envelope

**Date:** 2026-10-27.  
**Reviewer:** /root/direct_hitting, distinct from the WCE author.  
**Candidate:** \`weighted_characteristic_pair_envelope_20261027a.md\`,
substantive version \`4e79b6b81f3d92de59c9ef5ca76c786b2c7ff324\`,
with the harmless normalized-coordinate correction incorporated in
\`c0c859ddf264be2b9fe48f83773e48a128f152c9\`.

**Verdict:** NO_GAP_FOUND in WCE1--7's stated auxiliary conclusion.
This is a written reconstruction, not formal verification or a full
target solution.

## WCA1. Geometry, coercivity, and exact zero

The central gauge gives
\(|\tau|,|v_*|\le1\) and \(|x_*-\tau v_*/2|\le1\), hence
\(|x_*|\le3/2\). The candidate originally wrote \(|x_*|\le1\);
the author corrected it. Every ensuing argument only needed a fixed
compact coordinate bound, so no mathematical estimate changes.

For
\(\Psi=t^2+\phi_q(x-tv-x_*)+\phi_q(y-tw)
               +\phi_q(v-v_*)+\phi_q(w)\),
the two characteristic terms have zero pair transport and
\(\mathcal T\Psi=2t\). The fixed lag in the first copy does not enter
this derivative.

If \(\Psi\le S\), then time is bounded by \(S^{1/2}\), velocities and
characteristic positions by \(C(1+S)^{1/q}\), and physical positions
by their sum and product. Thus
\(R\le C(1+S)^{1/q+1/2}\), giving the exact exponent
\(q_{\rm eff}=2q/(q+2)\). The chosen
\(q=\min(1,\sigma)/2\) and \(\alpha_0<\min(1,\sigma)/4\)
indeed give \(q_{\rm eff}>\alpha_0\).

At a ratio competitor at least one, positivity and sharpness imply
\(\alpha\Psi\le P-1\). The bound
\((P-1)/\alpha\le(CR)^{\alpha_0}\log(CR)\)
therefore confines every such competitor to one structural compact.
At infinity the ratio tends to zero. Since the original contact has
ratio one, the maximum is attained and is \(1+O(\alpha)\).
The resulting weighted excess is globally nonpositive without a
sign restriction on \(A\), directly by the definition of its supremum.

Spatial growth of \(A\) is at most \(|x-y|^{\alpha/(1+\sigma)}\);
the confinement has the larger power \(q\).
This gives attained spatial winners and uniform coercivity on compact
time/velocity sets. At the global weighted maximizing state, the
spatial envelope is exactly zero. A fixed spatial competitor supplies
the \(C_T(1+|V|)^q\) nonnegative-deficit tail bound.

## WCA2. Source and joint kernel

For \(\phi_q(a)=(1+|a|^2)^{q/2}-1\), the absolute centered stable
integral is uniformly finite for \(q<\sigma\). Near a large base
point split at a sufficiently small fixed multiple of \(1+|a|\), so
the intervening segment remains comparable to that base radius.
The Hessian is \(O((1+|a|)^{q-2})\); the far bound is
\(C(|h|^q+(1+|a|)^q)\). Both integrals are
\(O((1+|a|)^{q-\sigma})\). Bounded base points use the ordinary smooth
local and integrable-tail bounds.

In a characteristic term, the increment is \(-th\), so scaling gives
the factor \(|t|^\sigma\), with exactly zero operator at \(t=0\).
The joint operator's exact marginals allow this calculation term by
term. Its full ellipticity, already separately audited in ELC, is
used only to enter the ordinary pair-velocity extremal class.

At an upper spatial-envelope contact, divide the actual solution by
\(M_\alpha\); spatial stationarity then yields the two gradients
\(\alpha D_x\Psi\) and \(-\alpha D_y\Psi\). The equation for the fixed
pair is
\[
 W_t-L_JW=(h_1-h_2)/M_\alpha
                    -\alpha(\mathcal T\Psi-L_J\Psi).
\]
The old physical pair remains an admissible competitor at every joint
velocity jump. The pasted upper test therefore raises its generator.
At a past-time contact the test derivative is at most the classical
derivative. These are exactly the signs required for the claimed
upper inequality for \(F\), and hence the lower inequality for \(G\).

## WCA3. Clipping and ordinary viscosity passage

A common monotone scalar clipping map preserves the sharp modulus and
does not increase a positive pair difference. When the pair difference
is negative, the clipped difference is at most zero. Thus
\(A_R\le\max(A,0)\), which retains global nonpositivity of the weighted
excess with the *original* \(M_\alpha\).
The selected maximizer is unchanged for sufficiently large clipping
height.

At fixed clipping height \(L_R\sim R^\alpha\), bounded classical
approximants can only have spatial winners of size
\(C_{\alpha,T,V}(1+R^{\alpha/q})\).
Since \(\alpha/q<1\), this is \(o(R)\).
The sharp growth bound on that spatial ball shows the clipping is
inactive at all local receiving points and at velocities up to a
constant multiple of \(R\), after enlarging its fixed coefficient.
The changed receiver tail gives
\(C_{\alpha,T,V}R^{\alpha-\sigma}\to0\).

TRC permits an equation neighborhood covering that fixed spatial ball
and an independently chosen exhaustion of receiving compacts.
For a fixed clipped input, its global norm and the confinement's
\(q\)-growth dominate pair-envelope tails. This justifies local uniform
envelope convergence and each patched Pucci integral.
After removal of clipping, the true clipped envelopes have the uniform
nonnegative tail bound from WCE3; it passes the remaining integral.
Constants depending on fixed \(\alpha\) are confined to approximation
choices and vanishing clipping errors. The resulting source constant
is the structural one from WCE4.

## WCA4. Point estimate and winners

Given the ordinary point estimate cited and normalized in BPE3,
\(G\ge0\), its exact zero contact, and the source \(C_T\alpha\) yield
the stated weak-\(L^{\varepsilon_*}\) bound.
The smaller-exponent moment follows by the layer-cake integral.
If boundedness is demanded by the external theorem,
\(\min(G,N)\) is a supersolution: below the cap the reduced exterior
values improve the lower inequality; at the constant cap its patched
generator is nonpositive and its past lower-test derivative is
nonnegative. Thus the capping argument is sound.

At \(G\le k\alpha\), the winner has
\(A/M_\alpha\ge1-k\alpha\).
The spatial confinement absorbs the logarithmic power increment,
giving \(|x|+|y|\le C(1+k)^{1/q}\).
Since \(M_\alpha\ge1\), sharpness then gives
\(\rho_\tau^\alpha\ge1-k\alpha\), and hence
\(\rho_\tau\ge e^{-2k}\) when \(k\alpha\le1/2\).

This controls actual winning positions and their phase separation at
many pair-velocity/time states. It does not identify their positions
across states or supply a common physical receiving region.

The external ordinary parabolic theorem is used with the primary-source
interface already checked in BPE; its full proof is not re-proved here.

