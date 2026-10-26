# Spatial tiling defeats the global pair-log interpolation repair

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: auxiliary instantaneous obstruction, building on FQM. Independent
review requested. No time-integrated actual-law or target counterexample
is claimed.

## TQG1. Internal field and a smooth staircase of velocity centers

Fix 0<sigma<1 and all profiles in FQM1–4. Let pi_N(theta,u) be its
unscaled centered three-branch field, periodic in theta with period 2pi,
with narrow component width 1/N. Write D=bar f-f_min and choose

    1/(1+sigma)<kappa<D,       r=N^(-kappa).

Let K be an even integer comparable to log N. Construct a smooth periodic
function V_K(a) with values in [1,2], satisfying the following properties:

* Its derivative is uniformly bounded independently of K.
* It differs by at most C/K from a fixed triangular wave V_0 whose two
  monotone sides have slopes of fixed nonzero magnitude.
* On every cell of length 2pi/K it is constant on a neighborhood of the
  rescaled internal interval I from FQM. These plateau values increase in
  steps comparable to 1/K on the first half-circle and decrease on the
  second half-circle.

For an explicit construction, choose one fixed smooth transition profile
on a unit cell, constant on the prescribed internal I-neighborhood and
flat near its endpoints, rising from 0 to 1 elsewhere. Scale its vertical
increment by 2/K and its horizontal cell size by 2pi/K, and use the
opposite transition on the descending half-circle. Endpoint flatness
gives a smooth periodic concatenation and the derivative bound. Changing
the phase origin if necessary puts I strictly inside each plateau.

Define the total posterior by two equal mirror translates:

    rho_a^N(v)= (1/(2r)) pi_N(Ka,(v-V_K(a))/r)
                         +(1/(2r)) pi_N(Ka,(v+V_K(a))/r). (TQG1.1)

Every row has mass one and mean zero, because the internal mean is zero.
All velocities lie in one fixed compact interval, and all positive moments
are uniformly bounded. The field is smooth for each N.

## TQG2. The selected negative potential still grows logarithmically

Let U_rho=L_rho/pi+H_aF_rho, with the same full zero-mode normalization as
FQB/FQM. Take an observer a with theta=Ka in I, and a point in the central
component of either mirror cluster. In the corresponding local a-neighborhood
of radius d/K, V_K is constant and theta changes by K(c-a). Therefore the
Hilbert calculation in FQM2 applies after this spatial change of variables.
Each mirror cluster has weight one half. The other cluster's local CDF is
constant, and its logarithmic interaction stays bounded because the two
clusters are separated by at least 2-O(r).

Outside the local radius d/K, the absolute Hilbert-kernel integral is
O(1+log K). Thus, uniformly on the selected central components,

    U_rho(a,plus_or_minus V_K(a)+r[B(Ka)+z/N])
       = [kappa+f(NKa)-bar f]log N/(2pi)+O(1+log K). (TQG2.1)

Here z ranges over the fixed support of g. The local logarithm gains
(1/2)log(1/r), rather than log(1/r), because only the same mirror cluster
shrinks; its other-cluster logarithm is bounded. This fixes the factor
one half in TQG2.1.

The set of a with Ka in I and NKa mod 2pi in the low plateau J has a
fixed positive limiting measure. On it the coefficient is
(kappa-D)/(2pi)<0. Its two selected central components together carry
posterior mass f_min. Since log K=o(log N),

    integral_a integral_v rho_a^N(v)(U_rho)_-(a,v)dv da
                                       >=c log N-C log K-C -->infinity.
                                                               (TQG2.2)

## TQG3. The global velocity pair-log stays bounded

Let rho_bar^N be the global velocity probability marginal. Every sampled
velocity differs by at most C r from plus or minus V_K(a). The fixed
triangular wave has the uniform sublevel estimate

    measure{a: |V_0(a)-v|<=h}<=C h

for 0<h<=1 (with a harmless enlarged constant at the endpoints). The
uniform staircase error therefore implies

    sup_v rho_bar^N((v-delta,v+delta))
                           <=C(delta+r+1/K)<=C(delta+1/K),      (TQG3.1)

for large N. Independently, each row density in TQG1.1 is at most C N/r,
so the global density has the same bound. Thus the small-ball probability
for two independent global velocities is at most

    C min(N delta/r, delta+1/K).

Layer-cake for log_+(1/|V-W|), split at delta_0=r/(NK), gives

    G(rho_bar^N)
       <=C integral_0^delta_0 (N delta/r)d delta/delta
              +C integral_delta_0^1 (delta+1/K)d delta/delta
       <=C+C log(NK/r)/K<=C.                          (TQG3.2)

No replacement by a discrete atomic marginal is made; the finite bump
width is retained in the short-distance part of this calculation.

## TQG4. The favorable shape energy is uniformly bounded

Let P_N(theta,xi) be the internal Fourier transform from FQM3. The total
velocity transform is exactly

    R_N(a,xi)=cos(xi V_K(a)) P_N(Ka,r xi).          (TQG4.1)

Both factors have modulus at most one. The periodic fractional product
inequality, obtained directly from the difference-quotient seminorm, gives

    ||D_a^(1/2) R_N||_2^2
       <=2||D_a^(1/2)cos(xi V_K)||_2^2
                         +2||D_a^(1/2)P_N(Ka,r xi)||_2^2.

For the first term, uniform bounds on V_K and V_K' imply the interpolation
bounds C|xi|^4 for |xi|<=1 and C|xi| for |xi|>=1. Multiplying by
|xi|^(-2-sigma) and integrating is finite, uniformly in K, because sigma>0.
For the second term, spatial repetition multiplies the H^(1/2) seminorm
squared by K, and velocity rescaling multiplies its integrated weight by
r^(1+sigma). FQM3 bounded the full seminorm sum, before inserting the
quadrant bracket, by C N. Therefore

    D_sigma(rho^N)<=C+C K r^(1+sigma)N<=C,          (TQG4.2)

since kappa(1+sigma)>1 and K is comparable to log N. The fixed mirror
translation term is essential here: it has bounded shape cost, even
though it keeps the global velocity marginal spread out.

## TQG5. Exact consequence and remaining scope

The sequence has fixed row mass, exactly zero row mean, uniformly bounded
velocity moments, uniformly bounded global velocity pair-log, and uniformly
bounded favorable shape energy, but TQG2.2 diverges. Consequently the
proposed GPL4 estimate

    integral rho(U_full)_-
           <=eta D_sigma(rho)+C_eta[1+M+M2+G(rho_bar)]

cannot hold on this smooth class, for any constants depending only on the
displayed fixed quantities. GPL1–3's actual global time budget remains
valid; this shows that it does not, by itself and shape energy, control
the spatially selected negative potential.

The argument still concerns snapshots. It does not show that these states
can persist or be regenerated for sufficient physical time under one
admissible actual coefficient rule. Any attempted time-integrated repair
must account for the age and replacement of the locally narrow clusters.
