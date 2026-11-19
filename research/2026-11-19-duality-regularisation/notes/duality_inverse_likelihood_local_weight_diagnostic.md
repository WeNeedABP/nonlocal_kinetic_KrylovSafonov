# Exact inverse-likelihood weights and their local first-order limitation

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: exact algebraic diagnostic, not a counterexample to the target
or to an integrated source-correlated comparison. It records the
limitation of a particular proposed local supermartingale argument.

Inputs are the one-sided selected row and its actual law in
`root_one_sided_semiconcave_selector.md`
(`dc05113153b9880f6b186273d927c896046d660e`), with the same-row
source passage in `duality_same_row_semiconcave_source_passage.md`
(`1a8d2f565af07108adc231acdea6e15f523a0f61`). The latter has independent
audit `e7e33c614041335970267ab7a6c159581aebb565`.

## 1. The exact product generator

Work on one fixed preterminal interval and in forecast coordinates.
Let Q be the actual law with even row q, let P be the additive upper
reference with row u, and write

    R_t=dP/dQ on the path filtration,
    r(w)=u/q(w), a(w)=F(receiver)/F(sender).

All ratios are well-defined because F has a positive preterminal
floor and q>=ell>0. The likelihood has jump multiplier r and
continuous compensator drift `-int(u-q)nu`. The finite L1 difference
of the rows makes this formula literal; it is not a formal exchange
of infinite compensators.

For p>0 and theta real, the drift of R^p F^theta, divided by
R^p F^theta at the sender, is

    theta partial_t F/F
      +int q[ r^p a^theta-1-p(r-1)]nu.                 (L1)

For a smooth positive F this follows from the ordinary joint jump
product rule. At fixed mollification one can use it under the same
law, and the source-passage bounds supply the relevant limits whenever
an inequality with a nonnegative retained cost is obtained.

If the actual source is

    (partial_t+L_q)F<=A F-C,

then L1 is at most

    theta A-theta C/F
      +int q[ r^p a^theta-1-theta(a-1)-p(r-1)]nu      (L2)

for theta>=0. For theta<0 the source inequality reverses direction,
so L2 is not an upper bound. Using a negative power of F does not
silently preserve the supersolution estimate.

## 2. What happens exactly at the inverse exponent p=1

At p=1, the q-dependence in the product generator cancels:

    drift_Q(R Phi(F))/R
                      =partial_t Phi(F)+L_u Phi(F).   (L3)

This holds for every smooth scalar Phi, not just a power. It is
the generator form of change of measure. In particular a pointwise
supermartingale bound at the inverse exponent 1 must control the
upper-reference evolution of the chosen observable. The fact that
the actual q-source is small does not by itself remove that task.

For Phi(F)=F^theta and 0<theta<1, L2 at p=1 can also be written as

    theta A-theta C/F
      +int u[a^theta-1-theta(a-1)]nu
      +theta int(u-q)(a-1)nu.                         (L4)

The first integral is nonpositive by concavity. Since u-q is even,
the last integral equals

    (theta/2)int(u-q) delta^2 F/F nu.                 (L5)

The factor one half is essential: the unpaired jump integral and
the half-centered convention are the same generator. For the
one-sided selector, L5 is supported on positive centered curvature.

## 3. A first-order diagnostic for the advertised minimal reserve

Suppose the only source information used is the unrounded Pucci
inequality and a retained lower bound

    (partial_t+P^-)F<=A0 F-C,
    C>=c_R int |delta^2 F|nu.                         (L6)

Consider one paired mark, at a sender F=s>0, with EQUAL receiving
values

    F_+=F_-=s(1+d/2),                 d>0.            (L7)

Thus delta^2 F=s d>0 and the Pucci row on that pair is ell.
Let Phi be increasing and twice differentiable near s, with
Phi'(s)>0. The upper-reference jump contribution minus the transformed
Pucci contribution, in the half-centered normalization, is

    (1/2){u[Phi(F_+)+Phi(F_-)-2Phi(s)]
                                 -ell Phi'(s) s d}
      =(1/2)(u-ell)Phi'(s)s d+O(d^2).                (L8)

The part of the MINIMAL reserve in L6 assigned to this same pair,
with the same half-centered bookkeeping, subtracts a linear term
proportional to c_R Phi'(s)s d. More invariantly, if the advertised
source reserve is expressed as `c int |delta^2 F|nu`, then the net
first-order coefficient in the full symmetric mark integral is

    [(u-ell)/2-c] Phi'(s)s d.                         (L9)

It is positive whenever `c<(u-ell)/2`. If instead the reserve is
written `c int |delta^2 F|nu/2`, the equivalent condition is
`c<u-ell`. These are the same statement under the two normalizations.

Every concavity gain in L8 is quadratic in d at a fixed positive
sender. Therefore no increasing C2 transform can absorb this
first-order term solely through its local concavity when the
available minimal reserve has the strict deficit in L9. The
diagnostic applies equally to `(F^r+B(t))^theta`: at fixed t and
positive F it is an increasing C2 function with a finite derivative.
Its deterministic time derivative is a separate source and does not
change the centered-mark first-order coefficient.

The widened-row source in the current construction advertises a
small structural c_R (for example a lambda/8-type reserve), whereas
u-ell can be of order Lambda. Thus the proposed direct absorption
is not justified by that minimal reserve alone. The diagnostic does
NOT say that the full actual reserve is always minimal or that
an integrated original-contact inequality is impossible.

## 4. Relation to the regularization parameter

For the actual one-sided q, put d=delta^2 F/F>0. Its deviation is

    u-q=(u-ell)d/sqrt(d^2+e^2).

If one starts from the rounded q-source L2 rather than L6, the
coupling term L5 is O(d^2/e) when d<<e. The concave power gain is
also O(d^2), so it can absorb that coupling when e is sufficiently
large in terms of the ellipticity contrast and theta. But the
rounded source already contains the positive rounding error.
Returning to the exact unrounded source restores L8 and the linear
cost. Treating the rounding error as zero while using the quadratic
small-d coupling would count the same improvement twice.

The sublinear source budget in
`root_one_sided_sublinear_source_budget.md`
(`95bb324da3eef74d28c36e868023ae8310b75be7`) legitimately estimates
that rounding error. It may be combined with a different integrated
likelihood argument; L3--L9 only rule out one unsupported local
absorption of the advertised minimal reserve.

## 5. What this leaves open

Possible useful routes include an integrated upper-reference
curvature estimate, a source-weighted comparison retaining the full
contact reserve, or a two-colour observable that ties rejected
jumps directly to the paid original receiving gap. A bound for an
inverse likelihood must retain its change-of-measure orientation.
Forward entropy or a forward Renyi moment alone does not force two
rare reference overlap regions to survive under the selected laws.

No failure of an actual kinetic law, no failure of the target Holder
estimate, and no general impossibility of source-correlated overlap
is claimed here.
