# Independent audit of the finite-clock decoder-risk floor

Date: 2026-11-04. Auditor: /root/core_response.
Audited source: `root_finite_clock_decoder_risk_floor.md`,
Git blob `43d1ef3b451a483ef3a7915cea313e79a28f662e`.
Disposition: **NO_GAP_FOUND within the stated finite continuous-mark class.**

Inputs additionally inspected in full: TJK,
`regularization_three_jump_phase_krylov.md`,
`bfce06ef4905bb8bc576904d68816798a19d95c0`; TSCM,
`regularization_three_jump_spatial_compactness.md`,
`0d081b2bb06b2aa63c3e4bc5db7c564ac232c010`.
This receipt audits the claimed actual-law limit, conditional positivity,
and decoder-compactness interfaces. It preserves the stated limitation:
the theorem does not cover an infinite small-jump core or transfer a
native profile between two different controlled laws.

## 1. Actual martingale limit

The retained primitive
\(B_t^n=\int_0^t A_s^n\,ds\) is necessary and sufficient for the
quadratic-variation interface. The uniformly Lipschitz elliptic increment
inequalities are closed under uniform convergence. Joint tightness of
\((X^n,V^n,B^n)\), rather than only of the phase path, retains them.

The fourth-moment calculation is valid. In the jump formula for
\(|V|^4\), the term cubic in a jump is odd and integrates to zero under
the stated even row; the remaining drift is bounded by
\(C\Lambda_A|V|^2+C\Lambda_A R^2\epsilon_n^2\).
Together with the second-moment bound and Doob's inequality this gives
the uniform integrability needed for both the linear and quadratic
martingale identities.

The bounded-jump exponential maximal bound is conditional on the
retained past and uses the pathwise bracket upper bound. A grid of mesh
\(h\) contributes only \(O(h^{-1})\) intervals. For fixed oscillation
threshold, first taking \(\limsup_n\), then \(h\downarrow0\), makes that
union bound tend to zero. This is the correct order for C-tightness.

