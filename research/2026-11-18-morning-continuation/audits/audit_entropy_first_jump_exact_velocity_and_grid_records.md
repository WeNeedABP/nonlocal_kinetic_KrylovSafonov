# Independent review of the first-jump records and their native deficits

Reviewed on 18 November 2026. The frozen FJR29 v1 source has Git blob
**33a3f27abac465cec076a5cf6e2ec80270629f65**. Verdict
**NO_GAP_FOUND** for the first-record subcoupling and for (4) under
its stated native hypotheses. Both times and both receiving velocities
can be matched exactly at mass \(c\ell^{\sigma-\varepsilon}\), with
spatial separation at most \(\ell\). This is a statement about
existing global conservative laws and their actual first records.
[Frozen candidate](../notes/geometry_first_jump_exact_velocity_and_grid_records.md)

## Marking and the survival law

Let \(\lambda_*,\Lambda_*\) be the actual bounds of the two laws. Apply
SFB to the wider class with bounds \(\lambda_*/2,\Lambda_*\) to choose
the velocity compact first. Choose a radius \(B\) with room for the
prehistory gate, and then
\(R>B+\sup_{v'\in U}|v'|+1\). For example
\(j=\lambda_*/(4R^{d+\sigma})\) gives an even finite
\(J=j1_{|w|<R}\,dw\) dominated by half the original Lévy lower bound.
These choices are independent of the grid width.

An explicit marking construction uses one independent sequence of
uniforms per finite-rate annulus, in chronological order within each
annulus. Reveal a uniform only at its assigned jump. Every original
martingale and bounded stopped hinge supermartingale retains its
respective property in this enlarged filtration. Indeed, these
properties also hold in the larger filtration
obtained by adjoining the complete independent arrays to the original
filtration. At an actual jump use the predictable acceptance
probability \(dJ/(q_t(w)|w|^{-d-\sigma}dw)\).
The tagged and untagged compensators in the progressively marked
filtration are \(dt\,J\) and \(dt\,(q_t(w)|w|^{-d-\sigma}dw-J)\).
All original trajectories and all their physical jumps are retained.

Let \(\tau\) be the first tag, \(N^1_t=1_{\tau\le t}\), and
\(\kappa=J(\mathbb R^d)\). The predictable intensity of \(N^1\) is
\(\kappa 1_{\tau\ge t}\). Product differentiation gives
\[
 d(e^{\kappa t}1_{\tau>t})
   =-e^{\kappa t}\bigl(dN^1_t-\kappa1_{\tau\ge t}\,dt\bigr).
\]
Thus \(M_t=e^{\kappa t}1_{\tau>t}\) is a bounded true martingale
on the prescribed horizon, initially one. Tilting by \(M_b\)
preserves the initial law and gives unit probability to survival on
the entire horizon.

I checked the change of compensator directly. For a nonnegative
predictable test \(f\) supported away from zero, project \(M_b\) to
the successive jumps of the untagged measure \(N^0\). At each of
these jumps \(M_t=M_{t-}\), since a jump has only one label. Hence
\[
 \widehat{\mathbb E}\int f\,dN^0
 =\mathbb E\int M_{t-} f
           (q_t(w)|w|^{-d-\sigma}dw-J(dw))\,dt
 =\widehat{\mathbb E}\int f
           (q_t(w)|w|^{-d-\sigma}dw-J(dw))\,dt .
\]
The last equality follows by predictable projection. Monotone exhaustion
gives the full jump compensator. Under the tilted law all jumps are untagged.
With the fixed symmetric truncation the possible change in small-jump
drift is the integral of \(w\) against the even finite measure \(J\)
on the unit ball, which vanishes. The pathwise flight identity and
zero continuous quadratic variation persist under this bounded
absolutely continuous change of measure. Thus SFB applies to one law
on the whole strip with lower bound \(\lambda_*/2\) and upper bound
\(\Lambda_*\), including when its row depends on past history.

## Returning to the true first mark

For a nonnegative test \(F\), compensate the tagged count under the
**original** law with the predictable factors \(1_{\tau\ge t}\) and
\(1_{G_{t-}}\), where \(G_{t-}\) bounds the entire prehistory.
The mark-dependent test is \(F(t,X_t,V_{t-}+w)\). Position is continuous,
so its use here is predictable. Since the tag compensator has an
absolutely continuous time marginal, there is no fixed-time atom.
Replacing \(1_{\tau\ge t}\) under this \(dt\) integral by
\(e^{-\kappa t}M_{t-}\) and projecting gives exactly (2). In
particular the sampling weight is \(e^{-\kappa t}\), and the field is
evaluated at the true post-jump velocity.

On \(G_{t-}\), \(|v'-V_{t-}|<R\) for every \(v'\in U\). Changing
variables within the finite mark integral gives the submeasure
\(je^{-\kappa t}\,dt\,1_U(v')\,dv'\,\mu_t(dx)\) of the original
first-record distribution, with the candidate's \(\mu_t\) under the
survival law. The compact velocity gate can use a strict margin above
the SFB bound, and bounded initial positions and kinetic flight supply
the corresponding spatial compact. Consequently each SFB compact-path
event is included in the predictable gate at its deterministic endpoint.

Choose disjoint cells inside the fixed positive-volume target cube,
of diameter at most \(\ell\) and comparable side length. There are
at least \(c\ell^{-d}\) such cells. SFB's ball bound gives each color
mass at least \(c\ell^{d+\sigma-\varepsilon}\) in every cell at each
time in the strip. The product of the two normalized restricted
measures with weight equal to their minimum mass has each marginal
dominated by its own restricted measure. Use the diagonal coupling
for \(t,v'\) and sum over cells. The resulting submarginals are
dominated by the original gated records and the integrated mass is
at least \(c\ell^{\sigma-\varepsilon}\). Time measurability follows
from that of the deterministic-time gated path evaluations and the
finite cell partition. If distinct spatial points are desired in
each matched pair, take disjoint interior subballs of comparable
radius for the two colors in every cell. The same count and power work.

The construction couples record coordinates. If prehistories are
included in the record, disintegrate each gated law of its physical
càdlàg path against its record coordinates, then use these conditional
probabilities over the constructed coupling. This retains the compact
prehistory gate and the submarginal domination. Every original law's
first-record probability is unconditioned on survival or on a tag in
the chosen interval. The original bit can be fixed at birth.

## Native optional comparison

In the native application use BSH's outward row with its actual
structural bounds, the original conditional bit masses, the fixed
absolute-time conventions and the sharp modulus on the growing
classical box. Choose the compacts and \(U\) before taking the box
index large. Along each gated record the position and velocity histories
and the true first receiver then all lie within that box. Each
\(D_i=\delta-a_i\), frozen at its actual kinetic-box exit, is a bounded
nonnegative supermartingale under its own original law and remains so
in its independently marked filtration. Ordinary optional sampling at
its own \(\tau_i\wedge b\) gives a bound by its initial deficit.
Submarginal domination and nonnegativity transfer this bound to the
post deficits on the record coupling. With original weighted
expectations the coupling can be multiplied by the smaller fixed
initial bit mass. Equivalently the conditional estimate includes the
fixed reciprocal prior lower bound in its constant. This argument
requires optional sampling only in the two original marginal
filtrations. The intermediate survival laws enter only in construction
of the record submeasure.

If either appropriate hinge is inactive the sum of deficits is at
least \(\delta\). With both active, their definitions and the
nonnegative barrier yield
\(W_j(t,z_0)\le D_0\) and \(W_j(t,z_1)\ge1-D_1\).
The matched time and velocity reduce the original kinetic modulus to
\(|x_0-x_1|^{\alpha/(1+\sigma)}\). This gives precisely the positive
part and the cap in (4). Send the classical index to infinity first
at fixed \(\alpha,\ell\). For fixed \(\delta>0\), the uncapped
positive part divided by \(\alpha\) tends to
\(\bigl[\log(1/\ell)/(1+\sigma)-C\bigr]_+\).
Since \(0<\varepsilon<\sigma\), multiplying this logarithm by the
constructed power of \(\ell\) does not diverge as \(\ell\) decreases.
The exact-phase overlap and the unrestricted Euclidean Hölder estimate
remain open.

## Source checks

| Input | Source blob | Matching review blob |
| --- | --- | --- |
| SFB29 v1 | f59f3ef98ad76cebb2c74072f73eb5d89923dd6e | 5afc45c52b82f6224708dd8e1c3244813a7073b2 |
| BSH28 v1 | 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3 | 2e0717261d34640a93379c52ba4ab33c4f29ea4a |
| OCC28 v2 | 00fbd8098b5e1de5db9ad162782bb52ec5c7c87c | aed6ba8c3089654dd3cab09d0b24f8ff94c3d25a |
