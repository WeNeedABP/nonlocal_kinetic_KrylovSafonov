# A variance-biased pair controls the conditional mean and variance

Date: 2026-11-02. Author: `/root`.
Status: CHECKED algebraic lemma; its application below retains PWM's
moment and actual-observation scope. No pressure trace is inferred.

Let nu be a probability measure with finite fourth moment, mean c and
variance r>0. Define its variance-biased pair probability by

    dB(v,v')=(v-v')^2 nu(dv)nu(dv')/(2r).

Then

    integral (v^2+v'^2) dB >= c^2+2r.                 (VPM1)

To prove this, write Y=V-c, mu_3=E Y^3 and mu_4=E Y^4. Expansion gives

    integral (v^2+v'^2) dB
        =2c^2+2c mu_3/r+mu_4/r+r.

Projection of Y^2 onto the orthogonal span of 1 and Y gives

    mu_4>=r^2+mu_3^2/r.

Consequently the last display is at least

    (c+mu_3/r)^2+c^2+2r,

which proves VPM1. The projection inequality can equivalently be
checked by expanding E[Y^2-r-(mu_3/r)Y]^2>=0.

For physical observation in PPA, multiply VPM1 by pi_e/D_e. Thus the
actual pressure-pair second label moment controls both

    (pi_e/D_e) a_e^2,
    (pi_e/D_e) Var(nu_e),

pointwise up to the displayed factor two. Integrating in the inverse
chart and using PWM gives uniform integrability of the corresponding
pressure-weighted conditional mean and variance whenever the pair
second moments are uniformly integrable. This remains true on chart
regions that collapse in the limit. It does NOT identify a_e with an
ordinary graph value there, and does not make the pressure-weighted
variance tend to zero merely from its unweighted convergence in CPP.
