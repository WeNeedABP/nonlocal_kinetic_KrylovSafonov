# Independent audit: time-integrated receiver Brownian overlap

Date: 2026-11-06. Auditor: `/root/native_overlap`.

**Verdict: NO_GAP_FOUND in the stated deterministic time/center proper class.**
This is a written mathematical reconstruction, not formal verification. It
does not establish the unrestricted target or allow spatial feedback in the
profile.

## 1. Frozen evidence and scope

Audited source:

- `../notes/root_brownian_overlap_time_integrated_receiver_seed.md` (BTA),
  blob `92da52c52ae7b3ea5532c520866ffebca2b8a1c7`.
- Its load-bearing input
  `../notes/root_multidimensional_brownian_monotone_overlap.md` (BCO),
  blob `3a7e91271b5c92a6f9431ec11296ea02eb455242`, and the matching audit
  `kjn_audit_multidimensional_brownian_monotone_overlap.md`,
  blob `b3823ad981e8015fcc288b9f15d5638fb0b01ec2`.

The complete BTA and BCO proofs and the BCO audit were read. The BTA blob
was rechecked at the observed time `2026-11-06 00:01:52 UTC`. The claim is
uniform positive overlap of the endpoint laws

    x + int_0^T g(t,c+W_t)dt,

where `g` is a quadratic proximal selector of deterministic, jointly Borel,
nonnegative velocity profiles, with a common finite **time integral** of
their receiver L1 norm. The dimension is arbitrary. The physical position
is not an argument of the selector. Additional singular endpoint mass is
permitted.

## 2. Positive convex Monge--Ampere increment

The crucial increment statement BTA3 is valid as a statement about measures,
not merely total masses. Smoothing two convex functions with the same
positive mollifier produces positive semidefinite Hessians. Determinant
monotonicity under addition of a positive semidefinite matrix gives the
measure inequality after local uniform convergence and weak continuity of
Alexandrov measures.

The mass-at-infinity argument was reconstructed separately. If `F` is
globally L-Lipschitz, `K_F=closure(dom F*)` is compact in `B_L`. Every
subgradient lies in this set. For every interior dual point `p`, boundedness
of `F*` on a smaller ball around `p` gives

    F(x)-p dot x >= r|x|-C.

The right side is coercive, so a minimizing point realizes `p` as a
subgradient. A convex boundary has zero ambient volume; if `K_F` has lower
dimension, all relevant volumes are zero. Consequently

    MA_F(R^d)=|K_F|.

Recession functions are support functions of these closed dual domains.
Their additivity therefore gives `K_(F+H)=K_F+K_H`, including the case when
the unclosed conjugate domains do not have a convenient sum formula. If
`H` is eta-Lipschitz, `K_H subset B_eta`, and the parallel-body bound gives

    |K_F+B_eta|-|K_F| <= C_d eta(L+eta)^(d-1).

This also covers lower-dimensional `K_F`. The argument never needs
`0 in K_H`: positivity of the measure increment was proved independently.
Thus BTA3 correctly gives a positive total-variation error bound for each
omitted convex time piece.

## 3. L2 time envelope and the full parameter map

For a deterministic envelope `G` with `int G^2<=L_2^2`, the omitted times
`{G>N}` contribute a convex potential with Lipschitz constant

    eta_N=int_(G>N)G <= L_2^2/N.

The linear term `x dot z` is retained exactly once. BCO applies to each
partial potential with bound `N`; its Brownian Sobolev estimate is uniform
in the splitting parameter `a`, so choosing a small `a` later is harmless.
The continuous partial gradients form a uniformly Cauchy sequence because
their differences are bounded by the omitted integral of `G`. Their limit
is the gradient of the full convex potential, which is therefore C1. The
conditional endpoint identity holds for almost every Gaussian parameter by
Fubini and the integrable envelope.

The full absolute-continuity step is stronger than an arbitrary weak-limit
argument. Adding convex time pieces makes the partial Alexandrov measures
increase. Their increasing measure limit agrees, by weak continuity, with
the full Alexandrov measure. An increasing limit of measures absolutely
continuous with respect to Lebesgue measure is absolutely continuous.
This justifies BTA7. In particular the continuous full gradient maps null
sets to null sets, since its image-volume measure is precisely its
Alexandrov measure.

Applying the global increment estimate with
`L_0=X+sqrt(T)L_2` gives the pathwise, deterministic decomposition

    f=f_N+r_N,  r_N>=0,
    int r_N <= C_d eta_N(L_0+eta_N)^(d-1).

