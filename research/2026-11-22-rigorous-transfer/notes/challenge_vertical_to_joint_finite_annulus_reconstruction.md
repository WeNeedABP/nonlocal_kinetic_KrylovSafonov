# Velocity to full regularity: a finite-annulus reconstruction and the sharp-normalization gate

Date: 22 November 2026 UTC. Author: `/root/proof_challenge`.
Identifier: **VFI35**.
Status: **complete reconstruction of an established conditional implication; independent audit requested**. This is not a new solution class and does not prove the required velocity estimate.

## 1. Exact ancestry and purpose

The following complete sources were recovered and read before freezing this note:

* VM25, `research/legacy-root/notes/2026-10-25/velocity_modulus_interpolation_20261025.md`, exact **5ac0e9e16884740a83678312b98953d597b4e08d**, already proves the same all-dimensional velocity-to-joint implication by stable moments, a transport rectangle and nested-radius absorption.
* VSI, `research/2026-11-03-evening/counter_velocity_to_spatial_holder.md`, exact **4369b44379c4f9cd1d0c30fc3977f2fce97babfa**, proves it by deterministic optimizing-velocity cones, including constants uniform as the small velocity exponent tends to zero. It expressly retains the sharp-normalization obstruction below.
* BTG26, `research/2026-11-16-evening-continuation/notes/root_bounded_transport_velocity_to_joint_holder_gate.md`, exact **ad915aca23bacdeef33dedca2b120b6371495715**, gives the simpler bounded-transport variant and credits VM25.

Root and the present author independently reconstructed the stable-moment rectangle during the current run before the archive recovery. The only implementation clarification supplied here is that the proof can be made entirely with finite annular extremal controls and continuous pointwise extremal inequalities. It does not need the existence or density of an original rough infinite-activity process. The conclusion, exponent and absorption are already VM25.

## 2. Conditional statement

