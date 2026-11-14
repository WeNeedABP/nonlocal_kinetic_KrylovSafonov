# Independent audit of the hierarchical comb with selected-band spread

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Result: **PASS at the stated frozen-prior, selected-band scope.**

Exact primary file audited:

- `notes/hierarchical_comb_retains_selected_band_velocity_spread.md`,
  HVC v1, Git blob `bd57ae89855b89831b058b4e9cb94bc02984ceb5`.

The auditor read HVC in full and independently reconstructed its
hierarchy, likelihood tilt, covariance argument, and intermediate-age
countertest. Its amplitude dependency FCA was also read in full at
exact blob `7e13fa1d31aaa77772e11cfa9cc40552f9935a54`. No correction
was needed. The audit does not promote the frozen construction to an
actual native law or an all-age posterior theorem.

## 1. Packing and the retained amplitude experiment

The three scale identities in HVC5 are mutually consistent:
R_j=(c_v/r)h_j^(1/sigma) and delta_j=h_j^(1+1/sigma)/r.
The new velocity length ratio K_j^(-1/beta) therefore gives

    delta_(j+1)/(delta_j/K_j)=K_j^(1-(sigma+1)/beta),
    h_(j+1)/L_j<=C(h_j/delta_j)K_j^(1-sigma/beta).

Both tend to zero under the stated beta<min(1,sigma). Thus the
required even spatial grid multiples exist, and the next age can
be made smaller than its new spatial subparent despite the K_j
velocity-bin encoding. The spatial grids, disjoint subparents,
velocity children, and final smooth compact bumps can all be
chosen for each finite N with one compact support box.

The conditional relative pattern is repeated identically in
neighboring grid children. Collapsing all later descendants at
level j changes X+hV by at most
[epsilon_c+(1+eta)c_v]delta_j/2. The stable L1 translation bound
therefore gives the required uniformly small output error at BOTH
amplitudes. A parent velocity center only gives a common circle
translation. Its bounded size enters the existing full-line
wrapping error as C h_j, already allowed by the packing choice.

FCA's exact wrapped-parent potential, circle Doeblin gap, phase
sweep, and full stable-tail coupling therefore survive. In
particular the same single coefficient c(v), binary on both
velocity clusters, is used on every band. The resulting lower
bound c_* N is not obtained by summing incompatible posterior
denominators or changing the coefficient with scale.

## 2. The uniform Frostman bound has no depth-dependent constant

At one velocity subdivision, intervals of radius s>=R/K meet at
most C K s/R equal-mass children. For R'<=s<R/K they meet at most
two children of mass 1/K=(R'/R)^beta. If s<R', at most one child
is encountered before the first level where one of those cases
applies. The accumulated mass of that single branch is exactly
the beta power of its length ratio. This prevents multiplication
of constants over the depth. The final C/R_N smooth-density bound
supplies the same estimate below the last scale.

For h in the selected band, an individual spatial grid child has
diameters O(delta_j) and O(R_j). HVC2 makes the likelihood ratio
on that entire phase support bounded independently of the child,
output, level, and N. Conditional tilting therefore preserves the
velocity Frostman estimate there. Mixing these conditional laws
preserves the upper small-ball bound. This justifies the claim
for an arbitrary likelihood in HVC2, including each fixed-output
stable likelihood. It is not an inference from the unconditioned
velocity marginal alone.

## 3. Full joint covariance keeps the hidden correlation

Condition on a neighboring grid pair, parent, and color. Given
the internal relative phase variable theta, the two positions
differ by exactly delta_j and their velocities agree. Their
likelihood ratio is structurally bounded, so the conditional
Bernoulli variance contributes c_B in the normalized X direction.

The covariance of the theta-conditional means is positive
semidefinite. Its V diagonal is bounded below by the just-proved
conditional Frostman estimate and bounded above by the compact
normalized diameter. The other diagonal is also bounded above.
For a positive semidefinite two-by-two matrix C,

    det[diag(c_B,0)+C]>=c_B C_22.

The determinant lower bound and trace upper bound give a positive
smallest eigenvalue. This argument is valid even when the finer
spatial and velocity encodings are strongly correlated. Mixing
pairs only adds positive semidefinite covariance. Rescaling gives
exactly HVC4, without asserting Cov(V|X) or an all-projection
small-ball theorem.

## 4. The all-age failure is explicit and compatible with the bands

At a chosen level-(j+1) velocity bin, all its spatial copies are
included in m_j. The other velocity branches are separated by
at least D_j/4; earlier ancestor gaps and the other color are
larger. The bin mass depends on the new K_j only through a
factor 1/K_j, whereas D_j/R_(j+1)=K_j^(1/beta-1) grows as a
positive power. Hence the choice

    bar_rho_j=D_j/[16(log(1/m_j)+j)]

can satisfy bar_rho_j/R_(j+1)->infinity.

The soft exponential likelihood in HVC15 has normalized velocity
score at most one and no spatial score. It is bounded below on
the selected bin and at most m_j^4 e^(-4j) outside it. After
normalization the bin receives probability tending to one, while
its radius relative to bar_rho_j tends to zero. This contradicts
every fixed positive power small-ball bound at those intermediate
ages. The construction may be read along finite priors with
N>=j+1; an infinite singular measure is unnecessary.

This does not conflict with HVC3: the selected-band velocity
resolution is R_j, too coarse to isolate a level-(j+1) bin. The
intermediate likelihood has finer resolution inside the large
gap. The same large K_j that permits the spatial packing creates
that separation of scales.

## 5. Scope retained by the audit

HVC proves that compact moments, likelihood-conditioned velocity
spread on the selected amplitude-loss bands, and full joint
covariance on those bands do not bound the arbitrary frozen-prior
age/amplitude telescope. It expressly fails the continuum-of-ages
posterior premise supplied by KLP to genuine old native cohorts.
It therefore does not refute KLP, an all-age posterior approach,
or the authoritative Hölder target. This distinction is essential
and is correctly retained in the source.

The auditor did not devise HVC's hierarchy and did not participate
in its proof before this read. Root requested this independent
audit after its own reconstruction. No numerical diagnostic was
used as proof in this audit.