The BCO estimate at exponent `2d` implies the displayed L2 bound for
`f_N`. One may justify the intermediate inequality using the Sobolev area
formula: the gradient's image-volume density is bounded by
`det DA_N <= ||DA_N||^d`. Equality of these densities is not needed for
BTA9. The scalar case is included.

## 4. Density transfer without injectivity

The constants in the bad-image argument were checked. With
`epsilon_N<=|B_J|/32`, `L_N=8 B_N`, and
`K_*=64 L_N/|B_J|`, the good residual event has probability at least
`3/4-1/8=5/8`. The nonnegative decomposition implies

    int_(f>K_*) f <= (4/K_*)int f_N^2 + 2 int r_N
                   <= |B_J|/8.

The image of this bad input set has this same Alexandrov mass. The Lusin
N property removes any null set on which the chosen density representative
or endpoint identity is exceptional.

If `D` lies in the remaining target image and `E` consists of its preimages
inside the parameter ball with `f<=K_*`, then

    |D|=|A(E)|=int_E f <= K_* |E|.

The Gaussian density on the parameter ball is at least `m_*`, giving a
conditional lower measure bound `(m_*/K_*)|D|`. No injectivity is required.
Analytic images or the Lebesgue completion supply the stated measurable
interpretation. Averaging the two separate good events and subtracting
their bad-image volumes yields the claimed common mass

    m_* |B_J|/(4K_*) > 0.

Possible additional singular components do not affect this conclusion.

## 5. Coverage from the integrated receiver seed

The central receiver competitor gives

    |g(t,c)| <= 2|c|+1+sqrt(K_0(t)/b).

The stronger directional estimate used on bad times is also correct. For
`c=q+hZ_*e`, `|q|<=Q`, `h>=0`, the elementary inequality

    c dot e - |c| >= -2Q

gives `g dot e>=-H(t)`, where `H` is independent of `Z_*`. This avoids a
circular dependence between the receiver threshold and the steering
radius. It holds for every active velocity and hence all subgradients of
the convex proximal potential.

The choices of `epsilon`, `a=epsilon/2`, and `K_bar` give a bad-time set of
measure at most `epsilon` and total adverse directional contribution at
most `TV/4`. On the other times, each directional receiver ball has a
finite competitor with a uniform height cap. BCO's deterministic proximal
comparison therefore supplies one finite `Z_*` for which every active
velocity has outward component at least `V`.

The time-dependent envelope `G` in BTA16 has the claimed L2 bound. The
infimal-convolution extension BTA17 is finite and convex: a central
competitor supplies an affine lower bound with slope of norm at most one,
while `G>1`. The supporting-plane proof gives agreement throughout the
required ball. The infimum can be taken over a countable dense set because
the original finite convex potential is continuous, giving joint Borel
measurability. On the selected residual event all centers used in the
parameter ball lie strictly inside this agreement region.

The continuous full potential then has boundary outward derivative at
least

    -X+V(T-epsilon)-int_bad H >= -X+TV/2 = J.

The integrable envelope justifies the integrated directional inequality.
Minimizing `Psi_R(z)-y dot z` over the closed parameter ball gives an
interior minimizer for `|y|<J`, proving image coverage. Finally
`sup|R|<=2sup|W|` and the stated Doob bound give the required probability
at least `3/4`.

The original and extended selector laws agree on the Gaussian submeasure
used in the lower bound. Ties are harmless: the convex potential is
differentiable for almost every center at almost every time, and ordinary
Brownian center marginals are absolutely continuous for positive times.

## 6. External statement checks and conclusion

On 6 November the auditor opened the author-hosted
[De Philippis--Figalli survey](https://people.math.ethz.ch/~afigalli/lecture-notes-pdf/The-Monge-Ampere-equation-and-its-link-to-optimal-transportation.pdf),
Section 2.1, equation (2.2) and Proposition 2.4, and checked the
subgradient-image definition and local-uniform-convergence/weak-measure
continuity statement. The primary article of
[Colesanti--Ludwig--Mussnig](https://pmc.ncbi.nlm.nih.gov/articles/PMC9276625/),
Theorems 4.2--4.3 and its introductory Steiner formula, supplies the
smooth density, continuity, and positive mixed-measure framework. The
quantitative global increment estimate was reconstructed above rather
than imported as a stronger uncited theorem.

**Supported conclusion:** BTA removes pointwise-in-time receiver control as
an extra premise in the deterministic time/center proper class, in every
dimension, while retaining a uniform positive common endpoint component.

**Unresolved target obligation:** when the original profile is evaluated
at its evolving physical position, the Gaussian residual changes that
profile. The deterministic time-kernel conditioning in BCO is then absent.
Neither this audit nor BTA controls that feedback through the original
kinetic source inequality. No claim of native contact overlap is made.
