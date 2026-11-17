# Audit of PSE26: periodic eigenfunctions and spatial-reward receiving energy

Date: 2026-11-17 UTC. Reviewer: /root/challenge_geometry.

CANDIDATE_VERSION:
research/2026-11-16-evening-continuation/notes/root_periodic_eigenfunctions_and_spatial_reward_energy_obstruction.md,
PSE26 v1, Git blob 83c07be720af45f2feb7d071c259871e969546e1.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate-agent written reconstruction of the complete frozen candidate, not
formal verification and not a fresh-context blind review. The reviewer authored
the LRE finite-template adaptation used by PSE and the parallel LGE natural
eigenfunction construction. The reviewer did not write PSE's periodic baseline,
kinetic lift, or state-dependent product-source proof. The parent supplied one
wording correction before the review: at t=0 in Section 6, replace “time
derivative” by “transport derivative.” The review treats precisely that
correction as part of the candidate's intended assertion, and records it below.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked PSE1--19, including the periodic baseline, complete global signed margin,
smooth original-even selector, fixed-order fixed-contrast energy divergence,
forward classical kinetic solution, actual backward harmonic spatial terminal
payoff, full product receiving trace, actual bounded state-dependent reset count,
and the distinctions in Section 9. Checked the relevant LRE and NLA supporting
arguments against their exact files. This is an auxiliary theorem: no failure of
every positive Holder exponent is asserted; no natural-ground harmonic field,
native two-color coarse face, or later time-averaged spatial reward is supplied.
Those missing interfaces are not discharged by this review.

VERDICT: NO_GAP_FOUND, with the communicated wording correction below.

## Issues

1. **Section 6, endpoint t=0.** The sentence “its time derivative matches
   the zero collision term” is literally false when \(Du_N\ne0\):
   \(\partial_t f_N(0,x,v)=-v\cdot Du_N(x)\).
   The correct identity is
   \((\partial_t+v\cdot\nabla_x)f_N(0,x,v)=0\).
   This is the parent-disclosed correction. It changes no displayed formula,
   row bound, positive-time equation, or energy conclusion. A revised source
   should make this sentence repair while preserving v1.

No other mathematical issue was found in the scope checked. The absence of
natural harmonicity and of the two native colors is an explicit limitation,
not an error in the asserted theorem.

## 1. Baseline, normalization, and nonvanishing absolute mass

Expanding \(2\cos z_i\cos z_j\) gives the six distinct frequencies
\(e_i+e_j,e_i-e_j\), all of length \(\sqrt2\). The normalized full stable
generator therefore has eigenvalue \(-\gamma=-2^{\sigma/2}\). At
\(z=(0,0,2\pi/3)\), direct differentiation gives
\[
 u_0=0,\qquad D^2u_0=\operatorname{diag}(-1,-1,2),\qquad
 \partial_3u_0=-2\sqrt3.
\]
The affine term is consequently necessary and is correctly retained.

If the complete absolute second-difference mass \(S_0\) vanished at a point,
continuity in the mark would make the second difference zero everywhere.
Linear independence of the constant and the six cosine mark frequencies
then makes every coefficient \(\cos(z_i+z_j)\) and \(\cos(z_i-z_j)\) zero.
For one pair these two equalities give
\(\cos z_i\cos z_j=\sin z_i\sin z_j=0\): one coordinate has type
\(0\bmod\pi\), the other type \(\pi/2\bmod\pi\). A three-cycle cannot have
opposite types on every edge. Thus \(S_0>0\) on the torus. The usual
quadratic bound near zero and the bounded full tails justify continuity;
compactness gives a strictly positive minimum.

At the nodal point the signed mass is zero and its absolute mass positive.
Both signs therefore occur on compact positive-measure mark sets separated
from zero. They can also be separated from the period lattice, which is
discrete and has zero measure. This is precisely what is needed to retain
the coarse signs after inserting a sufficiently small periodic patch.

The normalization constant \(c_{3,\sigma}>0\) is fixed once. Absorbing it into
the raw target bounds changes neither fixed-tuple quantifiers nor any estimate.

## 2. Patch, annulus, last active generation, and complete tails

The flattening error \(E_r=\chi_r(Q_2-u_0)\) is \(O(r^3)\) in supremum,
\(O(r)\) in Hessian, and \(O(1)\) in third derivative. These bounds follow
by Leibniz's rule and the Taylor remainder on a fixed multiple of the
radius \(r\). In that whole larger patch the baseline Hessian stays
\(O(r)\)-close to the strict indefinite matrix \(H\); within the root the
flattened profile is exactly \(Q_2\).

A coordinate permutation followed by sign reversal changes the LRE template
from \(\operatorname{diag}(-1,1,1)\) to
\(M=\operatorname{diag}(-1,-1,1)\). Multiplication by the fixed matrix
\(B=\operatorname{diag}(1,1,\sqrt2)\) then gives \(B^TMB=H\).
This preserves strict indefinite eigenvalue margins, finite child collars,
relative volumes, and all scaling powers.