Use exactly the target kernel class and classical solution convention. Write sigma=2s, M=||f||_(L-infinity(D)), H=||h||_(L-infinity(Q)), and assume the EXTRA uniform vertical estimate

    |f(t,x,v)-f(t,x,v')| <= A |v-v'|^beta,
    0<beta<min(1,sigma),                              (V1)

for t in [1/4,1), x in B_(3/4), and v,v' in B_(3/4). Set

    theta=beta/(1+sigma).

Then

    ||f||_(C^theta((1/2,1) x B_(1/2) x B_(1/2)))
                       <= C (A+M+H),                (V2)

where C depends only on d,sigma,Lambda,beta and the displayed margins. In particular lambda is not needed for this interpolation step beyond membership in the original class. A larger positive vertical exponent can first be decreased to the stated range.

The estimate controls a uniform vertical seminorm, not an occupation-weighted seminorm. Source and kernel regularity are not strengthened. All arguments below can first be restricted to times at most b<1, with constants independent of b, and then b increased to one. Classical derivatives on that fixed compact are used only in vanishing-error or terminal-remainder limits.

## 3. Pointwise finite-annulus inequalities

Let 1/2<=r<R<=3/4 and delta=R-r. All sources used below lie inside

    Q_R^b=[1-R,b] x B_R x B_R.

Choose a mark upper radius rho=delta/16 and a lower radius eta<rho. For an even row a(w) in [lambda,Lambda], put

    L_a^(eta,rho) f(z)
       =(1/2) int_(eta<|w|<rho) delta_w^2 f(z) a(w) nu(dw).

Let M^+_(eta,rho) and M^-_(eta,rho) be its two pointwise extremals. The true outer receiver contribution is bounded in absolute value by C Lambda M rho^(-sigma). The omitted inner contribution is at most

    e_eta <= C Lambda ||D_v^2 f||_(fixed compact) eta^(2-sigma) ->0.

The original equation therefore implies, almost everywhere on the live source patch,

    -Y f + M^+_(eta,rho) f >= -B_eta,
    -Y f + M^-_(eta,rho) f <=  B_eta,
    B_eta=H+C M delta^(-sigma)+e_eta.                (V3)

Every receiver in these annular extremals stays in the classical compact. Their integrals and Yf are continuous there. Hence the inequalities extend from their almost-everywhere version to every live source. This is the only null-set repair required. No continuity of the true far exterior is used, since its complete contribution was bounded before this passage.

The extremal rows are the Borel even bang-bang choices lambda or Lambda according to the sign of delta_w^2 f. On the fixed annulus their jump rates are finite. A deterministic transport trajectory with drift -v, interlaced with proposals from Lambda nu on this annulus and the appropriate Borel acceptance rule, constructs each controlled process explicitly. Extend the row by any admissible even annular row outside the live patch if a virtual continuation is wanted. No passage to a limiting process is used.

For the upper comparison use M^+, so the drift of the original f evaluated at backward calendar time is at least -B_eta. For the lower comparison use M^-, so that drift is at most B_eta. Stopped finite-rate Dynkin thus gives the two respective one-sided expectation bounds for f. The extremal selector is used only to compare the given classical f; it is not asserted to solve an arbitrary rough martingale problem.

## 4. Uniform stable maximal moments and the characteristic estimate

For every such finite annular law, let

    S_h=sup_(0<=s<=h)|V_s-v|.

Uniformly in eta and rho,

    P(S_h>u) <= min(1,C Lambda h u^(-sigma)),
    E S_h^p <= C_p h^(p/sigma),  0<p<sigma.          (V4)

To reconstruct this, proposals with marks larger than u/2 have probability at most C Lambda h u^(-sigma). The remaining centered martingale has quadratic moment at most C Lambda h u^(2-sigma), so its maximal inequality gives the same probability estimate. Source evenness removes the truncation drift separately on each radial mark set. Integrating the tail proves the moment statement. Since X_s=x-int_0^s V_a da,

    E|X_h-x+hv|^p <= C_p h^(p(1+1/sigma)).           (V5)

These estimates are valid on a virtual extension and may be restricted to survival without increasing the nonnegative expectations.

Write S_theta(R) for the same-time, same-velocity spatial C^theta seminorm on Q_R^b. Start a characteristic comparison at a point whose spatial and velocity margins to Q_R^b are a fixed multiple of delta. Take h<=c delta and stop when the velocity displacement first reaches c delta. Before that stop the entire spatial path stays inside Q_R^b; the deterministic free endpoint does too. The true stopped receiver is retained. The stop probability is at most C h delta^(-sigma) by V4.

On survival, compare the actual endpoint with (t-h,x-hv,v), first vertically and then spatially. V1, V4 and V5 give

    |f(t,x,v)-f(t-h,x-hv,v)|
       <= C A h^(beta/sigma)
          +C S_theta(R) h^(theta(1+1/sigma))
          +C (H+M delta^(-sigma))h.                (V6)

The exit contribution is bounded by 2M times its probability. The finite-annulus source error e_eta h tends to zero for this fixed pair and duration; all other bounds are uniform in eta. Taking that numerical limit proves V6 without asserting convergence of the processes. Since theta(1+1/sigma)=beta/sigma, both moment terms have exactly the required characteristic exponent.

## 5. The rectangle and an honest local absorption

At the same t,v compare x_0,x_1 in B_r, with ell=|x_1-x_0|. Choose

    h=epsilon ell^(sigma/(1+sigma)),
    w=(x_1-x_0)/h.

The earlier free positions for (x_0,v) and (x_1,v+w) coincide exactly:

    x_1-h(v+w)=x_0-hv.                              (V7)

Use two vertical comparisons, each costing A|w|^beta, and V6 for the two characteristic segments. When |w|<=c delta and h<=c delta, division by ell^theta gives

    |f(t,x_1,v)-f(t,x_0,v)|/ell^theta
       <= C(epsilon^(-beta)+epsilon^(beta/sigma)) A
          +C epsilon^(beta/sigma) S_theta(R)
          +C epsilon (H+M delta^(-sigma)).          (V8)

Here the source term contains ell^((sigma-beta)/(1+sigma))<=1, which explains the condition beta<sigma.

For completeness, with

    kappa=(1+sigma)max(1,1/sigma),

there is c_epsilon>0 such that ell<=c_epsilon delta^kappa ensures both restrictions. For larger ell use 2M ell^(-theta). Since beta<min(1,sigma), the deliberately loose power L=2+sigma bounds every resulting power of delta. Thus for any prescribed a>0, choosing epsilon sufficiently small proves

    S_theta(r) <= a S_theta(R)
                   +C_a (R-r)^(-L)(A+M+H).         (V9)

Take r_n=3/4-2^(-n-2), so r_0=1/2, and choose a<2^(-L-1). Iterate V9. The numerical series sum a^n(r_(n+1)-r_n)^(-L) converges. For the individual fixed classical solution and b<1, S_theta(3/4) is finite, and hence a^n S_theta(r_n) tends to zero. It never enters the structural constant. This proves the spatial part of V2. Repeating with an inner radius 5/8 supplies a spatial buffer for the next step.

## 6. Time and full Euclidean increments

On the fixed smaller patch, V6 now gives

    |f(t,x,v)-f(t-h,x-hv,v)|
                   <=C(A+M+H) h^(beta/sigma).        (V10)

The spatial comparison from x-hv to x costs C(A+M+H)h^theta. Since beta/sigma>theta and h<=1, the fixed-position time increment is bounded by C(A+M+H)h^theta. Large increments use M. The vertical exponent beta is stronger than theta. A three-coordinate triangle inequality gives V2. Finally let b increase to one; no preceding constant depends on b.

## 7. What this implication does not normalize

V2 and VSI establish that a uniform positive vertical exponent would imply the exact target. They do not establish such a vertical exponent. In particular, the following two statements are different:

1. Every actual solution satisfies a structural vertical Holder estimate on the larger cylinder.
2. A countersequence already normalized by a GLOBAL PHASE sharp unit modulus cannot have a sharp pair with equal t and x.

The second does not imply the first without a separate normalization or anchor-selection theorem. A sequence normalized by its vertical seminorm need not have global phase sharp constant one. Even the uniform-small-beta interpolation constant is a fixed C>1, not 1+O(beta). Dividing by C loses the unit sharp gap; adding a height correction of size (C-1)/beta destroys the vanishing or bounded zero-birth height budget.

Choosing an exponentially large spatial weight in the sharp metric can force near-vertical maximizing pairs only at the cost of correspondingly singular barrier/source parameters. No favorable parameter balance is asserted here. The same gate is expressly recorded in VSI6 and its provenance reconciliation. Thus a same-x exclusion for an already joint-sharp family remains a conditional improvement, unless its missing normalization step is separately supplied.
