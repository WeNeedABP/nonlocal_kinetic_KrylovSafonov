# Small average hidden spatial information does not approximate the exact velocity-latch reduction

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Status: proved scoped counterexample to a uniform approximate-information extension of NHL. It is not a fixed-horizon compact-target counterexample.

Inputs: `spatial_to_velocity_full_kernel_write_20261026b.md`, frozen `8ffe8ae0b42bb625c41d5dd6ddc4844e228ff194` (XVW), and `no_hidden_spatial_information_velocity_latch_20261026b.md`, frozen `19225caf6a6e55c483e69ec9c7370b9d3d3f9077` (NHL).

## AVS1. One unchanged full kernel through the write and read

Use the XVW spatially gated kernel, with initial positions 0 and a_N and the same initial velocity zero. Use this SAME coefficient throughout a write of duration tau_N and a subsequent read of duration T_N. Let

    a_N=N^(-1),
    T_N=a_N^(2sigma/(1+sigma)),
    tau_N=T_N^2,

and choose the microperiod so that `gamma tau_N rho_N^(-sigma)>=2log N`. The N-shell invariant codes and their shifted branch use the same fixed ellipticity bounds as before. All jump sizes remain present; no clock event is conditioned upon.

For every physical age `r in [tau_N,tau_N+T_N]`, the auxiliary branch mixing error is at most `2/N^2`. The actual single-kernel spatial selector remains correct except with probability at most

    C(tau_N+T_N)^(1+sigma)a_N^(-sigma)=O(a_N^sigma).

Hence one fixed velocity decoder has classification error at most

    e_N=C/N+2/N^2+C a_N^sigma ->0                 (AVS1.1)

uniformly throughout the read. In particular

    inf_read TV(mu_0(r),mu_1(r))>=1-2e_N ->1,
    tau_N/T_N=T_N ->0.                            (AVS1.2)

This is a genuine same-kernel actual-law example. It retains the initial label in position while continually writing it into very fine velocity statistics. The initial spatial separation tends to zero, but the entire read horizon also shrinks.

## AVS2. Both common approximate-independence defects nevertheless vanish

Give the two initial labels equal probability and denote the binary label by I. For every read age r, the velocity decoder in AVS1 has error at most e_N. The binary entropy bound therefore gives

    I(I;X_r | V_r)
       <=H(I | V_r)<=h_binary(e_N) ->0,           (AVS2.1)

uniformly in r. This uses only the elementary binary Fano inequality and does not require densities or finite differential entropy for X or V.

A total-variation version also vanishes. Define

    D_r=E_(V_r) TV(Law(I,X_r | V_r),
                   Law(I | V_r) tensor Law(X_r | V_r)).

For a fixed velocity fiber let `pi=P(I=1|V_r)` and let alpha_0,alpha_1 be its two conditional spatial laws. Their mixture is alpha. Direct expansion gives

    TV(Law(I,X|V),Law(I|V) tensor Law(X|V))
       =2pi(1-pi) TV(alpha_0,alpha_1)
       <=2 min(pi,1-pi).

Integrating and using the velocity Bayes error yields

    sup_read D_r<=2e_N ->0.                        (AVS2.2)

Thus both defects tend to zero even though the spatial coordinate is still used by the actual coefficient to sustain the velocity code. These average defects are small because velocity already reveals the label with high probability; they do not say that the conditional spatial laws agree on the rare velocity fibers where both labels remain plausible.

## AVS3. Precise exclusion and retained scope

There cannot be structural constants C,beta>0 and a modulus `omega(z)->0` as `z->0` such that, for every same-kernel write/read experiment in NHL's full class,

    TV(mu_0(tau+T),mu_1(tau+T))
       <=C(tau/T)^beta
          +omega(sup_read I(I;X_r|V_r)),           (AVS3.1)

nor the analogous statement with the average conditional-TV defect D_r. Equations (AVS1.2), (AVS2.1) and (AVS2.2) contradict either inequality. A bound with additional time-scale-dependent or geometric inputs is not excluded.

For each finite construction, smoothing the terminal velocity decoder and taking its genuine backward semigroup predictor gives a bounded classical zero-source solution on this short combined horizon, by XVW3. Its initial values are near opposite endpoints and its original energy is small. This does not give a fixed positive interior time buffer: `T_N+tau_N->0`, while `a_N/(T_N+tau_N)^(1+1/sigma)->infinity`. Equivalently, kinetic rescaling can fix the read time but sends the initial spatial separation outside every fixed compact. No violation of the exact interior Hölder target is claimed.

The exact conditional-independence assumption in NHL remains valid and meaningful. This example shows that replacing it by either of the displayed small average information defects requires a new quantitative mechanism; a cutoff-uniform perturbative replacement does not follow merely from the defect tending to zero.
