# Independent audit of simplex symmetry and the one-sided divergence clock

Date: 4 November 2026. Auditor: `/root/counterexample`.
Source: `root_simplex_symmetry_one_sided_divergence.md`, exact Git blob
`6aab0c54918d2ab31deb1f6f6df744314ce6fde2`.
Verdict: **NO_GAP_FOUND** in the stated proper-class scope.

I read the complete source and independently reconstructed the scalar
clock argument and the regular-simplex algebra. The moving-coordinate
identity, true-tail localization and ordinary parabolic interface were
also checked against the exact MVF/RCG versions cited by the source.
The unrestricted target is not resolved by this theorem.

## 1. The precise symmetry reduction

At fixed physical v, w=O^T(v-b) has material derivative

    Tw=-O^T(b_t+D_x b b)
       -[O^T D_x b O+O^T(O_t+b.D_x O)]w
       -sum_i(Ow)_i O^T(partial_(x_i)O)w.

Every frame derivative has the displayed sign. The last term Q is
homogeneous quadratic and satisfies w.Q(w)=0 because each
O^T partial_i O is skew. It is therefore precisely within the
TANGENTIAL quadratic class in DVS2.

At b+ORw, the fixed-frame invariance implies unchanged time and
spatial derivatives of g, and D_w g(Rw)=R D_w g(w). The zero group
mean kills the free Ow transport and center acceleration. The
tangential Reynolds identity kills Q. The surviving linear matrix is

    Abar=average_R R^T[O^T D_x b O+Omega]R.

The symmetric Reynolds hypothesis applied to O^T sym(D_x b)O gives
sym(Abar)=(div b/d)Id. Conjugates of Omega remain skew. Thus writing
Abar=cId+K, with c=div b/d and K skew, is exact even if the skew
commutant is nontrivial. No derivative estimate is hidden here.

## 2. The upper-bound sign and the conformal flow

Along the single center characteristic x'=b, the scalar and orthogonal
flows solve p'=-cp and R'=-KR with final values one and Id. The
orthogonal identity follows from

    (R^T R)'=R^T(-K^T-K)R=0.

The scalar solution is

    p_s=exp(integral_s^t c(r,x_r)dr).

Therefore c<=L yields p_s<=exp(LH0)<=51/50 on the backward strip.
The sign is correct: arbitrarily NEGATIVE divergence makes p smaller
backward, not larger. Positivity and continuity on this individual
compact strip give an individual positive minimum; no structural
minimum is asserted or needed. Continuous coefficients give ODE
existence even when their individual sup norms are large.

The product P=pR solves P'=-Abar P because the scalar matrix commutes
with K. For U(s,y)=ghat(s,x_s,p_sR_s y), its derivative is the exact
reduced material derivative in DVS12. The source geometry only asks
that |p_sR_s y|<3/4; p_s<=E ensures this on B_(47/64). No inverse
matrix bound is used at that step.

## 3. Exact stable scaling and scalar time change

For an increment j=pRz, the isotropic stable density transforms as

    |j|^(-d-sigma)dj=p^(-sigma)|z|^(-d-sigma)dz.

The orthogonal change preserves evenness and the interval of all
normalized amplitudes [lambda,Lambda]. Taking either extremum thus
gives the EQUALITY

    M_w^+ ghat(Py)=p^(-sigma)M_y^+U(y),
    M_w^- ghat(Py)=p^(-sigma)M_y^-U(y).

This is stronger than the condition-number estimate for a general
linear transformation, and is the reason small p is harmless here.

Define theta'=p^(-sigma). This clock is C1, strictly increasing and
finite on each particular compact strip; its inverse is C1 because
p is positive. Division by theta' gives

    M^-V-p^sigma H_* <= V_theta <= M^+V+p^sigma H_*.

The source is bounded by E^sigma H_*, and the stable constants are
EXACTLY lambda,Lambda. The available clock length is at least
H0 E^(-sigma), since p<=E. Arbitrarily small p increases this length
and decreases the transformed source. No upper bound on clock
length or bound on the inverse of P is needed.

Extracting a fixed terminal clock interval is legitimate: its physical
inverse remains inside the same compact strip. Its initial profile is
bounded by M, and the equation is valid throughout its interior. The
ordinary finite-cutoff argument only needs these facts and a fixed
positive backward time budget; it does not require a uniform modulus
of the transformed time coefficient.

## 4. Source localization, velocity margins and quantitative constants