Testing the prelimit martingale identities against bounded continuous
past-cylinder functions of the full retained triple and then applying
a monotone-class argument identifies \(V-V_0\) as a martingale in the
joint natural filtration, with bracket \(2B\). Uniform fourth moments
pay the product limit. A predictable version of \(A=B'\) is obtained
from backward differences of the adapted continuous \(B\); the
ellipticity bounds hold almost everywhere. Consequently
\[
W_t=\int_0^t(2A_s)^{-1/2}\,dV_s
\]
is Brownian in that filtration by the continuous-martingale
characterization. No state-row convergence or Markovian projection is
needed. This gives the actual diffusion required later.

## 2. Uniform conditional tube probability

For \(q=1-|y|^2\) and
\(\phi(y)=(1-|y|^2)_+^m\), \(m\ge3\), direct differentiation gives
\[
\frac{A:D^2\phi}{\phi}
=-\frac{2m\,\mathrm{tr}A}{q}
+\frac{4m(m-1)y^TAy}{q^2}.
\]
The positive second term controls the negative first term near the
boundary, uniformly over all allowed \(A\); the remaining interior is
compact. Thus the lower bound by a finite negative constant is correct.
The extension by zero is \(C^2\), so the stopped Itô calculation is
legitimate. The resulting exponential submartingale yields
\[
P(\tau_r>h)\ge
e^{-Ch/r^2}\phi(M_0/r)\ge c e^{-Ch/r^2}
\]
for starts in the half ball. The sign of the exponential and the
exit-boundary term are correct. Conditioning on an earlier retained
history preserves the same estimate.

For phase reachability, a quadratic deterministic velocity polynomial
can impose its initial value, final value, and integral. The Girsanov
vector \((\sqrt{2A})^{-1}\bar v'\) has a deterministic finite energy
bound. Its stochastic exponential is a true strictly positive density,
hence defines an equivalent measure. Under that measure,
\(V-\bar v\) is an elliptic continuous martingale, and the tube estimate
controls both velocity and integrated position. This proves strict
positive reachability from any initial phase at any positive time.
The argument does not assert a uniform neighborhood-radius lower bound.

## 3. Positive time-integrated occupation

The rescaled conditional Krylov estimate has the correct homogeneous
power. The kinetic scaling has spacetime Jacobian \(r^{4d+2}\).
Writing \(\theta=1-1/\gamma\), the source estimate rescales exactly as
\[
E\!\left[\int 1_A(t,X_t,V_t)\,dt\mid\mathcal F_s\right]
\le C r^2\left(\frac{|A|}{r^{4d+2}}\right)^\theta.
\]
The constants are independent of the starting phase by a Galilean
change of coordinates. For almost every deterministic-time history,
the future Brownian increments remain Brownian relative to the shifted
filtration and the pathwise covariance bounds remain valid. Therefore
conditioning introduces no hidden Markov assumption.

The cylinders used in FDR4 are homogeneous kinetic quasiballs, up to
fixed shape constants. Their determinant-one shear and the
one-parameter \((r^2,r^3,r)\) dilations give a doubling differentiation
basis. A kinetic Lebesgue density point, rather than an arbitrary
Euclidean-density point without further justification, is the correct
choice.

The predecessor geometry can be made explicit. Take predecessor
position error at most \(r^3/4\), and require the velocity to stay within
\(\kappa r\) of \(v_*\) for the full interval of length \(4r^2\), where
\(\kappa\le1/8\). The resulting spatial error is at most
\(r^3/4+4\kappa r^3<r^3\) after reducing \(\kappa\) slightly if needed.
On a central interval of length \(r^2\), the time and velocity
conditions of the cylinder also hold. The conditional expected
occupation of the cylinder is therefore at least \(c r^2\).

At a density point,
\(|B_r\setminus E|/r^{4d+2}\to0\); the conditional Krylov upper bound
makes the complementary occupation less than \(c r^2/2\) for one
sufficiently small radius. The lower bound is uniform over the
predecessor neighborhood. Strict positive reachability to that
neighborhood at the deterministic predecessor time then yields strictly
positive occupation of \(E\).

This proves positivity on every positive-Lebesgue-measure spacetime
set, hence positivity almost everywhere of the phase occupation
density. Taking products of a positive-measure time-position set with
a fixed velocity ball gives the spatial version. Only integrated
occupation is used. The terminal-density concentration mechanism
recorded in NKO does not contradict this conclusion.

## 4. Strong spatial limit and decoder contradiction

TSCM gives total-variation compactness of the actual spatial occupation
measures in this finite continuous-mark class. Its retained
\(N_t\ge3\) population has an adapted forward equation with a bounded
matrix-valued measure current and a third-jump birth measure of mass
at most one. The missing first three flights have expected duration
\(O(\epsilon^2)\). These are the properties required by its
measure-source averaging reduction; the statement does not obtain
compactness from weak convergence of path laws alone.

Along a common subsequence for the two labels, the total-variation
limits coincide with the spatial occupations of the actual diffusion
path limits: bounded continuous compactly supported test functions
pass through the time integral along continuous limiting paths.
This identifies the weak and strong measure limits.

A varying Borel decoder \(b_n\) does not have to converge. Its risks
change by at most the total-variation errors. For the two limiting
densities,
\[
\int b_n m_0+\int(1-b_n)m_1
\ge\int\min(m_0,m_1)>0.
\]
The last strict inequality follows from the proved almost-everywhere
positivity; no quantitative pointwise density lower bound is inserted.
Compact initial phases supply subsequential starting points, which can
differ between the two labels. The negation of a uniform small-epsilon
risk floor supplies precisely a sequence \(\epsilon_n\downarrow0\)
with vanishing risk, so the quantifier order in the contradiction is
correct.

## 5. Conclusion and scope

FDR validly closes the positive-overlap and actual-limit interfaces
for the finite continuous-mark class, conditional on the explicitly
cited actual-law Krylov theorem and TJK/TSCM. The conclusion permits
different full-history feedback for the two labels and gives an
ineffective but strictly positive uniform asymptotic risk floor.

The original stable-comparable problem has infinitely many small
jumps. Its coarse-jump gaps are not affine flights, and suppressing
the small component changes the actual law. FDR supplies no such
suppression or fidelity transfer. The unrestricted Hölder target
therefore remains open.
