# Independent audit of the weighted near-local blowup

Audited source: `near_local_weighted_holder_blowup_20261026b.md`, Git blob
`641f2d21c126dde9c3f0aaaec72cc231fbc869b4` (NLB).
The source was reconstructed independently from its complete text.

Verdict: **NO GAP FOUND in the stated conditional theorem.** The sole local
input is the continuous-viscosity, one-sided ancient Liouville theorem
specified as LVT. Its proposed discharge is a separate proof in
`local_kinetic_viscosity_pucci_bridge_20261026b.md`; this audit does not
replace the independent audit of that bridge or of its external source.

## 1. Selection and compactness

The symmetric Galilean quasi-distance has a uniform quasi-triangle
constant for sigma in a fixed compact subinterval of `(1,2]`. Its central
spatial increment introduces only products of one time increment and one
velocity increment. Left invariance and sigma-homogeneity are exact.

The weight ignores the upper time boundary and is strictly positive on
the target compact cylinder. Each individual weighted seminorm is finite
by classical derivative bounds on a compact neighborhood; no uniform
derivative bound is used. A half-maximizing actual pair therefore exists.
With the notation of NLB3, the decisive inequalities are

\[
 A_n\ge \tfrac12 M_n(r_n/b_n)^\alpha,
 \qquad r_n/b_n\to0.
\]

Order the pair with the later time as center. The expanding backward
quasi-balls then lie inside the original domain, even when the center
approaches its top time. Their weights are bounded below by a structural
multiple of `b_n`. Comparing any pair in such a ball against the original
weighted supremum gives a uniform local kinetic `C^alpha` seminorm after
division by `A_n`. This directly provides compactness despite varying
sigma. It also gives the growth bound at every fixed scale.

The rescaled second point stays at quasi-distance one and has normalized
value of absolute size one. Its limiting value survives local uniform
convergence, so the ancient limit is nonconstant, including when the
second point has time zero. The later Liouville conclusion extends to
that trace by continuity.

## 2. Equation and tails

The Galilean spatial shift in NLB3 is essential and correct. The exact
scaling preserves the factor `(2-sigma_n)` and the ellipticity constants;
the source tends uniformly to zero because

\[
 r_n^{\sigma_n}/A_n
 \le 2M_n^{-1}r_n^{\sigma_n-\alpha}b_n^\alpha\le2M_n^{-1}.
\]

Inside the expanding region the velocity-tail bound is
`C(1+|w|^alpha)`. Beyond that region the whole-velocity boundedness gives
only `C/A_n`, but the outer integral is at most

\[
 C(2-\sigma_n)A_n^{-1}R_n^{-\sigma_n}
 \le C(2-\sigma_n)M_n^{-1}R_n^{\alpha-\sigma_n}\to0.
\]

This removes the normalization-induced large far tail. The intermediate
tail at any fixed radius also tends to zero since sigma stays above
alpha. These estimates are uniform for test contacts in a compact set.

## 3. Viscosity passage and local ellipticity

For an upper test, nearby local maxima and the classical equation give
`T phi <= M^+ phi + vanishing error` after patching the test in a fixed
velocity ball. The lower-test inequality is the reverse one. If the
equation is only a.e., first discard the exterior tail with its uniform
absolute bound. The remaining classical transport and inner extremal
integral are continuous locally, so the inequality extends to the contact
point. No evaluation of a chosen `L^infinity` representative is needed.

The centered-difference factor is exactly one half. Radial integration
therefore produces the angular extremals with matrices

\[
 A=\tfrac12\int_{S^{d-1}}a(\theta)\theta\theta^T\,d\theta,
 \qquad
 \frac{|S^{d-1}|\lambda}{2d}I\le A\le
 \frac{|S^{d-1}|\Lambda}{2d}I.
\]

The resulting angular class is contained in the displayed full matrix
Pucci class; equality of the two classes is neither true in general nor
needed. Only smooth tests are differentiated. The proof makes no
coefficient-convergence or `C^2`-compactness assumption.

## 4. Scope and corrections made before freezing

The source now explicitly requests a one-sided ancient-cylinder local
estimate, rather than silently extracting an ancient Liouville theorem
from a symmetric-cylinder estimate. It also handles an open original top
time by choosing arbitrary interior caps and then taking their supremum;
the compact derivative bounds used to ensure individual seminorm
finiteness need not hold at the original final endpoint. A formula escape
artifact was repaired before the above frozen version.

Subject to LVT, this proves a structural normalized near-local order band
in every dimension and at arbitrary fixed ellipticity contrast. At fixed
sigma, deterministic time/space rescaling yields a corresponding original
unnormalized estimate, with permitted sigma-dependent constants. No
conclusion for all orders in `(0,2)` follows from this argument.
