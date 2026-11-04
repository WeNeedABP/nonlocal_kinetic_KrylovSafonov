# Actual finite-factor approximation by redistributing velocity marks

Date: 2026-11-04. Author: `/root/defect`, following `/root`'s proposed
actual mark-redistribution coupling.
Status: complete auxiliary construction; independent audit requested.
Abbreviation: MRA. The approximation has a genuine actual compensator
and keeps the stable interval unchanged. It pays smooth-terminal and
Gaussian-observed fidelity transfers. Its factor complexity grows as
the path error decreases; it does not resolve the exact target.

## MRA1. Existing actual law and independent causal marking

Fix `0<sigma<2`, d>=1 and `0<lambda<=Lambda`. Let `(I,X,V)` be an
EXISTING conservative actual law on `[0,T]`, T>0, with its initial tag
retained, `X'=V`, no continuous velocity martingale, zero symmetric-
truncation drift, and predictable even jump compensator

\[
                  k_t(\omega,w)\nu(dw)dt,
 \qquad\nu(dw)=|w|^{-d-\sigma}dw,\qquad\lambda\le k_t\le\Lambda.
                                                        \tag{MRA1}
\]

The row may depend on the full original history. No state-only
coefficient, pathwise uniqueness, or dependence on an initial density
is required. Keep this original law and construct a SECOND path on a
causally enlarged probability space. The original path itself is not
changed.

Choose `0<r<1<R` and partition the annulus `r<|w|<=R` into finitely
many paired signed cells `E_j^+`, `E_j^-=-E_j^+`. Boundaries can be
assigned measurably and have nu measure zero. Each signed cell has
positive finite measure and diameter at most m_j; the two signs have
the same diameter and nu mass. Put `E_j=E_j^+ union E_j^-`.

At an original annular jump with mark `w in E_j^epsilon`, draw a new
mark w' independently from

\[
                   \nu(dw')1_{E_j^\epsilon}(w')/
                                      \nu(E_j^\epsilon).
                                                        \tag{MRA2}
\]

The additional mark is revealed at that jump time. Future marks are
not initially revealed. Standard independent marking of this finite
activity point measure gives the joint predictable compensator

\[
 k_t(\omega,w)\nu(dw)dt\,
        \frac{1_{E_j^\epsilon}(w')\nu(dw')}{\nu(E_j^\epsilon)}
                  \quad(w\in E_j^\epsilon).            \tag{MRA3}
\]

This causal enlargement preserves the original characteristics. Also
add independent constant-row stable noise on `|w|<=r` and independent
constant-row compound Poisson noise on `|w|>R`, both with a fixed
`a_0 in [lambda,Lambda]`. Their natural pasts, not their full futures,
are included in the enlarged filtration.

## MRA2. The new law and its exact finite-factor compensator

Define V^fin from the SAME V_0 using:

- the independent constant-row small noise on `|w|<=r`;
- the redistributed marks w' at the actual original annular times;
- the independent constant-row tail noise on `|w|>R`.

Set `X_t^fin=X_0+integral_0^t V_s^fin ds`, and retain the same I.
Integrating the first mark in MRA3 gives the annular cell coefficient

\[
 \bar k_j(t,\omega)=\frac1{\nu(E_j^+)}
                 \int_{E_j^+}k_t(\omega,w)\nu(dw).
                                                        \tag{MRA4}
\]

Evenness of k shows that the negative-cell average is exactly the
same number. Thus the SECOND actual path has predictable multiplier

\[
 k_t^{\rm fin}(\omega,w)=
 \begin{cases}
    \bar k_j(t,\omega),&w\in E_j,\\
    a_0,&|w|\le r\text{ or }|w|>R.
 \end{cases}                                           \tag{MRA5}
\]

It is even and lies in the ORIGINAL interval `[lambda,Lambda]`.
The cell averages retain original hidden history; they are not
evaluated by pretending the new path equals the old one. This is an
allowed actual predictable coefficient and is exactly the compensator
of the constructed new path in the joint filtration.

Every annular first moment vanishes after pairing the signs. Therefore
V^fin has zero symmetric-truncation drift; changing the truncation
radius across one introduces no annular drift. Both small and tail
noise have the same property. There is no continuous velocity
martingale part, and the kinetic transport identity holds by definition.
Conservativity follows from the stable upper characteristics, or
directly from this finite-annulus plus Levy-noise construction.

If J is the number of paired cells, MRA5 has a bounded Hilbert
factorization. For `D=max(a_0-lambda,Lambda-a_0)>0`, set

