# A finite-width source experiment avoids the rare-event Fourier loss

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: complete actual-law finite-width estimate. This is a strip
experiment, not a diagonal estimate or an entropy contraction.

## FWF1. Fix the source event before averaging terminal age

Use one global finite Gaussian channel of scale r, below half the
actual lower stable floor. For clarity take the global stable-bound
case and the untruncated Gaussian channel, of rate kappa r^(-sigma).
Set h=a r^sigma. For a source s let E_s require exactly one selected
mark in each of

    (s+h/8,s+h/4],       (s+h/2,s+5h/8],

and no other selected mark in (s,s+h]. Its conditional probability
p(a)=exp(-kappa a)(kappa a/8)^2 is independent of F_s. Select terminal
age tau UNIFORMLY in [3h/4,h], after both selected marks. The selected
event is fixed over this entire terminal-age average.

Let 0<=W_s<=1 be an actual adapted source weight on a fixed interior
band I0, with M=E integral_(I0)W_s ds>0. Keep a future margin of 2h.
Define the normalized original-law experiment

    Q_h(F)=[Mp(a)(h/4)]^(-1)
       E integral_(I0) W_s 1_(E_s)
                    integral_(3h/4)^h F(s,tau,path)d tau ds. (FWF1)

Its source marginal is exactly the W-weighted source divided by M.
Its ordinary terminal occupation is bounded by rho/[Mp(a)], by the
change of variables t=s+tau and discarding source/event indicators.
No new physical path, row, or velocity increment is introduced.

## FWF2. The Gaussian visible/hidden coordinates still work

For the admitted selected times tau_1,tau_2 (absolute physical times)
and terminal t=s+tau, define

    theta_i=(t-tau_i)/h,
    e=(theta_1,theta_2)/|theta|,
    A_t=e_1 G_1+e_2 G_2,
    B_t=-e_2 G_1+e_1 G_2.

Their separated selected windows and terminal-age range give
c_t=e_1-e_2>=c_*>0 uniformly. At each displayed t, A_t and B_t are
independent standard Gaussians conditional on the source history and
selected times. The visible label

    L=(s,t,source history,selected times,A_t)

leaves B_t standard Gaussian and independent. Rotating with the
terminal age is allowed because that age was sampled independently
of the selected Gaussian marks. The exact endpoint identities are

    V_t=V_s+r[(e_1+e_2)A_t+c_t B_t]+U_t,
    X_t=X_s+tau V_s+hr|theta|A_t+R_t.                 (FWF2)

Conditioning the complete selected clock preserves the actual
remaining upper row, so |U_t|/r and |R_t|/(hr) have the same uniform
Ca z^(-sigma) tails as TGI, since tau<=h.

## FWF3. Conditional Fourier estimate with no p(a) loss

For each source s condition on

    G_s=F_s joined with the complete global selected clock.

The entire factor W_s 1_(E_s) is now known and CONSTANT in terminal
age. After subtracting the known selected kinetic path, CFA and kinetic
rescaling give pathwise in G_s

    integral_(s+3h/4)^(s+h)
       |E[exp(i xi.X_t)|G_s]|^2 dt
        <=C h min(1,(|xi|h^(1+1/sigma))^(-2delta)).   (FWF3)

Use a cutoff supported in a slightly wider age interval, possible by
the 2h future margin. Constants are independent of s, source state,
selected clock, and actual row response.

Multiply FWF3 by W_s 1_(E_s), average, and integrate s. Since the
weight is constant over the age integral, its expectation contributes
EXACTLY p(a) E W_s. The normalization in FWF1 cancels both Mp(a) and
the age length h/4. Conditional Jensen for any displayed label
measurable in (s,t,G_s) therefore gives

    integral |E_(Q_h)[exp(i xi.X_t)|L]|^2 d(Q_h)_L
        <=C min(1,(|xi|h^(1+1/sigma))^(-2delta)).     (FWF4)

The label may be the visible L in FWF2, or may additionally retain B_t,
or the complete clock. This is an actual labeled estimate; no nonlinear
entropy is interchanged with averaging. The source and rare-event
normalizations have genuinely cancelled, unlike the fixed-age moving
source bound MSF5.

Subtract the L-measurable center in FWF2 and put Rnorm=R_t/(hr). With
h=a r^sigma, the exact normalized version is

    integral |E_(Q_h)[exp(i zeta.Rnorm)|L]|^2 d(Q_h)_L
         <=C min(1,(|zeta|a^(1/sigma))^(-2delta)).    (FWF5)

This is uniform in both r and the source-event probability. The only
remaining a-dependence is the physical residual scale a^(1/sigma).
For a lower floor only on small marks, use the compact selected channel
and the CPC/CFA small-horizon version; its event probability still
cancels exactly. The Gaussian independence statement then retains the
same radial-truncation qualification as TGI, rather than claiming an
untruncated Gaussian where the physical law forbids it.

## FWF4. Relation to carrier return and the remaining gap

For a fixed a>0, FWF1 has the same source and endpoint domination
bounds used by TGI, uniformly as r tends to zero. Thus its Borel
source/endpoint return argument also applies to this randomized age,
by continuous approximation and a slow a-down-to-zero block diagonal.
In dimension one a terminal carrier on those endpoints would reconstruct
B_t through the exact same velocity identity in FWF2. The independent
Cauchy-observation cap is still C a delta_obs^(-sigma), from its remaining
spatial tail. These observations do not create a new contradiction:
FWF5 controls Fourier frequencies beyond the natural residual scale,
not stability of a rough decoder under coarser independent observation.

Most importantly this experiment averages terminal age over a positive
width. It does not identify its entropy or current with the fixed-age
physical diagonal. FWF pays a stronger SAME-LAW finite-width labeled
Fourier premise; the strip-to-diagonal or strict entropy step remains
an additional mathematical obligation.
