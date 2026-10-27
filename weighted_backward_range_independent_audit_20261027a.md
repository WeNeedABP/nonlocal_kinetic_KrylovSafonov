# Independent reconstruction of the weighted backward-range lemma

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.
Reviewed source: `weighted_extrema_backward_range_20261027a.md`, frozen
hash `4cb0c136e52155c7e7df5b4b543be49716fe7781`.
The full initial reconstruction used `075bf9b62d8de2cdd1361807e9efb4b5242a41dc`;
the final version adds the forward range clarification suggested in this
review. The parent proposed the main separated-extrema argument, so this
is an independent reconstruction of a shared-team derivation.

**Verdict:** no substantive gap found in WCR1–WCR4, within the previously
audited WCE/STF and TVA/TRC inputs. The result supplies the bounded
same-time near-extremal interface. It does not supply spatial overlap.

## WR1. Global scalar supports and the exact gap constraint

For each compact time strip, the individual phase penalties grow as
\(q>\alpha\), including along characteristic directions, while the
profile's relative same-time growth has order \(\alpha\). The
additive time value is already continuous and locally bounded by STF.
Thus the two phase extrema are finite, attained, and continuous, with
maximizers confined uniformly on that strip for each profile.

Their separation is exactly the supremum of the separated pair
expression. WCE's global weighted maximality therefore gives
\(h(t)-\ell(t)\le1+\alpha t^2\), with equality at the weighted
maximizing time. This is an algebraic identity, not an assumption
about a common spatial maximizer.

If a scalar test touches \(h\) from above, adding
\(\alpha\psi_+\) gives a local-time, global-phase upper support
for \(u/M\). Since \(T\psi_+=0\), its kinetic derivative is the
scalar derivative. In a patched nonlocal test, actual exterior values
are below the full support, and the full support has integrable
\(q<\sigma\) growth. Monotonicity of the extremal therefore permits
its generator as an upper bound. WCE4 bounds that generator uniformly
in the winning phase point. The lower-envelope argument has the
opposite signs. This proves the two scalar ODE inequalities directly
for the viscosity profile.

## WR2. Backwards two-sided range and the later neighborhood

For \(t\le\widehat t\), the ODEs first give
\(h(t)\ge\widehat h-C_T\alpha\) and
\(\ell(t)\le\widehat\ell+C_T\alpha\). Combining them with the
upper gap constraint and equality at \(\widehat t\) gives the two
remaining inequalities. The bounded difference
\(t^2-\widehat t^2\) on a fixed strip is correctly absorbed into
\(C_T\alpha\).

The fixed level gap is
\(\Gamma_\alpha=M(1+\alpha\widehat t^2)\in[1,1+C\alpha]\).
At the actual high/low maximizers, the penalty signs give normalized
values at least one and at most zero, respectively, with only
\(O(\alpha)\) overshoots. Division by \(\Gamma_\alpha\ge1\)
preserves a same-time seminorm at most one.

The final version also records the needed later neighborhood when
\(\widehat t<0\): for \(t\ge\widehat t\), the favorable forward
ODE bounds are
\(h(t)\le\widehat h+C\alpha(t-\widehat t)\) and
\(\ell(t)\ge\widehat\ell-C\alpha(t-\widehat t)\).
These already extend the *range* estimate to a later negative-time
neighborhood. Two-sided forward closeness of both extrema is neither
needed nor asserted. When \(\widehat t=0\), both initial points are
moved to one common negative time by continuity instead.

## WR3. Fixed-radius clipping and the order of choices

On a fixed time/spatial patch, the range allowance is
\(C_X\alpha(1+|v|^q)\). Choosing
\(a_R=K_X\alpha R^q\) leaves the profile unchanged at the equation
points and all receivers of velocity at most \(2R\). At a fixed
bounded base velocity the altered tail is bounded by

\[
 C_X\alpha\int_{|j|\gtrsim R}(1+|j|^q)|j|^{-d-\sigma}\,dj
 \le C_X\alpha R^{q-\sigma}.
\]

This is a valid exterior perturbation of both viscosity extremals.
The midpoint shift makes TVA's symmetric global norm bound exactly
the intended interval enlargement; adding the midpoint back and
affinely normalizing yields range \([0,1]\). For fixed \(R\), the
approximation error can be chosen \(o(\alpha)\), and both endpoint
deficits and source remain \(O(\alpha)\).

The displayed tradeoff is essential and is retained: increasing \(R\)
decreases the source coefficient but increases the interval deficit
like \(\alpha R^q\). The proof fixes the geometric patch and \(R\)
before taking the small-exponent and approximation limits. It makes
no simultaneous-smallness assertion at fixed alpha.

Thus WCR closes the range premise that STF alone did not supply for
SAC's actual first-jump application. It leaves the positive projected
overlap obligation unchanged.
