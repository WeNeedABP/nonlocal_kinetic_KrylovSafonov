# Primary-source interface check: local rough kinetic estimates

Date checked: 2026-11-04. Author: /root/kinetic_regularization.
Status: source-scope check; no new Hölder theorem for the repository target.

The source search was directed at a specific possible bridge: whether a
recent rough-coefficient kinetic Krylov/ABP theorem already covers the full
increment-even stable jump operator, or can be applied after an exact
bounded-jump observation-to-diffusion transformation.

1. Zimo Hao and Xicheng Zhang, *Harnack estimates for nondivergence kinetic
   equations*, arXiv:2609.15534v1, 14 September 2026.
   Primary text: https://arxiv.org/html/2609.15534v1.
   Theorem 1.1 concerns the local second-order velocity operator
   a:D_v^2, with bounded Borel uniformly elliptic a and bounded lower-order
   terms. Section 2.1 and Theorem 2.8 concern actual continuous kinetic Itô
   processes with progressively measurable uniformly elliptic covariance.
   Formula (1.7) is an L^q occupation-density estimate with q>1. A jump law
   is not within these hypotheses merely because its quadratic variation
   is elliptic. An independently proved exact diffusion realization of an
   observed law could meet this interface. Initial random probability
   distributions can be handled by conditioning and integrating the
   point-start estimate; that extension is an elementary adaptation.

2. Amélie Loher, Connor Mooney, Clément Mouhot, Lukas Niebel, Luis Silvestre
   and Yuzhe Zhu, *An Aleksandrov estimate for kinetic equations with rough
   coefficients*, arXiv:2610.13921v1, 9 October 2026.
   Primary text: https://arxiv.org/html/2610.13921v1.
   Theorem 1.1 and equation (1) likewise concern local second-order velocity
   diffusion. The introduction explains the adjoint entropy mechanism and
   its role in a kinetic ABP substitute. It does not state the arbitrary
   nonlocal increment-even theorem needed here.

3. Haojie Hou and Xicheng Zhang, *Heat kernel estimates for nonlocal kinetic
   operators*, arXiv:2410.18614v2, 4 December 2024.
   Primary text: https://arxiv.org/html/2410.18614v2.
   Section 1.1 fixes a measurable mark kernel kappa:R^d->(0,infinity) and
   constructs an additive Lévy process. Thus its explicit kinetic heat
   kernel is not a theorem for arbitrary (t,x,v)-dependent rows.

These scope checks agree with the inherited repository source distinctions.
A November 4 primary-source search did not recover a theorem matching all
of the unrestricted target hypotheses. Failure to find one is not evidence
that no such result exists, and is not used as a mathematical conclusion.
