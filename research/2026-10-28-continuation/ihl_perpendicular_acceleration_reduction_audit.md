# Independent audit of the perpendicular-acceleration reduction

Date: 2026-10-28. Auditor: /root/ihl_audit.
Source: `phase_perpendicular_acceleration_full_target_reduction.md`,
blob a5ee8db523d81d8188c29345e2282685397f9869.
Verdict: NO GAP FOUND in the stated conditional implication.

The assumed two-dimensional class has coefficient arguments
(x_1,v_1,v_2+Nt), with no separate time argument. Selecting the amplitude
a((v_2+Nt)/N,x_1,v_1,w_1) recovers the original time up to v_2/N,
uniformly on the equation cylinder. Evenness in the full increment
(w_1,w_2) follows from evenness of a in w_1. The stable constants are
exactly lambda/c_sigma and Lambda/c_sigma.

The lift F(t,x,v)=g(t,x_1,v_1) preserves the kinetic transport, and
integrating w_2 gives c_sigma |w_1|^{-1-sigma}. The normalization
therefore cancels exactly. The source error is bounded by
C L_a N^{-1}(||g||_infinity+||D_v^2 g||_infinity), using the centered
second difference near zero and boundedness at infinity. Both integrals
converge throughout 0<sigma<2. The Lipschitz amplitude and receiving
Hessian are supplied by the already audited LAR sufficient class;
their sizes need not be structural because N tends to infinity for
each fixed individual g,a.

The map x_2=v_2=0 identifies the entire one-dimensional interior with
an isometric subset of the two-dimensional interior. The lifted
function is bounded and classical on the required bases; it need not
decay in the unused coordinates. The uniform-in-N hypothetical estimate
thus passes directly to the one-dimensional estimate, after which
LAR restores arbitrary Borel amplitudes and the original exterior
convention. LAR's time extension pays t+v_2/N near the temporal edges.

This proves only the advertised reduction. It neither constructs a
counterexample nor proves that arbitrary perpendicular acceleration
admits a uniform estimate. In particular it does not follow from the
aligned quadratic-phase theorem.