\[
 \beta_j=(\bar k_j-a_0)/D,\quad
 B_t=(\sqrt{a_0},\sqrt D\,\beta_1,\ldots,\sqrt D\,\beta_J),
\]

\[
 C(w)=(\sqrt{a_0},\sqrt D\,1_{E_1}(w),\ldots,
                                      \sqrt D\,1_{E_J}(w)).
                                                        \tag{MRA6}
\]

Then `k^fin=<B_t,C(w)>`, and

\[
 \|B_t\|\le\sqrt{a_0+DJ},\quad
 \|C(w)\|\le\sqrt{a_0+D},\quad
 R_H\le\sqrt{(a_0+DJ)(a_0+D)}\le C_{\lambda,\Lambda}\sqrt{1+J}.
                                                        \tag{MRA7}
\]

If D=0 the whole kernel is already constant. MRA7 is the inherited
disjoint-cell factor bound HFA3; the new item is that this factor now
belongs to a constructed ACTUAL law, rather than to a formal response
approximation on the original law.

## MRA3. The annular displacement is a zero-drift martingale

At each original annular jump the difference between the two paths'
marks is `w'-w`. It has size at most m_j within its signed cell.
Its conditional mean need not be zero inside ONE signed cell. The
total paired mean is zero: MRA3 is invariant under
`(w,w')->(-w,-w')` at every actual pre-jump history. Thus the raw sum
of these finite annular differences is a square-integrable martingale,
with quadratic-variation expectation at most

\[
 C\Lambda T\sum_j m_j^2\nu(E_j).
                                                        \tag{MRA8}
\]

The difference between the independent new small martingale and the
old small martingale has bracket expectation at most
`C Lambda T r^(2-sigma)`. Independence is enough to remove their
cross bracket; the same upper bound also follows from the sum-of-
squares inequality. Define the complete small-plus-annular difference
martingale M and put

\[
             e^2=r^{2-\sigma}+\sum_jm_j^2\nu(E_j).
                                                        \tag{MRA9}
\]

Doob's inequality gives

\[
                         E\sup_{t\le T}|M_t|^2\le C\Lambda T e^2.
                                                        \tag{MRA10}
\]

Let A_R be the event that neither the original path nor the new
independent tail has a jump with size exceeding R by time T. The
compensator and union bound imply

\[
                         P(A_R^c)\le C\Lambda T R^{-\sigma}.
                                                        \tag{MRA11}
\]

No tail first moment is needed. On A_R,

\[
 V_t^{\rm fin}-V_t=M_t,\qquad
 X_t^{\rm fin}-X_t=\int_0^tM_sds.
                                                        \tag{MRA12}
\]

The martingale estimate MRA10 is UNCONDITIONAL. Using it on A_R only
decreases its nonnegative expectation; no unjustified conditioning of
its compensator on the no-tail event is made.

For

\[
 D_T=\sup_{t\le T}|V_t^{\rm fin}-V_t|
                  +T^{-1}\sup_{t\le T}|X_t^{\rm fin}-X_t|,
\]

the resulting bounds are

\[
 P(D_T>\eta)\le C\Lambda T
                         [R^{-\sigma}+e^2/\eta^2],
                                                        \tag{MRA13}
\]

\[
 E\min(1,D_T)\le C\Lambda T R^{-\sigma}
                                       +C\sqrt{\Lambda T}\,e.
                                                        \tag{MRA14}
\]

In particular, uniform signed-cell mesh m gives
`e^2<=C[r^(2-sigma)+m^2r^(-sigma)]`. This proves actual path
approximation without any regularity of the original feedback.

## MRA4. Smooth terminal and Gaussian-observed fidelity are paid

For any common `F:R^d->[0,1]` with Lipschitz constant L, and any fixed
terminal time tau<=T, MRA10--12 imply

\[
 \boxed{\quad
 E|F(X_\tau^{\rm fin})-I|
   \le E|F(X_\tau)-I|
          +C\Lambda T R^{-\sigma}
          +C L\sqrt\Lambda T^{3/2}e.
 \quad}                                                 \tag{MRA15}
\]

The same bound holds for the difference of the two terminal
expectations of any bounded L-Lipschitz scalar test. For CTE/FBC's
fixed terminal F, `L<=C/ell_0`; MRA15 therefore pays the population
change quantitatively and uniformly in the sharp-family index n.
One first fixes ell_0 and then chooses this row approximation finely
enough for the desired smooth-terminal error.

