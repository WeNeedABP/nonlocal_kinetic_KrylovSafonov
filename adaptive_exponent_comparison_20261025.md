# A pressure-controlled comparison of adaptive coherence exponents

Date: 2026-10-25. Author: `/root/uniform_switching`. Status: complete
author-checked auxiliary lemma. It does not prove AT_theta or a density
bound.

Use the actual killed reference laws and pressure budget APC1.2. Choose
the plateau bump psi to be nonincreasing in |z|. For 0<=theta<=theta_0<1/2,
write

    r_theta(m)=r_*(1+m)^(-theta),
    E_theta(t,delta)=int m E_pi⊗pi psi((V-W)/r_theta(m))dx.

Then, uniformly in the spatial smoothing delta and the admissible kernel,

    int_0^T |E_theta2-E_theta1|dt
         <=C_(theta0) |theta2-theta1|,
    0<=theta1,theta2<=theta0.                         (AEC1)

In particular the entire APC admissible range theta<=1/(sigma+2) is covered
for each fixed sigma>0. The constant may depend on sigma, r_*, T and the
initial velocity bound through APC1.2.

For the proof differentiate the smooth radius profile at fixed posterior:

    -partial_theta E_theta
      =int m log(1+m) K_(r_theta) dx,
    K_r=E[-z psi'(z)]>=0,   z=(V-W)/r.

Because -z psi'(z) is bounded and vanishes near zero,

    K_r<=C E|V-W|^2/r^2=2C S/r^2.

Therefore

    |partial_theta E_theta|
      <=C int m(1+m)^(2theta)log(1+m) S dx
      <=C_(theta0) int (m+m^2)S dx.                  (AEC2)

The last elementary bound uses 2theta0<1; for large m,
m^(2theta0-1)log(1+m) is bounded, and for small m the logarithm is harmless.
Integrating in time and then in theta proves AEC1 by the actual pressure
budget. The same argument can be made with difference quotients and Tonelli,
so no uniform pointwise-in-time pressure bound is required.

This supplies a real small-exponent continuity statement for the bounded
coherence functional. It does not control its separate transport and
collision contributions. In particular, a small L1-in-time difference of
bounded entropies does not bound the signed transport integrals in AT_theta:
their collision derivatives can still contain the unknown density-power
source. Differentiating the velocity generator in theta, or transferring
AEC1 directly to AT_theta, would require another argument.
