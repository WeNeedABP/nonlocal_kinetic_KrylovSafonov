# Adversarial audit of sparse-band compactness and its fixed-exponent closure

Date: 2026-10-28. Auditor: /root/counterexample_probe.
Disposition: **NO_GAP_FOUND in the frozen SAH/SBA proper-class theorem.**
The annular proof was first reconstructed conditional on SBA; section
SAA7 below records the subsequently completed fresh SBA reconstruction.

Frozen main source:
`entropy_approximation_sparse_annulus_holder.md`,
blob `ffc05970d289e5b31921cdf3bcaadf612a8c3885` (the core first checked
at `7ce97d82bbe88fd9c0b5e9c029d2bf0dc4744858`).
Restricted interface: `sparse_annulus_restricted_tva.md`,
blob `22b7bc61cd4a731a5086e0ad3d592c95e65228fe`.
Read in full: the main source and STF,
`same_time_sharp_failure_profiles_20261027a.md`,
blob `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`.
Also checked the exact one-band specialization of the established EDH
statement and its class-preservation interfaces. The auditor had
independently examined the annular geometry and the class-loss danger
in the older unrestricted CSO route before receiving the final SAH
write-up; this is a separate reconstruction, not a blinded derivation.

## SAA1. The class and its quantifiers

The extra hypothesis is global in the BASE variables: one constant a0
and one set of logarithmic radial intervals [ell,ell+W] are fixed for
each kernel. Rough state dependence is unrestricted only inside their
union. Baselines may vary between members of the class but lie in the
compact interval [lambda,Lambda]. This is materially narrower than
allowing the band locations or the baseline to depend on the base.

The corrected fixed-exponent contradiction is logically exact. Obtain
one uniform one-band Euclidean exponent gamma from EDH, fix
0<alpha<min(1,sigma,gamma), and suppose the weighted SAME-TIME alpha
seminorm is unbounded for every finite gap L. Then, for each L_n->infinity,
one can choose a normalized input with that seminorm at least n. This
is enough for the fixed-alpha STF blowup. Conversely a bounded such
seminorm for some finite L gives a positive full Euclidean exponent by
STF2. No varying-alpha compactness or an unjustified interchange of
"there exists an exponent" with "for every gap" is used.

## SAA2. Annular escape cannot leave a hidden second band

In logarithmic radius, separation L_n->infinity and fixed width W
give precisely two subsequential possibilities. Either the distance
of the union from zero goes to infinity, so every compact log interval
is eventually empty; or one interval meets a fixed compact interval.
Its left endpoint is bounded, hence converges along a subsequence.
Every other left endpoint differs by at least L_n, so those intervals
escape all compact log intervals. Fixed W then leaves exactly one
finite interval, with finite endpoints. A surviving band cannot have
inner radius zero or outer radius infinity.

Exponentiation gives almost-everywhere indicator convergence away
from w=0 and L1 convergence on each compact increment annulus. The
only exceptional radii are boundary spheres, which carry no stable
increment measure. Empty support and bands escaping either toward
zero or infinity are covered. Infinite band families cause no local
accumulation because of the separation.

Every STF kinetic dilation only translates all logarithmic endpoints
by the SAME number. Galilean shifts change the base but not velocity
increments; amplitude normalization and sign changes do not move
the support. Thus the geometric conclusion survives the actual
failure scales, not just a prescribed external normalization.

## SAA3. The restricted operators survive the failure blowup

For each original equation, the exact kernel lies in the restricted
interval [lambda,Lambda] on S_n and equals a0_n off S_n. Therefore
its equation directly implies the corresponding restricted extremal
sandwich. This information must be carried through STF's proof;
merely invoking an already-realized unrestricted Pucci profile would
discard it. SAH carries the support masks explicitly and does not use
that invalid shortcut.

At a patched contact, the small-increment contribution is bounded by
C epsilon^(2-sigma) using the smooth test's uniform Hessian, regardless
of the masks. On a fixed annulus, receiving values converge locally
uniformly, a0_n converges, and the indicators converge almost everywhere;
dominated convergence therefore applies to BOTH restricted extrema.
The intermediate large tail is C M^(alpha-sigma), while the far tail
from the original bounded receiving strip is exactly the vanishing
STF error C(A_n^osc)^(-1)R_n^(-sigma). Since alpha<sigma, the ordered
limits n->infinity, epsilon->0, M->infinity give the claimed one-band
or free viscosity sandwich.

The essential-source convention is not strengthened to pointwise
values. STF2/STF4 explicitly first bound the exterior tail and pass
the remaining continuous inner-test inequality from almost every base
to a contact. Retaining a fixed radial mask changes none of that
continuity argument. No occupation law or hypothetical density is
needed in this deterministic passage.

## SAA4. The one-band reference estimate is uniform in its radius

For k=a0+b with b supported in one band [r,exp(W)r],

    int |b|^2 min(1,|w|^sigma)|w|^(-d-sigma)dw
       <=(Lambda-lambda)^2 |S^(d-1)| W.

This bound holds even when the band is partly or wholly above radius
one, because min(1,|w|^sigma)<=|w|^sigma. The scalar factor a0 has
uniformly bounded Hilbert product. EDH consequently supplies one
uniform exponent and constant over ALL band radii and admissible
rough multipliers in that band. There is no hidden dependence on the
eventual blowup radius or on the number of bands in the original input.