Likewise, add the SAME independent Gaussian observation to the two
coupled tagged states, with spatial width a_x and velocity width a_v.
The usual translation bound for Gaussian total variation gives

\[
 \operatorname{TV}\big(
    \operatorname{Law}(I,X_\tau^{\rm fin}+a_xG_x,
                          V_\tau^{\rm fin}+a_vG_v),
    \operatorname{Law}(I,X_\tau+a_xG_x,V_\tau+a_vG_v)\big)
 \le C\Lambda T R^{-\sigma}
       +C\sqrt{\Lambda T}\,e\,(T/a_x+1/a_v).
                                                        \tag{MRA16}
\]

For a spatial-only observation omit the a_v term. The binary risk
perspective H is Lipschitz in the tagged density sum norm, so the
corresponding Bayes-risk change is bounded by the same right side,
up to the harmless total-variation convention factor. No rough field
is evaluated at the new state to obtain this observed-risk assertion.

## MRA5. An efficient dyadic allocation gives a polynomial rank tradeoff

Here is a concrete bound sharper than using one Euclidean mesh on
the whole annulus. Let `0<kappa<kappa_0`, with T and the structural
parameters fixed, and choose

\[
 r=\kappa^{2/(2-\sigma)},\qquad R=\kappa^{-1/\sigma},
 \qquad a=\frac{d+\sigma}{d+2},\quad
 \zeta=\frac{d(2-\sigma)}{d+2}>0.
                                                        \tag{MRA17}
\]

Divide the annulus into dyadic shells of radius rho, and in each shell
use paired cells of diameter at most

\[
               m(\rho)=c_d\kappa R^{-\zeta/2}\rho^a.
                                                        \tag{MRA18}
\]

The ratio `m(r)/r` is at most
`c_d kappa^(d/(d+2)) R^(-zeta/2)`, and m(rho)/rho decreases with rho.
Thus a sufficiently small fixed c_d ensures that every mesh is finer
than its shell radius. Intersect a symmetric Cartesian grid with the
shell and pair reflected cells. This gives at most
`C_d(rho/m(rho))^d` paired cells on that shell, with the stated diameter
after a fixed dimensional adjustment. Zero-measure intersections are
discarded.

The dyadic geometric sums satisfy

\[
 \sum_{\rm shells}m(\rho)^2\rho^{-\sigma}
 \le C\kappa^2R^{-\zeta}\sum_{\rm shells}\rho^\zeta
 \le C\kappa^2,
                                                        \tag{MRA19}
\]

because `2a-sigma=zeta`. The small-jump contribution also equals
`r^(2-sigma)=kappa^2`, while `R^(-sigma)=kappa`. Consequently

\[
                         E\min(1,D_T)\le C_T\kappa.
                                                        \tag{MRA20}
\]

For the number J of paired cells, since `d(1-a)=zeta`,

\[
 \begin{aligned}
 J&\le C\kappa^{-d}R^{d\zeta/2}
                         \sum_{\rm shells}\rho^\zeta\\
  &\le C\kappa^{-d}R^{(d+2)\zeta/2}
   = C\kappa^{-d}R^{d(2-\sigma)/2}
   \le C\kappa^{-d(\sigma+2)/(2\sigma)}.
 \end{aligned}                                         \tag{MRA21}
\]

The geometric-sum constant may deteriorate as sigma approaches two;
sigma is fixed here. There is no extra logarithmic count factor.
Combining MRA7 and MRA21 gives the explicit constructive factor bound

\[
                       R_H\le
                       C\kappa^{-d(\sigma+2)/(4\sigma)}.
                                                        \tag{MRA22}
\]

With these parameters, MRA15 has error at most
`C_T(1+L)kappa`, and MRA16 has error at most
`C_T(1+T/a_x+1/a_v)kappa`. These are approximation upper bounds;
MRA21--22 are not lower bounds for the minimal factorization of a
particular original kernel.

## MRA6. State averaging and the existing PEA theorem

The new actual coefficient factors B_t in MRA6 remain predictable in
the JOINT filtration. For its one-time forward equation, define the
bounded conditional vector

\[
          \bar B(t,z)=E[B_t\mid Z_t^{\rm fin}=z]
                                                        \tag{MRA23}
\]

using a joint Radon--Nikodym version with respect to
`dt Law(Z_t^fin)`. Its norm is at most the same B bound in MRA7, and
`<bar B(t,z),C(w)>` remains in `[lambda,Lambda]`. Averaging the actual
smooth-test identity gives the finite-factor weak forward equation.