Here is the complete estimate at a last active generation \(k\). Each prefix
component has amplitude at most \(Cr^2c^j\rho^{2j}\) and Hessian at most
\(Cc^j\). Splitting its second-difference integral at \(r\rho^j\) yields
\[
 \int|\delta_w^2F_j^r(y)|\,d\nu_\sigma
      \le Cr^{2-\sigma}c^j\rho^{(2-\sigma)j}
      =Cr^{2-\sigma}D^j.
\]
The prefix sum is controlled by its last term because \(D>1\).
Every future component is zero at \(y\), and its entire support is at
distance at least \(c r\rho^{k+1}\). Summing future amplitudes gives
\[
 \sum_{j>k}\int|\delta_w^2F_j^r(y)|\,d\nu_\sigma
 \le C(r\rho^{k+1})^{-\sigma}
       r^2c^{k+1}\rho^{2(k+1)}
         \sum_{\ell\ge0}\kappa^{2\ell}
 \le Cr^{2-\sigma}D^k.
\]
The constant includes the fixed number \(D\), not a variable generation.
This estimate treats every receiving point, including all periodic copies.
A global amplitude bound and the excluded ball suffice; no omission of
remote copies is hidden in it.

On a ball of fixed relative size at the last active point, all future
perturbations vanish. The prefix Hessian has opposite eigenvalues of size
\(c^k\), while its third derivative is at most
\(Cc^k/(r\rho^k)\). Fixed angular cones and a sufficiently small fixed
relative radius therefore give positive and negative fine masses each at
least \(cr^{2-\sigma}D^k\). Boundary points use the preceding open
generation; at the last finite level there are no future components.
Points outside the root use its fixed collar and the uniformly indefinite
flattened baseline. These cases cover the child and root boundaries.

Independently, the fixed coarse mark sets found above have endpoints
outside every small periodic patch when \(r\) is small. Their difference
changes by \(O(r^2)\) from the inserted profile and \(O(r)\) from moving the
sender in the larger patch. Both signs thus retain fixed lower masses.
They may be taken disjoint from the fine cones. Hence the two signed
masses are at least \(c(1+r^{2-\sigma}D^k)\), while the complete absolute
mass is at most \(C(1+r^{2-\sigma}D^k)\). This proves a uniform strict
ratio margin for \(A_N\) inside the patch. Since the patch is centered
at a node, \(|u_N|\le Cr\) there, and a fixed smaller \(r\) pays the
target term \(2\gamma u_N/a_{\rm ref}\).

Outside a larger multiple of \(r\), the sender is outside the perturbation
support and separated from it by \(cr\). The whole integral change is
at most \(Cr^2r^{-\sigma}\). Since \(\sigma<2\), this tends to zero.
For \(a_{\rm ref}=2\), the unperturbed target expression is \(A_{\rm base}/2\),
which has at least half of the absolute-mass margin. The global minimum of
\(S_0\) lets one preserve a strict fixed fraction of that margin.
The inner argument is valid on any fixed larger multiple of the shrinking
patch for sufficiently small \(r\), so its range can overlap the separated
outer argument. There is no unexamined annulus. This reconstructs PSE6.

## 3. Selector and fixed-stage actual law

For \(h(w)=|w|^2/(1+|w|^2)\), the full integral
\(\int h\,d\nu_\sigma\) is finite exactly for \(0<\sigma<2\).
The scalar inequality
\(0\le |z|-z\tanh(z/a)\le Ca\) therefore gives a single \(b>0\)
working for all \(N,y\). The lower bound on \(S_N\) is essential here.
The resulting \(|C_N|<1\) has a uniform strict margin. Its substitution
gives exactly
\[
 L_{q_N}u_N
   =\tfrac12a_{\rm ref}(A_N-C_NB_{N,b})
   =-\gamma u_N.
\]
Both factors in the selector are even in the physical mark, so this is
original increment evenness, not a receiver-symmetry substitution.

At each fixed \(N\), differentiated paired increments are quadratic
at zero and bounded at infinity. The denominator stays positive.
Consequently phase derivatives are bounded, the row is smooth away
from mark zero, and its scaled small-mark derivatives are finite.
For the backward kinetic row, the substitutions \(y=x+\tau v\) and
\(\zeta=\tau w\), with \(0\le\tau\le T\), preserve the necessary bounded
phase derivatives and scaled physical small-mark estimates. Measurable
time dependence suffices; no derivative of the row at \(t=T\) is required.

The small-jump radial inversion and \(L^2\)-Lipschitz construction in
NLA4 apply with ground \(g=1\), so there is no canonical natural drift
to insert or discard. The large original row has a uniformly finite
full intensity and bounded phase derivatives. Interlacing gives the
conservative actual law. The same reasoning applies to time-dependent
rows with the just verified uniform bounds at fixed \(N\).

## 4. Energy and the two exact kinetic scalings

