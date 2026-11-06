# Two temporal harmonics need not admit an autonomous realizing kernel

Version MHR1, 2026-10-24. **Self-checked exact local obstruction; independent review pending.** This identifies the precise failure of the convex realization step in HEG when a second temporal harmonic is introduced. It is not a global approximate-profile construction and does not refute the target.

Fix any 0<sigma<2 and strict contrast 0<lambda<Lambda in one velocity dimension. There is a smooth bounded profile, compactly supported in (X,V), of the form
\[
 U(q,X,V)=F_1(X,V)\cos q+F_2(X,V)\sin q
          +F_3(X,V)\cos2q+F_4(X,V)\sin2q,
\]
with |U|<=1, such that the exact homogeneous extremal inequalities hold on a neighborhood of one phase-space point for every q, but no single q-independent even admissible kernel realizes its equation at that point for every q.

The statement holds for both profile transport U_q+BU, where
\[
 B=(aX+V)\partial_X+bV\partial_V,
\]
and ordinary kinetic transport U_q+V U_X, after choosing the same local neighborhood sufficiently small. Here a,b are any fixed finite constants. The distinction between a local statement and the global hypothesis of HEG/TP is essential.

## MHR1 — The finite-dimensional separation

Write
\[
 \ell(q)=(\cos q,\sin q,\cos2q,\sin2q),\qquad
 C=[-1,1]^4,\qquad G=(3/2,0,0,0).
\]
The support function of C is
\[
 h_C(\ell(q))=|\cos q|+|\sin q|+|\cos2q|+|\sin2q|.
\]
Since |cos2q|+|sin2q|>=1,
\[
 h_C(\ell(q))-|\ell(q)\cdot G|
 \ge1-\tfrac12|\cos q|+|\sin q|\ge\tfrac12.          \tag{MHR1.1}
\]
Thus every scalar phase projection of G lies strictly inside the corresponding projection of C, with a uniform margin. Nevertheless G is outside C, since its first coordinate exceeds one.

For one complex harmonic, phase evaluations test every unit direction in its two-dimensional real coefficient space. For two harmonics, the curve ell(q) tests only a subset of directions in four dimensions. Equation (MHR1.1) is an explicit strict separation between these two situations.

## MHR2 — Exact realization of the cube by smooth radial shells

Choose eight nonnegative smooth even functions psi_(j,+),psi_(j,-), j=1,...,4, supported in pairwise disjoint annuli away from zero and normalized by
\[
 \int_{\mathbb R}\psi_{j,\pm}(w)|w|^{-1-\sigma}dw=1.
\]
Such bumps are obtained by scaling any eight disjoint even compactly supported bumps. Fix a nonzero base velocity v_*, for example v_*=1/4, and define
\[
 H_j(v_*+w)=\frac{\psi_{j,+}(w)-\psi_{j,-}(w)}
                  {\Lambda-\lambda}.
\]
Every H_j is smooth and compactly supported away from v_*. Thus H_j(v_*)=H_j'(v_*)=0, and
\[
 \delta_w^2H_j(v_*)=
       \frac{2(\psi_{j,+}(w)-\psi_{j,-}(w))}
                  {\Lambda-\lambda}.
\]
For an even admissible coefficient k(w),
\[
 L_kH_j(v_*)=
 \frac{\int\psi_{j,+}k\,|w|^{-1-\sigma}dw
       -\int\psi_{j,-}k\,|w|^{-1-\sigma}dw}
      {\Lambda-\lambda}.
\]
Each normalized integral independently ranges over [lambda,Lambda]. Their supports are disjoint across all eight bumps, so all four coordinates can be chosen independently. Therefore the exact set of possible vector collision integrals is
\[
 \{(L_kH_1(v_*),\ldots,L_kH_4(v_*)):k\text{ admissible}\}
   =[-1,1]^4=C.                                    \tag{MHR2.1}
\]
No singular shell measure or atomic jump mark is used.

## MHR3 — A bounded smooth profile with the required transport jet

Choose smooth compactly supported cutoffs chi_0(X),chi_1(X) equal to one near X=0. Choose a smooth velocity cutoff psi_0, equal to one near v_*, whose support avoids all the supports of the H_j. Define the four-vector
\[
 F(X,V)=\chi_0(X)H(V)
       +X\chi_1(X)\psi_0(V)\frac{G}{v_*}.
\]
At z_*=(0,v_*),
\[
 F(z_*)=0,\qquad F_V(z_*)=0,\qquad
 F_X(z_*)=G/v_*,
\]
and the receiving-velocity values at X=0 are exactly H(V). Hence both transports have vector value G there:
\[
 BF(z_*)=G,\qquad v_*F_X(z_*)=G.
\]
The temporal derivative of U at z_* is zero because F(z_*)=0. It follows that
\[
 (U_q+BU)(q,z_*)=(U_q+V U_X)(q,z_*)=\ell(q)\cdot G,
\]
while
\[
 \mathcal M^+U(q,z_*)=h_C(\ell(q)),\qquad
 \mathcal M^-U(q,z_*)=-h_C(\ell(q)).
\]
By (MHR1.1), both exact scalar extremal sandwiches hold with a uniform positive margin for every q.

Multiply the entire construction, including its vector transport values and collision range, by one sufficiently small positive constant to arrange |U|<=1 globally. The strict margin is multiplied by that same constant. All transport and extremal expressions are continuous in q,X,V. Compactness of the q circle therefore supplies one open phase-space neighborhood of z_* on which both exact extremal sandwiches continue to hold for every q.

ER1 then supplies an actual measurable even q-dependent kernel realizing either displayed scalar transport equation exactly on that neighborhood. Extend its coefficient by any admissible coefficient outside the neighborhood if desired. This gives a genuine local smooth homogeneous solution with a full stable lower bound.

However, if a q-independent coefficient realized either equation at z_* for every q, uniqueness of the four real Fourier coefficients would force its vector collision integral to equal the correspondingly scaled G. Equation (MHR2.1) makes this impossible. The obstruction persists under the global normalization.

## Exact limitation

The profile is not asserted to satisfy the equation at every phase-space point. Its global extrema can lie outside the local comparison neighborhood. Thus it does not contradict the exact periodic Liouville result, the harmonic energy gap, or any target regularity estimate.

It proves only that the following inference is false: scalar extremal inequalities at every temporal phase for two harmonics do not imply one autonomous kernel realizing all coefficient equations. Any extension of HEG to multi-harmonic profiles must supply a different argument or additional structure; it cannot apply the two-dimensional support-function argument unchanged.
