# Review of the Gaussian Fisher-deficit collision lemma

Reviewer: theorem-interface worker, 2026-10-24. Verdict:
**NO_GAP_FOUND for GDP1--GDP5 in their explicit frozen-collision scope.**
Candidate `gaussian_drift_probe.md`, blob
`2617548944a8d02e722720ca87bf0fffe9541e3f`, was read completely and its
formulas reconstructed. The reviewer assigned the Gaussian-posterior
probe and discussed its aim with the author; the author and its child
developed the compact-prior simplification. This is a separate-worker
shared-discussion audit, not formal verification or an independent
discovery of the lemma.

For a compactly supported finite prior, the posterior mean identity
`B=y+m(log p)'` and Gaussian integration by parts give the nonnegative
first variation `m^-2 E[(B(v+Z)-v)^2]`, including the mass derivative
`1/m`. Homogeneity gives its integral against the prior as the Fisher
deficit. The finite positive perturbations used later are admissible:
their loss density is bounded relative to the original prior. All
directional derivative integrals are finite because the original
posterior mean is bounded and the added measures have compact support;
the Gaussian score and its first derivative have polynomial bounds.

The two-copy conditional variance formula in GDP2 has the correct
factor 1/2. Bounding the observation density by `(2 pi m)^(-1/2)`
and integrating the product of two Gaussian densities yields exactly
`2^(-1/2) exp(-(u-v)^2/(4m))`. Since `|u-v|<=2R`, this proves the
stated comparison between posterior and total prior variance. Its
constant is deliberately not uniform as R grows or m decreases.

For GDP3, small normalized deficit therefore forces the priors toward
a point mass along every subsequence. The Gaussian convolutions of
the bounded posterior functions B and B squared, and their first two
derivatives, converge uniformly on the required compact u interval.
Differentiating

    m^2 d(u)=(G_m*B^2)(u)-2u(G_m*B)(u)+u^2

gives the displayed coefficient -4 on `G_m'*B`. At a point prior the
second derivative is exactly `2/m^2`. Compactness consequently gives
the positive uniform threshold delta_*(R,m) claimed in GDP3. No
effective lower bound on that threshold is supplied or inferred.

Evenness of the collision kernel turns the positive and negative
increments into one centered difference over w>0, without an extra
factor 1/2. Its lower bound is `w^2/m^2`, so integration gives
`lambda M/((2-sigma)m^2)` exactly. For increments epsilon<|w|<1 this
is an actual one-sided positive-measure variation; the second
derivative bound supplies a `Cw^2` majorant when epsilon tends to
zero. This proves the frozen-direction collision claim without
assuming a rough kinetic chain rule or preservation of compact
velocity support by the dynamics.

Finally, direct differentiation of vertical Fisher information under
`Tp=-m partial_xv p` yields the GDP5 formula

    I_v'=-2 int p ell_x ell_v+2m int p ell_xv ell_vv.

Using `U=-m ell_v`, `V_post=m+m^2 ell_vv`, and one integration by
parts gives `D_m'=(2/m^2) int p V_post U_x`, with the stated sign.
This is a smooth-decaying calculation only. Its signed compression
term remains uncontrolled.

The note correctly retains all limitations: compact velocity prior,
increments below one, no uniform small-m threshold, no spatially
rough chain rule, no uncontrolled exit-source test, and no inference
of occupation or Holder regularity. In particular the untruncated
stable tail can give an infinite directional derivative of this
bounded concave functional; treating its finite jump rate as a bound
for the quadratic first-variation test would be invalid and is not
done in the proof.