On a last-generation centered cell, the profile is a quadratic of
Hessian size \(c^N\), plus an arbitrary affine function. Under the
simultaneous reflection of both integration variables, the
quadratic difference is even and the affine difference odd. Their
cross integral is zero. The pure quadratic seminorm is positive
and finite. A cell of size \(r\rho^N\) therefore contributes at least
\[
 c\,c^{2N}(r\rho^N)^{7-\sigma}.
\]
The number of cells is at least a constant times
\(\phi^N\rho^{-3N}\). Their sum is
\(cr^{7-\sigma}[\phi c^2\rho^{4-\sigma}]^N\), as in PSE12.
All other pairs have nonnegative energy and are retained.

For the forward field the transport derivative of \(u_N(x-tv)\)
is zero. The full physical change of variable \(\zeta=tw\) makes
the collision integral \(t^\sigma L_{q_N}u_N\). The scalar exponential
has derivative \(-\gamma t^\sigma\) times itself, giving the stated
zero-source classical equation. The endpoint wording repair is the
only required amendment. For interior \(t>1/2\), the fixed small
patch in \(x-tv\) lies inside an interior velocity ball when \(x\)
is in a fixed sufficiently small ball. The energy lower bound
therefore remains after integration in such \(t,x\).

For the backward field,
\[
 (\partial_t+v\cdot\nabla_x)u_N(x+(T-t)v)=0,\qquad
 L_{q_N^b}[u_N(x+\tau v)]=-\gamma\tau^\sigma u_N(x+\tau v).
\]
Differentiating the backward exponential supplies
\(+\gamma\tau^\sigma\), so \((\partial_t+A_N)U_N=0\) exactly.
Boundedness and the actual martingale formula identify the field with
\(E[\phi_N(X_T)\mid\mathcal F_t]\), not a reference propagation.
A fixed source gap \(\tau\ge\Delta>0\), bounded parent \(x\), and bounded
\(\tau\) place both points of each retained cell pair in one fixed
velocity compact. Positivity of \(\eta\) there and the lower row bound
give PSE17, including the factor \(a_N^2G^N=G^{N/2}\).

## 5. Genuine state-dependent source and count identity

With \(m=3+\sigma\), the proposed product channel satisfies
\[
 a(v)\eta(u)|u-v|^m
 \le a_*c_\eta 2^m\langle u\rangle^{-m}.
\]
A sufficiently small fixed \(a_*\) therefore embeds it below the
full lower stable row. Its true rate is \(a(V_t)\), bounded above
globally and below on a velocity compact. No constant-rate or
future-independence assertion is needed.

Original evenness and the stable upper bound give the usual uniform
sub-\(\sigma\) maximal moment bound by a symmetric compensated
small-jump estimate plus the large-jump tail. The initial Student
law has such a moment uniformly. Markov's inequality then gives a
fixed compact-path event of positive probability, since
\(X_t=\int_0^tV_s\,ds\). Restricting the true parent occupation to
that event yields a fixed positive source mass with bounded \(X,V\).
Multiplying by PSE17 proves divergence of the complete receiving trace.

For \(M_t=U_N(t,Z_t)\), \(M\) is a bounded actual martingale and
\(dE[M_t^2]/dt=E[\Gamma U_N]\), proving PSE18. At a genuine reset,
the product rule for \(C_tM_t^2\) combines the two marked terms
into the RECEIVING square:
\[
 E[C_TM_T^2]
 =E\int_0^T C_{t-}\Gamma U_N(t,Z_t)\,dt
  +E\int_0^T a(V_t)\int\eta(u)U_N(t,X_t,u)^2\,du\,dt.
\]
The second term is nonnegative. Since \(0\le M_T\le a_N\) and
\(E C_T\le a_{\max}T\), PSE19 follows. For a terminal count weight,
the exact compensator gives
\(E[C_T\mid\mathcal F_t]\le C_t+a_{\max}(T-t)\), which is enough.
Literal receiving and counted absolute fidelity costs are likewise
at most constants times \(a_N\). All these formulas keep later
marked and unmarked jumps and the full original tails.

## Source and hypothesis checks

- Exact LRE26 v1 b236402da3c40756ede72334e86e9a4ebb00fbf1:
  read Sections 2--4 and 7 in the frozen file; reconstructed the
  last-generation collars, amplitude tail sum, and cell energy.
  Its finite external template was previously checked by this reviewer
  against the primary Le--Sun--Tran v1 text. The present review does not
  describe that reused input as a newly independent source audit.
- Exact NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  read NLA4's small-jump radial inversion, flow bounds, full large
  perturbation and backward identity. The original \(g=1\) application
  removes, rather than silently neglects, the ground terms.
- Exact launch_message.txt: the target asks for some positive Euclidean
  Holder exponent at a fixed tuple. PSE's divergent full-order energy
  is not that negation. The candidate correctly preserves this distinction.

MOST_FRAGILE_STEP_RECONSTRUCTED:
The global signed margin PSE6, especially the last-active future-tail bound,
the fixed coarse signs at the nodal patch, and overlap of the inner and outer
regions. The state-dependent count identity is independently expanded above
because replacing that rate by a constant would change the construction.

The candidate establishes its stated auxiliary obstruction after the one
wording repair. Further native or target claims require separate proofs.

