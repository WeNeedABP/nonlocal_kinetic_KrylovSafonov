# Actual spatial Fourier modes gain decay after time averaging

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **AFH**, version 1.
Status: proved actual-law single-frequency estimate; independent audit
not yet completed. This is not a spatial Fourier-block estimate or an
Lp projected occupation theorem.

## 1. Statement and scope

Let (X_t,V_t) be an actual kinetic law on [0,H], with X'=V and an
original predictable increment-even row q_t(w) in [lambda,Lambda]
against nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. The initial probability
law may be arbitrary. No phase density, moment, Markov property, or
coefficient regularity is assumed.

Let beta_0>0 be the scalar velocity small-ball exponent in PTC,
`research/2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`. Fix

    0<beta<min(beta_0,1),       0<t_0<H.

Uniformly in |xi|=N>=1,

    int_(t_0)^H |E exp(-i xi.X_T)|^2 dT
          <=C_(d,sigma,lambda,Lambda,H,t_0,beta)
                                      N^(-beta/(1+sigma)).   (AFH1)

In particular, for every A in L2(t_0,H), the time-weighted spatial
occupation has the pointwise Fourier bound

    |int_(t_0)^H A(T) E exp(-i xi.X_T)dT|
       <=C ||A||_2 N^(-beta/[2(1+sigma)]).           (AFH2)

This gives actual cancellation across the observation horizons of
one fixed physical law. It does not sum over the spatial frequency
shell: that would cost its dimension. PFG's stronger Fourier-block
gain uses a baseline phase-density domination absent here.

## 2. Exact full-row Duhamel identity

Fix kappa>0, structural, and write

    psi(eta)=int [1-cos(eta.w)]nu(dw)
             =c_(d,sigma)|eta|^sigma.

For one fixed T and h=T-s, apply the actual kinetic jump formula to

    exp[-kappa h^(sigma+1)psi(xi)/(sigma+1)]
                  exp[-i xi.(X_s+hV_s)].

The kinetic drift cancels exactly in X_s+(T-s)V_s. Increment evenness
removes the imaginary and symmetric-truncation terms in the expected
jump action. Thus

    rhohat(T,xi)
      =exp[-kappa T^(sigma+1)psi(xi)/(sigma+1)]
                      E exp[-i xi.(X_0+T V_0)]
        +int_0^T ds exp[-kappa h^(sigma+1)psi(xi)/(sigma+1)]
          int nu(dw) [cos(h xi.w)-1]
             E[(q_s(w)-kappa) exp(-i xi.X_s-i h xi.V_s)]. (AFH3)

This identity is for the ACTUAL full row, not a first variation. The
integrand is absolutely dominated, after its mark integration, by
C (h|xi|)^sigma. One may first localize the finite cadlag paths and
apply finite-annulus jump formulas, then remove the stopping and mark
cutoffs by that domination. No velocity first moment is needed.

The same q_s(w) is kept for every future T in AFH3. That chronology is
what makes the following oscillatory averaging legitimate.

## 3. A velocity-energy estimate for the actual coefficient measure

Fix s>=t_0/2, w, and xi=N e. Define the finite complex measure on R

    nu_(s,w,xi)(du)
      =E[(q_s(w)-kappa) exp(-i xi.X_s)
                                      1_(e.V_s in du)].

Its total variation is dominated by C times the ACTUAL scalar velocity
marginal. PTC therefore implies, uniformly in the other parameters,

    I_beta(|nu_(s,w,xi)|)
      :=int int |u-u'|^(-beta) |nu|(du)|nu|(du')
      <=C s^(-beta/sigma)<=C_(t_0).                (AFH4)

For completeness, this follows by the layer-cake formula for
|u-u'|^(-beta), the bound
sup_c P(|e.V_s-c|<=r)<=min(1,C(r/s^(1/sigma))^beta_0),
and beta<beta_0. Large distances use only finite mass.

The one-dimensional Riesz Fourier identity gives

    int_R |nuhat(eta)|^2 |eta|^(beta-1)deta
                                      <=C I_beta(|nu|).      (AFH5)

It follows directly, if desired, by writing |u-u'|^(-beta) as a
positive integral of Gaussian kernels and using their Fourier
transform; finite AFH4 permits passage to the limit. The complex
measure causes no difficulty because the absolute Riesz energy
dominates the resulting sesquilinear form.

Consequently, on every b<=h<=2b,

    int_b^(2b) |nuhat(N h)|^2dh
                         <=C_(t_0) N^(-beta)b^(1-beta).      (AFH6)

Indeed |eta| is between Nb and 2Nb, so the weight in AFH5 can be
removed at that scale. This argument uses no conditional velocity
density given X_s.

## 4. Full marks and the kinetic observation-age sum

First retain only source times s>=t_0/2 in AFH3 and ages h in [b,2b].
Let R_b(T,xi) be that contribution. The mark factor is bounded by

    C min((N b |w|)^2,1),

and the damping factor by exp[-c N^sigma b^(sigma+1)]. Cauchy--Schwarz
in the age interval, the change (T,h) to (s=T-h,h), Minkowski in the
FULL mark integral, and AFH6 give

    ||R_b(.,xi)||_(L2(t_0,H))
      <=C N^(sigma-beta/2) b^(sigma+1-beta/2)
                        exp[-c N^sigma b^(sigma+1)].         (AFH7)

Here the exact stable integral used is

    int min((N b |w|)^2,1)nu(dw)=C (N b)^sigma.

The physical source-time domain may be enlarged to [t_0/2,H] only
after taking the nonnegative square in AFH6. The coefficient measure
stays fixed at that physical s, while h runs along its Fourier ray.

Set b_N=N^(-sigma/(sigma+1)) and sum AFH7 over
b=2^k b_N, k in Z. Its frequency prefactor is
N^(-beta/[2(1+sigma)]), and the remaining factor is

    2^(k(sigma+1-beta/2)) exp[-c 2^(k(sigma+1))].

It is summable in both directions. This proves the stated gain for
the late-source contribution.

For source times s<t_0/2 and terminal T>=t_0, one has h>=t_0/2.
The total variation bound on nu_(s,w,xi), the same full mark integral,
and the stable damping give an exponentially small bound in N^sigma.
The initial reference term in AFH3 has the same property. Combining
the three terms proves AFH1. Cauchy--Schwarz in T gives AFH2.

## 5. What has and has not improved

AFH1 is nonlinear in the sense relevant here: q_s(w) and the law it
generates are the same actual pair throughout. It does not expand
around a constant-row density. Thus it establishes a concrete
observation-horizon cancellation unavailable from one endpoint's
small-ball bound alone.

However its right side is uniform PER FREQUENCY. Integrating over a
d-dimensional shell introduces the shell volume. It yields only
low-order averaged spatial Riesz energies, not an L2 spatial density
or the Lp projected Krylov bound in PSK. PTC already provides other
low-order Riesz-energy consequences; AFH's new information is the
direction-uniform Fourier cancellation of the time-averaged spatial
occupation, not a claim of a stronger small-ball exponent.

The remaining route to a projected occupation estimate would need
a same-law spatial-frequency summation, a mixed phase-energy estimate,
or a dual argument using additional native structure. AFH does not
provide any of those premises.

Source context: PTC is pinned above. PFG v1,
`research/2026-11-14-continuation/notes/projected_first_variation_has_spatial_sobolev_gain.md`,
supplies the related first-variation block calculation. AFH3--7 use
the actual law and replace its baseline velocity Plancherel input by
PTC and the elementary Riesz identity; the loss of the spatial shell
sum is expressly retained.
