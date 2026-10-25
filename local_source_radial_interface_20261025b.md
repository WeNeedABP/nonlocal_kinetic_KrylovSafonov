# Fresh local-source interface and the moving radial-label charge

Date: 2026-10-25. Author: `/root/direct_regularization`. Status: source interface inspected; elementary auxiliary calculations self-checked. The exact nonlocal target remains unresolved.

## LSI1. Primary source checks

The primary HTML versions inspected on 2026-10-25 were:

- Hao–Zhang, [arXiv:2609.15534v1](https://arxiv.org/html/2609.15534v1), dated 14 September 2026. Section 2.1, Lemmas 2.3–2.5 and Theorem 2.7, concern kinetic Brownian laws with progressively measurable uniformly elliptic matrix coefficients. Their power-density estimate uses finitely many matrix-valued coefficient labels, Gaussian posterior perspectives, a logarithmic smoothing-scale telescope, and absorption for an exponent sufficiently close to one. This is not a theorem for arbitrary radial jump coefficients.
- Loher–Mooney–Mouhot–Niebel–Silvestre–Zhu, [arXiv:2610.13921v1](https://arxiv.org/html/2610.13921v1), dated 9 October 2026. Section 7 supplies a local second-order adjoint entropy argument using a Gaussian smoothing matrix and a favorable transport commutator. Its finite matrix coefficient representation is essential to the displayed coefficient-information budget; no nonlocal transfer is asserted there.
- Loher–Mooney–Mouhot, [arXiv:2610.03083v1](https://arxiv.org/html/2610.03083v1), dated 2 October 2026. Its first full-dimensional theorem assumes position-independent local diffusion coefficients. The separate one-dimensional autonomous theorem has another additional restriction. These do not supply the unrestricted nonlocal statement.

No theorem in these sources is used here as an unproved nonlocal input. The analogous repository mechanisms and their limitations are in `angular_entropy.md` (especially AE4–5), `dyadic_obstruction.md` (DO1), and `invariant_measure_probe.md` (IM1–3). The source check does not establish novelty of any repository result.

## LSI2. Exact moving-label identity

Let P_h be any probability smoothing semigroup, mu a probability prior, and a_w a bounded measurable family of scalar labels indexed by a nonzero jump increment w. Write

    p_h=P_h mu,  q_(h,w)=P_h(a_w mu),
    R_h(w)=int q_(h,w)^2/p_h.

Assume first that all derivatives and integrals below are finite. Let omega_h(w)dw be a differentiable family of probability measures on jump-label space. Set

    V(h)=int omega_h(w) R_h(w) dw.

For a symmetric convolution generator B, the two-solution identity gives

    -partial_h R_h(w)=F_B(p_h,q_(h,w)/p_h)>=0.

Therefore

    -V'(h)=int omega_h(w) F_B(p_h,q_(h,w)/p_h)dw
            -int partial_h omega_h(w) R_h(w)dw.       (LSI2.1)

The second term is the label-reselection charge. In particular, the fact that V has a bounded range does not bound the first nonnegative term unless that signed charge is also controlled. This remains true for other convex posterior perspectives; a changing index distribution is an additional derivative, not auxiliary smoothing dissipation.

For a normalized scaled density in d jump dimensions,

    omega_h(w)=h^(-d/sigma) omega(w/h^(1/sigma)),

where omega is smooth, nonnegative and supported away from zero,

    partial_h omega_h(w)
      =-(1/(sigma h)) div_w(w omega_h(w)).            (LSI2.2)

Its total variation is O(1/h), while its integral is zero. A radial integration by parts against R_h would require radial information on the original label family; none is supplied by the target. Bounding the charge in absolute value by the label range leaves a nonintegrable logarithmic scale cost.

These equations hold also on any compact h interval by dominated convergence; one can apply them there before taking either small-scale endpoint. They do not differentiate a merely measurable coefficient in w.

## LSI3. The reselection charge is material, including for exponents near one

Use exactly DO1's velocity-circle prior and disjoint shell coefficients. On its j-th shell,

    p_h=1,
    R_h(w)=a0^2+(epsilon^2/2) exp(-2 kappa h n_j^sigma),
    -partial_h R_h(w)=kappa epsilon^2 n_j^sigma
                                 exp(-2 kappa h n_j^sigma).

Here n_j=2^j. On h in [n_j^(-sigma),2 n_j^(-sigma)], the last quantity is at least c/h with c>0 independent of j. If a moving label probability assigns fixed positive mass to this shell on the corresponding interval, the first integral on the right of (LSI2.1) contributes a fixed positive amount per disjoint logarithmic scale interval. Using a sufficiently sparse subsequence of the n_j makes those h intervals disjoint. Thus its integral can grow linearly in the number of retained shells even though V remains between two fixed bounds. The reselection term must compensate that growth up to bounded endpoints.

A concrete smooth moving probability can be obtained by choosing omega in (LSI2.2) supported in a narrow annulus and selecting, for each retained j, a subinterval of h for which its dilated support lies strictly inside DO1's shell. The interval endpoints are fixed positive multiples of n_j^(-sigma), so the same lower bound and linear growth follow. Smooth transitions between these intervals do not change the nonnegative lower bound on their union.

The corresponding power perspective

    R_(h,p)(w)=int q_(h,w)^2/p_h^(2-p),  1<p<2,

is identically R_h(w) in this example because p_h=1. Choosing p-1 small therefore does not remove the N-shell growth for any fixed p>1. A physical-time identity might still cancel it, because this frozen Haar prior is not asserted to remain a solution of the adjoint equation. This calculation refutes only the shortcut that a bounded normalized moving-label potential itself supplies a uniform radial coefficient-information budget.

## Remaining interface

The local source mechanism supplies no full-class closure by itself. Any attempt to use a normalized jump-label distribution must either prove a physical-time cancellation of LSI2.1's reselection charge, establish a label-regularity premise actually implied by the equation, or use a different functional. None of these obligations is discharged here. No counterexample to the requested backward Holder estimate is claimed.