This is enough for the already proved HFA/PEA occupation argument:
its smoothed coefficient vector is the convolution of the vector
measure `E[B_t delta_(Z_t^fin)]`, and its physical equation is precisely
that forward identity. All the posterior norm and ellipticity bounds
in PEA2--6 hold unchanged. Hence the finite-factor actual occupation
has the stated PEA L^(1+delta_H) bound, with delta_H and its constant
allowed to depend on R_H in MRA7. No new entropy theorem is asserted.

This averaging does NOT identify the full path compensator with a
state-only coefficient or create a common Markov process. In
particular, unless the new tag is known to be readable from the new
state, the separately tagged forward rows need not equal the uncolored
average in MRA23. The smooth/noisy fidelity in MRA15--16 does not
silently assert such exact readability.

## MRA7. Why the normalized full-profile transfer is still not uniform

For a clipped sharp common field c_alpha with same-time modulus

\[
 |c_\alpha(t,x,v)-c_\alpha(t,x',v')|
        \le(|v-v'|+|x-x'|^{1/(1+\sigma)})^\alpha,
                                                        \tag{MRA24}
\]

the direct path coupling gives only

\[
 \begin{aligned}
 E|c_\alpha(t,Z_t^{\rm fin})-c_\alpha(t,Z_t)|
 &\le C\Lambda T R^{-\sigma}
  +C(\sqrt{\Lambda T}\,e)^\alpha
  +C(\sqrt\Lambda T^{3/2}e)^{\alpha/(1+\sigma)}.
 \end{aligned}                                         \tag{MRA25}
\]

Use MRA12, the sharp metric, and Jensen from the squared martingale
bound to verify the two fractional powers. The bad-tail contribution
is at most its probability because the clipped field is bounded.
For the dyadic construction this is at most
`C_T[kappa+kappa^(alpha/(1+sigma))]`.

Thus this particular modulus-based guarantee makes an o(1) profile
transfer only when `alpha log(1/kappa)->infinity`. To guarantee a
specified power error `alpha^p`, one may choose kappa on the scale

\[
                   \kappa\le (c\alpha^p)^{(1+\sigma)/\alpha}.
                                                        \tag{MRA26}
\]

The resulting cell-count and factor-norm bounds are then not structural
in alpha. HHC/PEA's exponents and constants depend on that factor
bound; they cannot be treated as fixed in this limit. This is a
limitation of the displayed fidelity estimate, not a proof that every
possible approximation must incur the same cost.

For FBC's FIXED smooth terminal F the situation is better: MRA15 pays
its fidelity change directly at a polynomial factor cost in the
desired error and Lip(F). What remains is a quantitative communication
or signed-defect argument whose finite-factor constants can be matched
to that cost. The existence of an approximation and a proper-class
regularity theorem separately does not supply such a matching.

## Provenance and exact scope

- FBC, `defect_fixed_buffer_entropy_compactness.md`, frozen
  `d00f06f46bc77dae85b522c740aabb43f8b7561b`, FBC7: the earlier result
  only averaged the row in one bounded response on the original
  occupation. MRA constructs a second ACTUAL path and pays its
  population change for smooth/noisy observations.
- HFA, `../../hilbert_factorization_adjoint_entropy_20261027a.md`, frozen
  `c925537ab77f4b2a0c4c42ca44f89dcf37324e93`, HFA3--4, and PEA,
  `../2026-10-29-window/root_factorized_power_occupation.md`, frozen
  `6b070a27abe74cc07f319026ce1036ddfd7f0b54`: the factor complexity
  and its analytic consequences are inherited, not newly proved here.
- EAO, `../2026-10-28-window/entropy_approximation_fixed_prior_obstruction.md`,
  frozen `aa55a7459f3161cd6230aaaa4715a997ac9aaad7`: static finite-measure
  row approximation does not control the critical logarithmic entropy
  remainder. MRA does not claim that upgrade.
- The prior finite-annulus assignment-coupling audit
  `../../finite_annulus_assignment_coupling_audit_20261026.md`, frozen
  `ce40a16a0a734b33c94a2dfacd6dd189cddf0fb4`, was read completely. Its
  continuous product-bin couplings preserve two prescribed marginals
  and control finite-annulus generator costs. MRA instead changes one
  marginal to its row average, treats BOTH stable tails, and gives a
  whole-path finite-factor approximation and explicit fidelity cost.

The construction, paired drift cancellation, dyadic rank allocation,
and actual-law fidelity bounds above are the new content. The exact
unrestricted problem remains open.
