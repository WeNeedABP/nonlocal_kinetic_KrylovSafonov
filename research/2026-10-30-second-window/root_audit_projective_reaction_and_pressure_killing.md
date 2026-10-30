# Root reconstruction of projective reaction and the pressure killing cost

Date: 2026-10-30. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the stated auxiliary scopes.** The source
equation and its transport trace are different obligations; neither
of these notes closes the latter.

Frozen sources read in full:

- `geometry_projective_matrix_positive_reaction.md` (PMR), Git blob
  `4dcef68acd1b0451c632e298d8b8a335a5ebec52`.
- `geometry_bounded_pressure_flux_and_killing_obstruction.md` (BPF),
  Git blob `a11d73b2e1dd69e97ed5957f9727dbfa43687866`.

## 1. Bounded projective observables retain hyperplane detection

For g(v)=(c0+c_v.v)/(1+|v|^2), set R=sqrt(1+|v|^2), A=g(v),
b=v/R, B=c_v/R, D=B-2Ab. Substitution of w=Rz gives exactly

    g(v+Rz)-g(v)=(D.z-A|z|^2)/(1+2b.z+|z|^2).

On the fixed small z ball the denominator is bounded above and below.
Using its upper bound AFTER squaring, and then the lower stable bound,
leaves a radial integral. The odd cross term vanishes in this radial
LOWER estimate; it is not incorrectly asserted to vanish against the
original angularly varying row. The linear and quadratic terms give
Gamma g>=c R^-sigma(|D|^2+A^2).

Inverting the displayed linear definitions gives
c_v=RD+2Av and c0=A(1-|v|^2)-RD.v. Thus
|c|^2<=C R^4(|D|^2+A^2), proving the full-rank lower bound. Centered
small jumps bound Lg by C R^-sigma(|A|+|D|). Large-jump Cauchy--Schwarz
uses a tail mass at most C R^-sigma. Combining these two bounds gives
|Lg|^2<=C R^-sigma Gamma g.

The exact identity Lg^2=2g Lg+Gamma g then proves

    Lg^2+C R^-sigma g^2>=c R^-sigma-4 |c|^2.

Since R>=1, the fixed bounded loss Cg^2 suffices. All constants are
uniform in c, so this is a Loewner matrix inequality. The test Q,
its transport flux v_i Q, and LQ are bounded. The actual weak moment
equation therefore needs no unstated velocity moment. Its weight
R^-sigma-4 is strictly positive, so its base measure is equivalent to
the original base measure, without an asserted uniform density ratio.

A nonzero kernel vector gives an affine hyperplane relation exactly;
its velocity component cannot vanish for a nonzero positive conditional
measure. This makes the observable useful for PSH. Restricting the
distributional divergence equation to that singular carrier, however,
would still be invalid. A fixed-scale positive reaction is compatible
with transport immediately removing the injected direction.

## 2. Bounded conditional support pays the third pressure flux

With W=V-u, |W|<=2B and E[YY^T]=I for Y=Sigma^-1/2 W. Therefore
T_k=E[YY^T W_k] has operator norm at most 2B, by testing every quadratic
form. This is a matrix estimate, so it does not lose a factor involving
the inverse smallest eigenvalue of Sigma.

Differentiating (H/p)Sigma^-1 gives exactly the two contractions in
BPF1. The positive completed-square heat form Q_k controls
a ell_k-(a/2)tr B_k by C sqrt(a Q_k) and B_k by sqrt(2Q_k/a).
Multiplying by kappa=a/2 restores sqrt(a) in both terms. Young's
inequality gives eta H sum Q_k+C_d a B^2 eta^-1 H, with a=q-1.
The zeroth-order coefficient is proportional to a, not to 1/a.

The resulting heat characteristic has increasing epsilon. Integration
over 0<epsilon<E therefore leaves the unknown zero-heat value with the
adverse sign on the right. The pointwise flux estimate does not pay
that boundary or establish a bounded-support conservative stable law.

## 3. The death moment must be evaluated at the exit velocity

For killed jumps, the original raw-moment production is reduced by
the EXIT distribution. Differentiation of Sigma=P/p-u tensor u then
gives the extra covariance term
-D2c/p+(D0/p)Sigma. Logarithmic differentiation of
H=p^q(det Sigma)^(-kappa) gives

    R_kill=(H/p)[kappa tr(Sigma^-1 D2c)-(q+kappa d)D0].

The sign is not a favorable mass-loss sign. Using a departure-velocity
death moment instead would give the wrong equation.

The fixed constant-coefficient example checks directly. With mass e
at v1=2-delta, all exits are positive jumps delta<w<1; the atom at
zero has no exit jumps. Initially Sigma=e(1-e)v1^2 and
D2c>= (1-e)Sigma Q_delta. Substitution yields the coefficient
kappa-e(q+2kappa) in dimension one. Choosing e=delta^(sigma/2)
makes the negative original quadratic-production term of order
delta^-sigma/2 and the positive killing reaction of order delta^-sigma.
The initial right derivative exists for each fixed delta because both
atoms are strictly interior and the outgoing tails there have finite
rate. Spatial homogeneity makes every spatial flux derivative and
spatial heat derivative zero.

Thus hard velocity killing really fails to preserve the proposed
conservative pressure inequality, even at fixed small-jump ellipticity.
The example has truncated tails and is expressly a killed-law diagnostic,
not an admissible counterexample to the original Holder target.