The true physical tail is discarded BEFORE using essential source
bounds at the symmetry sources. Marks below 1/16 and physical source
norm below 7/8 lie in the original classical region. Inner extremals
and the transport derivative are continuous there. Restoring the
bounded cutoff tail costs C Lambda M. This handles arbitrary bounded
measurable exterior values without assuming their continuity on a
selected source fiber.

The radial cutoff is invariant under the group. Orthogonal frame
changes preserve all these radii and the original stable constants.
The center path moves by at most H0/8; only |b|, rather than a
spatial Lipschitz constant, controls its containment. C1 supplies
individual local existence and continuation within that compact.

At the final time, p_t=1 and R_t=Id. Physical v in B_(9/16) gives
|O^T(v-b)|<=11/16<23/32. The source ball B_(47/64) remains admissible
because E(47/64)=2397/3200<3/4. A pair separated by less than
r<=1/512 lies in a radius-4r ball about its midpoint within that
source margin. Rescaling velocity by r and clock time by r^sigma
uses a fixed ordinary source cylinder and a fixed positive backward
budget inside the available final clock strip.

The resulting terminal seminorm is

    C[r^(-beta)M+r^(sigma-beta)H_*].

For r chosen in DVS20, H0 is bounded above and below by fixed
structural multiples of (1+L)^(-1), beta<sigma, and r<=1. Hence
the bound is C[(1+L)^(beta/sigma)M+H]. Larger velocity gaps cost
only boundedness and obey the same estimate. The exponent is chosen
by the ordinary power-drift argument using lambda,Lambda alone.

Finally the full-space/time estimate uses VM25/VSI on the ORIGINAL
kinetic equation. The velocity premise is available uniformly on the
same outer physical patch as RCG. No transformed time estimate is
composed with b or O, so their uncontrolled derivatives do not return
in the final constant.

## 5. Simplex first moment and equivariant quadratics

Let N=d+1 and V be the sum-zero hyperplane in R^N. The permutation
representation is orthogonal. The average of the group is projection
onto its fixed subspace; the only fixed vector in V is zero. This
proves the zero first moment.

For N>=3, an equivariant quadratic map Q:V->V has each component
Q_i invariant under the stabilizer of i. Extending Q_i by composition
with the orthogonal projection onto V gives an ordinary homogeneous
quadratic polynomial on R^N. Averaging its coefficients over the
stabilizer proves that it is a combination of the four orbit types
listed in DVS7. On V they reduce to w_i^2 and |w|^2. Full permutation
equivariance makes the coefficients identical for every i. The
sum-zero output condition consequently gives

    Q_i=a(w_i^2-|w|^2/N).

Tangency now says a sum_i w_i^3=0 identically. The sum-zero vector
(1,1,-2,0,...,0) has cubed-coordinate sum -6, so a=0. The N=2
case is handled separately and correctly: its nontrivial action is
minus identity on V, and no even-degree equivariant vector map
can survive.

The Reynolds average of an arbitrary tangential Q is equivariant:
reindexing RS in the group proves Qbar(Sw)=S Qbar(w). It remains
tangential because w.R^T Q(Rw)=(Rw).Q(Rw)=0. Thus the classification
does establish DVS2 for all such Q. It does NOT establish vanishing
for all quadratic maps, and the source correctly exhibits why the
stronger condition would fail.

## 6. Matrix Reynolds average and absence of central inversion

The averaged conjugate of any operator on V commutes with all
permutations. Its extension by zero on the constant-vector line also
commutes with them. Transitivity on diagonal and off-diagonal ordered
pairs forces its matrix to have one common diagonal and one common
off-diagonal entry. Its restriction to V is scalar; trace preservation
fixes that scalar as tr(A)/d. This proves DVS3 and, for this group,
also removes the averaged skew part. The general theorem correctly
allows a skew part for other groups.

The trace of a permutation on V is its number of fixed coordinates
minus one, hence at least -1. For d>=2, minus identity on V has
trace -d<-1 and cannot occur. The assertion for d=1 is expressly
excluded from this no-central-inversion statement.

The example centers have the claimed signs and sizes: negative tanh
has nonpositive divergence and bounded amplitude, while a sine shear
has zero divergence. They illustrate admissible geometry only; the
source does not claim an arbitrary prescribed profile solves the
kinetic equation with those centers.

## 7. Exact audit scope

The all-dimensional simplex verification and the one-sided divergence
clock are complete. This result is conditional on exact moving-frame
solution symmetries; it supplies no approximate-symmetry control for
the unrestricted sharp family. The generic theorem also applies to
the planar C3 and spatial tetrahedral examples checked separately
in TFD, but the present receipt is for the exact frozen DVS source
identified at the top.
