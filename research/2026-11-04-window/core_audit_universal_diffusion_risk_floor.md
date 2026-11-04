# Audit of the covariance-universal diffusion risk floor

Date: 2026-11-04. Auditor: /root/core_response.
Source: `regularization_universal_diffusion_risk_floor.md`,
Git blob `c39de81d9b53d3a623c93ee5c31221a9ac37a8d3`.
Disposition: **NO_GAP_FOUND in the stated compactness strengthening.**

The note was read in full. FDR's actual-limit and conditional
occupation-positivity interfaces were independently reconstructed in
the earlier core audit. TSCM was read in full, including the reduction
of compact measure currents to the cited strong-source averaging
theorem.

## 1. Compactness of the whole diffusion class

The actual-law kinetic occupation estimate supplies a common
\(L^\gamma\) bound for the phase densities of all progressively
measurable covariance controls in the fixed elliptic interval.
Their exact forward equation has the conditional matrix current
\(G=E[A_t\delta_{(t,X_t,V_t)}]dt\), with uniformly bounded trace mass.
TSCM's localized measure-source averaging argument consequently
gives strong compactness of compact velocity averages.

Uniform velocity and position second moments pay removal of the
velocity and spatial cutoffs. The deterministic time marginal pays
the endpoint time strips by their length. These steps give
total-variation relative compactness of the spatial occupations,
uniformly over the entire actual diffusion class.

For closedness, retain the bracket primitive \(B=\int A\) in the
joint path limit. Its Lipschitz elliptic increment inequalities are
closed. Uniform fourth maximal moments permit passage of the
martingale product identities, so the limit still has bracket \(2B\)
in the retained joint filtration. The predictable derivative of
\(B\) gives an actual Brownian representation with the same
covariance bounds. Compactness of the initial set retains a
permitted deterministic initial point after subselection.
Continuous test-function time integrals identify this path-law
occupation with the strong spatial limit. Thus the occupation class
is closed as well as relatively compact.

## 2. The positive minimum and its parameter dependence

FDR's tube, reachability, and kinetic-density-point subtraction
argument proves positivity almost everywhere of each limiting
spatial occupation density. The overlap of two unit-mass densities
is
\[
\int\min(m_0,m_1)
=1-\frac12\|\mu_0-\mu_1\|_{\rm TV},
\]
with the full variation norm used in the source. It is continuous
for total-variation convergence.

A continuous positive function on the compact pair class has a
strictly positive minimum. Equivalently, a sequence whose overlap
tends to zero would converge to an admissible pair of positive
densities with zero overlap. Hence the risk floor depends only on
the local covariance interval, dimension, initial compact, and
fixed horizon. The argument needs no quantitative pointwise
density lower bound and makes no terminal-density assertion.

For each fixed additional small-jump class parameter, strong spatial
compactness and the actual martingale-limit argument put every
subsequential limit inside that same diffusion class. Overlap
continuity therefore gives the displayed universal lower liminf.
The onset scale can depend on the additional class constants; the
proof does not make it uniform as an annular ratio degenerates.

## 3. The completion criterion has the correct order

In the fixed-ratio AIC family the covariance interval is independent
of the inner ratio. Therefore the lower limiting risk floor is
independent of that ratio, although its small-jump onset is not.

The sufficient transfer condition is correctly written as
\[
\lim_{c\downarrow0}\limsup_{n\to\infty}\text{transfer error}(n,c)=0.
\]
Choose one fixed \(c\) using the universal positive floor, then take
\(n\) beyond that fixed class's onset. This removes the previous
need to compare a fidelity modulus with a separately vanishing
ratio-dependent floor.

The transfer condition itself is not proved. Neither a private
profile-dependent \(c_n\) nor a small path-displacement bound
supplies it for arbitrary varying Borel decoders. UDR is a valid
parameter-order improvement, not a completion of the original
stable-like regularity argument.