Using this CLASSICAL estimate for the continuous viscosity limit is
exactly the role of SBA. An unrestricted realizing selector or a
cutoff that introduces new rough increments outside the designated
band would not meet this premise. The explicit constrained baseline
and selectors in SBA are therefore a load-bearing separate interface.

## SAA5. The Liouville step pays the unbounded receiving values

STF supplies global ancient growth of order alpha. On a radius-R
backward kinetic box, clip at levels of size C R^alpha, choosing the
constant so that clipping is absent on the equation neighborhood
and a fixed multiple of its receiving velocity ball. The far-value
change is bounded by C R^(alpha-sigma), by direct integration of
|w|^alpha against the stable tail. This applies to either restricted
extremum since its total multiplier remains bounded by Lambda.

After coordinate dilation, the bounded solution norm is O(R^alpha)
and the scaled source norm is also O(R^alpha). The new band is S/R,
so the EDH/SBA constants remain uniform. At a fixed negative time,
two fixed phase points lie inside the late open time portion of the
large backward box for all sufficiently large R. Their scaled
Euclidean separation is at most C/R. Hence the difference is bounded
by C R^(alpha-gamma), which tends to zero.

The bounded-source clipping error need not itself vanish as R grows
after scaling; its growth has already been paid in the estimate.
At each fixed R, SBA approximation errors are sent to zero first.
Constancy at every t<0 and continuity at the top cap contradict the
same-time normalized gap at t=0. This avoids any unsupported sharp
temporal seminorm or endpoint regularity theorem.

## SAA6. What has and has not been certified

The annular geometry, fixed-alpha quantifiers, support-preserving
viscosity stability, and Liouville closure have no material gap in
the frozen text. The unrestricted CSO/TVA realization is not a
substitute for the restricted interface checked next; its selectors
would generally lose the sparse support class.

The conclusion is a new proper coefficient class with a sufficiently
large EXISTING logarithmic gap. It gives no numerical threshold and
does not cover arbitrary base-dependent bands or dense full-amplitude
increment complexity. The original unrestricted target remains open.

## SAA7. Completed fresh reconstruction of the restricted approximation

Read the entire frozen SBA1--7, and independently reread all of TVA1--7
and JSR1--5. Every replacement required by the restricted band was
checked against those actual proofs, rather than inferred from an
unrestricted approximation statement.

The restricted concave integrand is linear off E. Its Jensen defect
is therefore ZERO there and is exactly the old positive-part defect
times (Lambda-lambda)1_E on E. The three-scale JSR residual estimate
thus remains valid without enlargement. The one-sided envelope group
translations preserve increments, and reflection preserves the even
annulus. The semiconcave a.e. interface is also valid: the finite-band
difference from a0 times the full stable operator is a bounded
continuous receiving-value term on every compact base set. It can
therefore be placed on the source side in the inherited local
integrability/a.e. argument.

SBA's baseline c_E=lambda on E and a0 outside E preserves the exact
off-band coefficient. Since E has finite Levy mass, the smooth
nonlinear remainder needs no additional small-jump cutoff. Its
approximation error is at most (Lambda-lambda)eta nu(E), and the
same affine time corrections pay it before solving the barrier
equation. The exact realizing multiplier

    c_E+(Lambda-lambda)1_E
       [theta beta(delta/eta)+(1-theta)beta(-delta/eta)]

has values in the original ellipticity interval and equals a0 off E;
at most one beta term is nonzero. No support or source error is hidden
in that realization.

For the classical existence step, c_E is an even, translation-invariant
Levy density. Its moving-coordinate evolution is a positive probability
convolution with symbol exp[-int psi_cE(eta-r xi)dr]. This has every
property used by TVA5: derivative commutation, contraction on BUC^k,
and strong continuity from stochastic continuity of the increments.
The original homogeneous stable symbol was not needed for any further
part of that Picard/comparison argument. The finite E nonlinear part
has a finite Lipschitz constant after the temporary cap. Receiving
monotonicity plus a finite central Lipschitz payment gives comparison,
so the barriers trap the solution and the cap is inactive.

Differentiating the convolution equation places derivatives on the
barriers/functions, never on the increment indicator c_E. Its compact
receiver tail is bounded by C_k(1+|v|)^(-d-sigma), and the finite-E
nonlinearity vanishes at sufficiently large velocities. The bounded
jet induction and moving-coordinate time-continuity argument of TVA5
therefore apply as written. The equation is classical on the required
compact cylinder, where the correcting sources vanish and |h|<=H
EXACTLY. This proves the stated uniform bounded viscosity-to-classical
transfer within the one-band class.

SBA5's EDH parameter bound is uniform in radius. SBA6's same-time
Liouville uses alpha<gamma, without an unnecessary alpha<sigma*gamma
restriction. Once phase constancy is known, the remaining scalar
viscosity equation is c'=0, so the profile is fully constant. There is
no unproved forward extension across the terminal time.

Finally checked the two additions in final SAH. The fixed-order source
interface first truncates at a LARGE receiving radius inside the
classical region and only then patches a small touching ball; that
order avoids discarding a nonvanishing fixed-order tail. The class-
separation example uses Rademachers of NON-TIME x_1 and applies the
Bessel argument at almost every fixed physical time, allowing the
full time dependence c(t,w) of EDH. Jensen makes the residual band
averages square-summable, while Hilbert Bessel makes their factor
correlations tend to zero, contradicting the fixed nonzero Rademacher
coefficient. Strict lambda<Lambda and the amplitude margin are stated.
This proves only separation of coefficient classes, not irregularity.
