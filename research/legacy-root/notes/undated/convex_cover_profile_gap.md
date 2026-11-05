# An all-dimensional power gap for finite convex spatial covers

Version CCG1, 2026-10-24. **Complete self-checked candidate; independent review pending.** This extends the moving-front obstruction to every spatial dimension, including d=2,3. Each spatial superlevel set of a fixed receiving-velocity average may be a union of N convex sets. The number N is fixed, but temporal shape and oscillation scales are unrestricted. This is a restricted profile theorem, not a resolution of the target.

Fix d>=1, sigma=2s in (0,2), 0<lambda<=Lambda, a=(1+sigma)/sigma and b=1/sigma. Put
\[
 B=(aX+V)\cdot\nabla_X+bV\cdot\nabla_V.
\]
All extremals range over measurable increment-even coefficients k in [lambda,Lambda], against |w|^(-d-sigma)dw. Fix ell=1/8, the spatial ball Omega=B_ell in R^d, and the receiving-velocity ball J=B_1.

## CCG1 — Statement

Let U(q,X,V) be real, globally bounded by one in absolute value, periodic in q with period 0<P<=P_max, and locally C^1 in q,X and C^2 in V with the indicated derivatives continuous. Suppose globally, almost everywhere,
\[
 \mathcal M^-U-e\le U_q+BU\le\mathcal M^+U+e,
 \qquad e\ge0.                                           \tag{CCG1.1}
\]
Define
\[
 g(q,x)=\frac1{|J|}\int_J U(q,x,v')dv'.
\]
Fix an integer N>=1. Assume that for every phase q and every real level c,
\[
 \{x\in\Omega:g(q,x)>c\}
\]
is a union of at most N convex subsets of Omega. Empty sets are allowed; the pieces need not be disjoint, and may depend arbitrarily on q and c. Then for every compact K in R^(2d),
\[
 \left(\operatorname{osc}_{q\in\mathbb R,\ z\in K}U\right)^2
 \le C_{K,N,P_{\max},d,\sigma,\lambda,\Lambda} e.         \tag{CCG1.2}
\]
There is no bound on temporal derivatives, temporal variation or Fourier degree, spatial derivatives, or the shapes of the convex pieces. The N=1 case covers a quasiconcave receiving average, including a moving convex bump. The hypothesis is explicitly on g; no unproved preservation of quasiconcavity under velocity averaging is used.

The essential-error sandwich extends to every phase and point: local velocity Hessian control treats small increments, annular dominated convergence treats bounded increments away from zero, and boundedness treats tails. This is uniform over the compact phase circle before any contact is selected.

## CCG2 — All-dimensional realization, Lyapunov contacts and energy

At each (q,z), select the upper and lower bang-bang coefficients by the sign of the centered second difference delta_w^2 U. A measurable convex combination realizes the projection of U_q+BU onto [M^-U,M^+U]. Thus an actual admissible coefficient k(q,z,w) satisfies
\[
 \mathcal A U=R,
 \qquad \mathcal A=-\partial_q-B+L_k,
 \qquad |R|\le e.                                       \tag{CCG2.1}
\]
The coefficient may depend arbitrarily on phase. This is a scalar realization and does not require any Fourier decomposition.

Choose 0<p<min(1,sigma), and put
\[
 \Phi(X,V)=(1+|X+V|^2+|V|^2)^{p/2}.
\]
In the coordinates Y=X+V and V, B is exactly aY dot grad_Y+bV dot grad_V, because a=b+1. Consequently
\[
 B\Phi
 =p(1+|Y|^2+|V|^2)^{p/2-1}
                   (a|Y|^2+b|V|^2)
 \ge pb\Phi-pb.                                         \tag{CCG2.2}
\]
The collision bound L_k Phi<=C is uniform in the base. For |w|<=1 the global Hessian is bounded and the centered difference is at most C|w|^2. For |w|>1 the global p-Holder bound on Phi gives increments at most C|w|^p. Their stable integrals are finite since p<sigma and sigma<2. A velocity jump adds w to both Y and V, only changing the constants. Hence
\[
 \mathcal A\Phi\le C-c\Phi,
 \qquad c=pb>0.                                         \tag{CCG2.3}
\]

For 0<e<=1, choose global maxima of U-ePhi and -U-ePhi on the phase circle times all phase space. They exist by boundedness and properness of Phi. At either contact A of the maximizing function is nonpositive; its first derivatives vanish and every velocity increment decreases it. By (CCG2.1)--(CCG2.3), its generator is at least ecPhi-Ce. Both contact bases therefore lie in a structural compact K_0. Write their phases and U values as (q_+,c_+) and (q_-,c_-). If nu=osc_(phase times K)U, then
\[
 c_+-c_-\ge\nu-2e\sup_K\Phi.                            \tag{CCG2.4}
\]

Fix later a comparison rectangle containing K_0 and every controlled path used in the proof. Extend the selected coefficient by lambda outside that rectangle, and replace it by lambda for |w|<=zeta. For this individual U, local velocity Hessian control uniformly over the phase circle makes the replacement error at most e when zeta is sufficiently small. The actual process is the additive full lambda-stable kinetic OU process plus finitely many residual upper proposals on each finite time interval. Its phase decreases at speed one. The kernel remains fully elliptic, including below zeta. Before the comparison exit tau_R,
\[
 |\mathcal A_\zeta U|\le2e.                              \tag{CCG2.5}
\]
All geometric constants will be chosen before this profile-specific cutoff.

For completeness, the one-sided contact energy estimate works in all d. Start at the plus contact and let
\[
 Y_t=c_+-U(q_{t\wedge\tau_R},Z_{t\wedge\tau_R}).
\]
Global maximality gives Y_t>=-ePhi(Z_(t wedge tau_R)), and |Y_t|<=2. Dynkin gives |E Y_t|<=2et. Stopped Lyapunov control gives E Phi(Z_(t wedge tau_R))<=Phi(z_+)+Ct. Therefore, for t<=T,
\[
 E|Y_t|^2\le2E|Y_t|
 =2E Y_t+4E(Y_t)_-\le C_Te.                              \tag{CCG2.6}
\]
The identity
\[
 \mathcal A_\zeta(c_+-U)^2
 =\Gamma_\zeta(U)-2(c_+-U)\mathcal A_\zeta U
\]
and Doob's inequality yield
\[
 E\int_0^{T\wedge\tau_R}\Gamma_\zeta(U)(q_t,Z_t)dt
 +E\sup_{t\le T}|U(q_{t\wedge\tau_R},Z_{t\wedge\tau_R})-c_+|^2
 \le C_Te.                                               \tag{CCG2.7}
\]
Apply the same argument to -U at its contact to obtain the minus version.

These stopped estimates retain the exit overshoot. One can first localize all martingales and then remove localization using a moment exponent p' strictly between p and min(1,sigma). Such uniform finite-horizon p' moments follow directly by splitting jumps at one: the compensated smaller increments have bounded expected quadratic variation, and the finite larger-jump process has finite p' moment. The OU convolution is linear and bounded on finite horizons. This argument is uniform over the microscopic cutoff and does not require a first moment of the full stable velocity when sigma<=1.

Finally, at any base with |V|<=R, lower ellipticity and Jensen imply
\[
 \Gamma_\zeta(U)(q,X,V)
 \ge\lambda(R+1)^{-d-\sigma}
             \int_J|U(q,X,v')-U(q,X,V)|^2dv'
 \ge c_R|g(q,X)-U(q,X,V)|^2.                             \tag{CCG2.8}
\]
Thus each contact path has a small unconditional squared-error budget relative to g while it remains in a bounded-velocity comparison region.

## CCG3 — A robust finite configuration for unions of N convex sets

Let H=Nd+1. Choose H distinct centers p_1,...,p_H in Omega with every d+1 of them affinely independent. For each subset S of cardinality d+1, introduce a low center
\[
 b_S=\frac1{d+1}\sum_{i\in S}p_i.
\]
The centers can be chosen so all p_i and b_S are distinct. One explicit choice is a sufficiently small rescaling of moment-curve points
\[
 p_i=(t_i,t_i^2,\ldots,t_i^d),\qquad t_i=\rho\,2^{i-H},
 \quad i=1,...,H,
\]
with rho small enough that all points lie well inside Omega. Every d+1 points are affinely independent by the Vandermonde determinant. The first coordinates of barycenters of different equal-size subsets are distinct by uniqueness of sums of distinct powers of two. A barycenter cannot equal a high center: that would require a sum of d+1 distinct powers of two to equal (d+1) times one power of two, whose binary digit count is strictly smaller than d+1. This argument also covers d=1.

For each S, b_S is in the strict interior of its full-dimensional simplex. Since only finitely many subsets occur, one can choose a single radius r_*>0 such that all high and low balls are disjoint and contained in Omega, and
\[
 B_{r_*}(b_S)
 \subset\operatorname{conv}\{y_i:i\in S\}
 \quad\text{whenever }y_i\in B_{r_*}(p_i).               \tag{CCG3.1}
\]
Here is a direct robustness justification. For each simplex the matrix of d vertex differences is invertible. Barycentric coordinates depend continuously on those vertices and the receiving point. At the unperturbed barycenter all coordinates are 1/(d+1). Choose the common radius sufficiently small that every coordinate remains positive for every permitted perturbation of the vertices and the receiving point. The minimum over finitely many invertible matrices is a positive permissible radius. Further decrease it for disjointness and the boundary margin.

The configuration has the following deterministic property. A union A of at most N convex sets cannot contain a point from every high ball while excluding a point from every low ball, regardless of the individual choices of those points. Indeed assign each of the H high points to one convex component containing it. By H=Nd+1, some component contains at least d+1 high points. Let S be those indices. Convexity and (CCG3.1) force that same component to contain the entire associated low ball, hence the selected low point. This contradicts its required exclusion. Overlapping convex components cause no problem: select any one covering component for each high point.

For N=1 this is the familiar robust simplex with d+1 high vertices and one low interior ball. The larger finite configuration is the needed extension; merely perturbing many collinear alternating points in dimension d>=2 would not suffice.

## CCG4 — Synchronized actual paths realize every marked ball

There are
\[
 M=H+\binom{H}{d+1}
\]
marked balls. Use independent plus-contact processes for the H high balls, and independent minus-contact processes for the low balls.

First synchronize their deterministic phases. Fix a common phase q_0. A copy starting at q_+ or q_- runs for its own deterministic waiting time w in [0,P) satisfying q_start-w=q_0 modulo P. A fixed large compact contains the entire waiting path with probability at least one half, uniformly over the copies: stop when Phi reaches a large level, use (CCG2.3) and w<=P_max, and then enlarge that level. All waiting endpoints on success lie in one fixed compact.

From any such endpoint, in the same fixed subsequent duration T_s, the actual prescribed-jump support construction reaches a small neighborhood of the center of its designated spatial ball, with velocity near zero and with a uniform positive probability. To recall the all-dimensional algebra, two velocity jumps at distinct prescribed times have an endpoint map from (w_1,w_2) in R^(2d) to (X,V) whose scalar two-by-two OU block is invertible and is tensored with the identity in R^d. Mark neighborhoods giving a target neighborhood therefore have positive 2d-dimensional volume. Initial states lie in a compact, so the marks and the controlled paths are uniformly bounded. One can take the small-jump splitting threshold below the chosen mark windows; if a solved mark is near zero, discard a sufficiently small ball around zero from its open preimage, retaining a fixed positive fraction of its volume. Require guaranteed lambda-component marks and no other larger proposals.

Conditional on the complete large-proposal configuration, accepted smaller even increments remain a martingale with maximal OU convolution second moment at most C Lambda T_s r^(2-sigma). A sufficiently small fixed threshold gives the required uniform positive success probability without changing any coefficient regularity. This is the same actual support argument as EP1 and HEG, valid in all d; no terminal density claim is used.

Choose a common final hold duration T_h>0 sufficiently small relative to r_* and the bounded center locations. Starting in a smaller target neighborhood with velocity near zero, the deterministic OU flow stays inside its designated spatial ball throughout T_h. Excluding larger proposals and keeping the smaller martingale error below the fixed margin gives a uniform positive conditional probability of the same event for the actual process, with bounded velocity. The comparison rectangle is chosen to include all waiting, steering and holding paths.

Thus each copy has a success event of probability at least p_*>0. These events have a joint probability at least p_*^M by independence. During the common final relative-time interval t in [0,T_h], all copies have the same phase
\[
 q_0-T_s-t\pmod P,
\]
each high copy lies in its assigned high ball, each low copy lies in its assigned low ball, and all velocities remain in a fixed bounded region. Their actual elapsed waiting times may differ; only their phases and final relative-time stages are synchronized. No coupling claim at a common original physical time is made.

Every comparison horizon is at most P_max+T_s+T_h, so (CCG2.7)--(CCG2.8) apply with one fixed constant. The subsequent microscopic cutoff can be chosen below all thresholds and small enough for (CCG2.5).

## CCG5 — Contradiction at the contact midpoint and the power estimate

Let nu be the compact oscillation. If e>=c_K nu, boundedness gives nu^2<=C_K e. In the remaining case, (CCG2.4) gives
\[
 \Delta=c_+-c_-\ge\nu/2>0,
 \qquad c=(c_++c_-)/2.
\]
At every common hold time on the joint success event, suppose every high copy had |g-c_+|<Delta/4 and every low copy had |g-c_-|<Delta/4. Then all selected high positions would belong to the common-phase superlevel set {g>c}, while every selected low position would lie outside it. The geometric property CCG3 makes this impossible for a union of at most N convex sets. Consequently at each such time at least one copy has squared error at least Delta^2/16. Summing and integrating gives
\[
 \sum_{j=1}^M\int_0^{T_h}|g(q_t,X_j(t))-c_{\mathrm{label}(j)}|^2dt
 \ge T_h\Delta^2/16.                                    \tag{CCG5.1}
\]
Take expectation restricted to the joint successful event. Its lower bound is T_h p_*^M Delta^2/16. For each term on the upper side drop the other success indicators, compare g to U with (CCG2.8), and compare U to its contact value using (CCG2.7). The sum is at most C M e. Thus Delta^2<=C e. Together with (CCG2.4), this proves (CCG1.2). Apply the positive-error argument with arbitrary errors to obtain the e=0 case.

The constants depend on the finite configuration and can deteriorate severely as N or d increases. They are fixed for every prescribed N and d, so the estimate excludes fixed or subpower compact oscillation as the defect tends to zero within this class.

## Scope

The theorem includes d=2,3 and moving spatial profiles whose receiving averages have convex superlevel sets, as well as a fixed finite union of convex pieces. Neither temporal complexity nor singularly sharp interfaces rescues those particular approximate-profile mechanisms.

A general bounded profile can have superlevel sets with no finite convex-cover bound. The target supplies neither this geometric hypothesis nor the global periodic OU-profile setup. No conclusion for arbitrary time-dependent kernels, projected occupation, or the original full Holder estimate has been inferred.
