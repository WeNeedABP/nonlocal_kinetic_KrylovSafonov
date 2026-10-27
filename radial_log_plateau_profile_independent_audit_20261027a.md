# Independent reconstruction of the all-dimensional logarithmic plateau

CANDIDATE_VERSION: SGP7 in
stationary_subcritical_growth_profile_20261027a.md,
Git blob 422f31fa0df72017524b771b3fd8ead71fa72006.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate live worker
/root/viscosity_approximation. This worker contributed the two-dimensional
angular-plateau predecessor SGP6 and the TVA interface, but did not author
the radial logarithmic construction. Shared development context is
disclosed; this is written mathematical scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the complete SGP7 profile, uniform
positive/negative increment masses, kernel realization, origin viscosity
conditions, and transfer to bounded classical counterexample sequences
for an excessive prescribed exponent. Earlier cosine constants in
SGP1--SGP5 are not needed for this conclusion and are outside this audit.

VERDICT: NO_GAP_FOUND.

## RLA1. The phase-family scaling and two fixed-size jump balls

The profile is
\[
 W_\beta(v)=|v|^\beta\zeta(\cos(\log|v|)),\qquad W_\beta(0)=0,
 \qquad 0<\beta\le\min(1/2,\sigma/2).
\]
Its amplitude bound makes it continuous at zero and gives the required
sub-order tail growth. It is even in velocity in every dimension,
including \(d=1\). Scaling a nonzero base point \(v=re\) introduces only
the compact phase \(\theta=\log r\) modulo \(2\pi\):
\[
 W_\beta(rz)=r^\beta W_{\beta,\theta}(z).
\]
Thus the integral scales by \(r^{\beta-\sigma}\), and it is enough to
control every unit base point and every phase.

The interval of allowed \(\log R\) has length \(2\pi\), so it contains
a radius aligned to each desired plateau phase. If
\(w\in B_1(Re_1)\), \(R\ge8\), and \(|e|=1\), then
\[
 R-2\le|e\pm w|\le R+2,\qquad
 \left|\log{|e\pm w|\over R}\right|\le\log(4/3)<\pi/3.
\]
Both receivers therefore lie in the same chosen radial plateau.
For the positive choice their values are at least \(6^\beta\),
whereas the center is at most one. The centered difference is at least
\(2(6^\beta-1)\ge2\beta\log6\). The negative plateau gives the reverse
bound. Integrating on the respective unit balls, where
\(|w|\le8e^{2\pi}+1\), verifies the exact lower constant in SGP7.4.
No concentration or shrinking angular sector is involved.

## RLA2. Uniform upper integrability and exact kernel realization

For a radial phase function \(F(r)=r^\beta\psi(\theta+\log r)\),
direct differentiation gives
\[
 F''=r^{\beta-2}
 [\beta(\beta-1)\psi+(2\beta-1)\psi'+\psi''],\qquad
 F'/r=r^{\beta-2}[\beta\psi+\psi'].
\]
The Hessian is consequently uniformly bounded on the fixed annulus
\(1/2\le r\le3/2\), including all phases and all allowed \(\beta\).
The centered difference is quadratic for \(|w|\le1/2\); the bound
\(4+2|w|^\beta\) handles larger increments. The radial integrals in
SGP7.5 are finite and uniform because
\(\beta\le\beta_0<\sigma<2\). This verifies
\[
 c_{d,\sigma}\beta\le J_\pm(\theta,e)\le A_{d,\sigma,\psi}.
\]

At each nonzero base point, define
\[
 a=\max(1,I_-/I_+),\qquad b=\max(1,I_+/I_-).
\]
Both belong to \([1,C_{d,\sigma}/\beta]\), and
\(aI_+=bI_-=\max(I_+,I_-)\). Assigning \(a\) to positive second
differences and \(b\) to negative ones therefore gives zero centered
integral exactly. The resulting kernel is measurable and increment
even. For a nonzero base point the second-difference integral is
absolutely finite; the corresponding increment formulation has the
stated symmetric principal value. There is no imposed pair symmetry.

## RLA3. Origin and the original classical target

At radii \(r_n=e^{-2\pi n}\), the two opposite values are
\(+r_n^\beta\). If a smooth upper test touched at zero, the sum of its
values at these two points would be \(O(r_n^2)\), contradicting
\(\beta<2\). The shifted logarithmic radii giving \(-r_n^\beta\) rule
out lower tests. Restricting any full phase test to its fixed time and
position slice proves the same statement for kinetic viscosity tests.
Thus no undefined operator value at zero is invoked. The profile lies
in the entire continuous viscosity sandwich and has growth \(R^\beta\).

To pass to the exact original classical class, first clip the profile
smoothly at a fixed large velocity radius, preserving a neighborhood
of \(B_1\). The clipped function is bounded and continuous. On \(B_1\),
the changed receivers have increments bounded away from zero; the
sub-order growth makes their total tail contribution uniformly finite.
Hence it satisfies both viscosity inequalities with one finite source
bound \(H\).

For original physical bounds \([\lambda,\lambda\Gamma]\), TVA is
applied with normalized bounds
\([\lambda/(2-\sigma),\lambda\Gamma/(2-\sigma)]\).
The resulting physical integral kernels have exactly the original
lower and upper bounds, and TVA gives classical functions with a common
whole-velocity bound and source norm at most \(H\). Their convergence
to the clipped profile is uniform on interior phase cylinders.

A coefficient-uniform \(C^\gamma\) estimate for these classical functions
would pass to the uniform limit. The positive logarithmic sequence at
zero contradicts such an estimate whenever \(\gamma>\beta\).
Taking \(\beta=C_{d,\sigma}/\Gamma\) therefore proves the necessary
large-contrast exponent ceiling in SGP7.7.

## RLA4. Scope

For each finite chosen contrast this construction excludes exponents
above one particular positive threshold. It does not exclude every
positive exponent at one fixed contrast and therefore does not refute
the exact target. The unbounded nonsmooth profile itself is not presented
as an original classical counterexample; the checked TVA approximation
is the necessary bridge to the stated bounded classical sequences.
