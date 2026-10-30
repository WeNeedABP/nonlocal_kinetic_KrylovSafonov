# Independent audit of the positive conditional-entropy current

Date: 2026-10-30. Auditor: /root/fractional_flux.
Source: age_conditional_entropy_positive_current.md, frozen Git blob
6260b0d4883601f40748f32ad2277bac1ed2f1e9.
Verdict: NO_GAP_FOUND in CEP1--6 with the stated second-moment or
entropy-flux integrability premise. No singular divergence trace follows.

## Reconstruction

The phase/base Shannon flux difference is

    int K log(r/q)dy - int(r-q)J dy.

Substituting J=y m-E[Z|base,y]m and
K=y n-E[Z r0|base,y]m, and using the independence and zero mean of
Z, gives precisely the displayed-velocity current of the nonnegative
measure e=N0 a Phi(b/a), plus

    E=-E[Z(r0 log r-r)|observed base].

The terms involving 1 and log q integrate to zero because the centered
noise is independent of the latent sample under both original and
cohort measures. On zero-cohort fibers, e and the full current are zero;
no standalone conditional law is assigned there.

For the error, r0^2<=M r0 gives

    E[r0^2 log^2 r]
       <=M integral m r log^2 r
       <=M[4B/exp(2)+L log^2 M].

Also integral m r^2<=ML. Cauchy--Schwarz with E|Z|^2=BS proves
CEP6 exactly. At R=h^(1/sigma), M=1/h and variance dR^2, its order is
h^(1/sigma-1/2)(1+log(1/h)), integrable against dh/h for every sigma<2.
This bound has no original velocity-moment constant and is uniform
over the optional common base observations.

The revised second-moment premise correctly pays the separate entropy
fluxes. For example

    int |Y| n |log q|
       <=[int |Y|^2 n]^(1/2)
          [int m q log^2 q]^(1/2),

and the latter logarithmic factor has the same cap estimate as above.
The analogous log r factor is also paid. Merely finite unweighted first
moments would not suffice for this decomposition; the revision avoids
that issue, and GMS supplies its stated sufficient condition.

For Gaussian noise, the actual-current identities are
J=y m+R^2 grad m and K=y n+R^2 grad n. The derivative part of the
integrated entropy flux vanishes after integration by parts because
n grad log r=m grad r. The Gaussian integration-by-parts boundary
passage is paid by the cap/logarithmic estimates and the stated moments.

For isotropic FVO, direct differentiation gives

    grad[(R^2+|z|^2)p_R/(d+1)]=-z p_R,
    [(R^2+|z|^2)/(d+1)]p_R=R^2 C_R.

Thus J=y m_R+R^2 grad m_C and similarly for K. Integrating by parts
produces exactly

    E=-R^2 int (n_C-r m_C)grad log r.

The Cauchy/FVO Fourier ratio is (1+R|xi|)^(-1), a positive probability
resolvent, and direct differentiation of
exp(-s|xi|)/s verifies C_R=R int_R^infinity p_s ds/s^2. These are
consistent with the second error formula and do not turn the FVO
observation into a Gaussian one.

## Scope retained

The result is a positive kinetic representation of the conditional
entropy CURRENT, with an age-integrable correction. It controls neither
the divergence against arbitrarily steep singular-carrier cutoffs nor
the sign of a boundary trace. The zero conditional entropy/current on a
whole monokinetic source fiber does not justify restricting a continuity
equation to the singular base component. Those caveats remain essential
for the unrestricted kinetic target.
