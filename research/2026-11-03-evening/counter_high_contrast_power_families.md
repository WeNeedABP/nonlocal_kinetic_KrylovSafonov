# Exact high-contrast power families below the additive spatial exponent

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete written construction; independent audit requested.
Abbreviation: HCP.

This is an actual classical PDE construction under the exact kernel
hypotheses. At suitable fixed high contrast it excludes exponents much
smaller than the additive endpoint sigma/(1+sigma). The contrast grows
as the chosen exponent tends to zero, so this is **not** a fixed-tuple
counterexample to the repository's some-positive-exponent target.

## HCP1. Precise statement and quantifiers

Fix `d>=1`, `0<sigma=2s<2`, and `lambda>0`. Put `q=1+sigma`.
There exist `p_0=p_0(sigma)>0` and `C_*=C_*(d,sigma)<infinity`
such that for every

    0<p<=p_0,       Lambda>=C_*(1+lambda) p^(-(sigma+3)/2),   (HCP1)

there is a family of bounded stationary smooth profiles f_r, measurable
increment-even rows k_r in [lambda,Lambda], and actual forcings h_r,
with

    sup_r [||f_r||_(L^infty(D))+||h_r||_(L^infty(Q))]<infinity,

for which the exact original PDE holds at every point of Q and

    [f_r]_(C^alpha((1/2,1)xB_(1/2)xB_(1/2))) ->infinity     (HCP2)

along a sequence r decreasing to zero whenever `alpha>p/q`.
Every parameter except r is fixed before the family limit. In
particular the coefficient contrast in each displayed family is fixed.

If a structural Holder theorem of the requested type exists, its
admissible exponent at the parameters in (HCP1) therefore cannot exceed
`p/(1+sigma)`. For sufficiently large Lambda this gives the necessary
upper restriction

    alpha <= C_(d,sigma) [(1+lambda)/Lambda]^(2/(sigma+3)),   (HCP3)

with the factor 1/q absorbed into the constant. For lambda=1 this is an
explicit polynomial high-contrast obstruction. It does not establish
an optimal exponent, and the fixed-contrast existence question remains
unresolved.

## HCP2. The complete profile and uniform core estimates

Choose fixed smooth cutoffs chi_x,chi_v between zero and one, equal to
one on B_(1/4), and supported in B_(1/2). Define

    rho_r(x,v)=[|x|^2+(|v|^2+r^2)^q]^(1/(2q)),
    F_r(x,v)=rho_r(x,v)^p sin[log(1/rho_r(x,v))],
    f_r(x,v)=F_r(x,v) chi_x(x) chi_v(v).                    (HCP4)

The radius is smooth for every r>0. The complete profile is globally
smooth, bounded, compactly supported in position and velocity, and
stationary in time. No additional localized bump is inserted. All
receiver values, including outside B_1 in velocity, are these actual
values of f_r.

Write rho=rho_r(x,v). The inherited radius identities, or direct
differentiation, give

    |v|,r<=rho,     |x|<=rho^q,
    |D_v rho|<=1,  |D_v^2 rho|<=C_q/rho,
    |grad_x rho|<=C_q rho^(1-q).                           (HCP5)

The radius is also 1-Lipschitz in v. Indeed, with a=|x|^(1/q),
`rho=||(a,sqrt(|v|^2+r^2))||_(ell^(2q))`; both the square-root
map in v and the change in one component of that norm have Lipschitz
constant one.

We will take `p<=min(1,sigma/2)`. Then the first two radial derivatives
of `u^p sin log(1/u)` are bounded respectively by `C u^(p-1)` and
`C u^(p-2)`, with constants uniform in p. On a core where the cutoffs
are identically one, (HCP5) implies

    |T_r|:=|v.grad_x f_r|<=C_T rho^(p-sigma),
    P_r+N_r<=C_E rho^(p-sigma),                            (HCP6)

where

    P_r=(1/2) integral (delta_w^2 f_r)_+ nu(dw),
    N_r=(1/2) integral (delta_w^2 f_r)_- nu(dw).

The constants depend only on d,sigma and the fixed cutoffs, not on
p or r in the stated range. For completeness, split the curvature
integral at |w|=rho/8. The small part is bounded by
`C rho^(p-2) integral_(|w|<rho/8)|w|^2 nu(dw)`.
For the large part, use

    |f_r(x,v+-w)|<=rho_r(x,v+-w)^p<=(rho+|w|)^p

and `|f_r(x,v)|<=rho^p`. The integral of |w|^(p-d-sigma)
from rho/8 is `C rho^(p-sigma)/(sigma-p)`, uniformly controlled
because p<=sigma/2. The transport estimate uses
`|v| rho^(p-1) rho^(1-q)<=rho^(p-sigma)` exactly.

## HCP3. Both curvature signs have a polynomial lower bound

This is the new part of the construction. It avoids replacing the
full curvature by only its leading receiver term.

Fix once `K_0=256`, and for a chosen p set

    R_p=K_0 p^(-1/2),        delta_p=sqrt(p)/4.

Choose a fixed core radius epsilon_p>0 so small that, whenever

    rho_0(x,v)<epsilon_p,       0<r<epsilon_p/4,

all marks with

    R_p exp(-delta_p) rho <= |w|
                 <= exp(2 pi+delta_p) R_p rho              (HCP7)

have both receivers v+w and v-w in B_(1/4), and x is in B_(1/4).
For example, a sufficiently small structural multiple of R_p^(-1)
works. Indeed `rho_r<=rho_0+r<=5epsilon_p/4`, and the upper
receiving bound is `|v+-w|<=rho+|w|`. The core is fixed after p;
it does not shrink as r decreases.

At each core point, there is a number L_+ in [R_p,exp(2 pi)R_p)
satisfying

    log[1/(L_+ rho)]=pi/2 modulo 2 pi.

There is likewise L_- in the same interval satisfying phase 3 pi/2.
Consider the full-angle annuli

    A_+={w: |log(|w|/(L_+rho))|<delta_p},
    A_-={w: |log(|w|/(L_-rho))|<delta_p}.                    (HCP8)

They are Borel and even in the mark. Their centers can be chosen
measurably by the usual integer-part formula. The proof only uses
the existence of these annuli to bound the actual full P_r,N_r;
the eventual row does not discard the other marks.

For a mark of magnitude |w|=L rho, the complete receiving radii
rho_+=rho_r(x,v+w), rho_-=rho_r(x,v-w) obey

    (L-1)rho<=rho_+,rho_-<=(L+3)rho.                       (HCP9)

The lower bound follows from rho_+>=|v+w| and rho_->=|v-w|.
For the upper bound, the ell^(2q) norm inequality gives

    rho_r(x,v+-w)<=|x|^(1/q)+sqrt(|v+-w|^2+r^2)
                    <=|w|+3rho.

Thus, for L>=8,

    |log[rho_+/(L rho)]|,
    |log[rho_-/(L rho)]| <=4/L.

On either annulus L>=R_p/2, so each actual receiver phase differs
from the selected positive or negative peak by at most

    delta_p+8/R_p <=sqrt(p)/2.                             (HCP10)

Moreover,

    rho_+,rho_->=(R_p/3)rho,
    (rho_+/rho)^p,(rho_-/rho)^p
                         >=1+p log(R_p/3)>=1+4p,           (HCP11)

where K_0=256 and p<=1 were used. On the positive annulus,
`sin(phase)>=1-p/8`; on the negative annulus it is at most
`-(1-p/8)`. Since

    (1+4p)(1-p/8)>=1+3p       for 0<p<=1,

we conclude that both actual receiving values are at least
`(1+3p)rho^p` on A_+, and at most `-(1+3p)rho^p` on A_-.
The true departure value always lies in [-rho^p,rho^p]. Hence

    delta_w^2 f_r>=6p rho^p on A_+,
    delta_w^2 f_r<=-6p rho^p on A_-.                       (HCP12)

No regularization, position, translation, or departure error remains
unaccounted for; (HCP9)--(HCP12) apply to the exact full profile.

With S_d=|S^(d-1)|, the exact stable annular measure is

    nu(A_+)=(S_d/sigma)(L_+rho)^(-sigma)
                    [exp(sigma delta_p)-exp(-sigma delta_p)]
             >=2S_d delta_p (L_+rho)^(-sigma),

and identically for A_-. Combining this with (HCP12) and
L_+,L_-<exp(2 pi)R_p gives

    P_r,N_r >=c_0 p^((sigma+3)/2) rho^(p-sigma),             (HCP13)
    c_0=(3S_d/2) exp(-2 pi sigma) K_0^(-sigma)>0.

The power comes from a margin p, logarithmic annulus width sqrt(p),
and stable rate R_p^(-sigma)=K_0^(-sigma)p^(sigma/2).

## HCP4. One exact admissible row realizes the transport

Let

    M_r^+=Lambda P_r-lambda N_r,
    M_r^-=lambda P_r-Lambda N_r.

By (HCP6) and (HCP13), choosing

    C_* >= max(1,(C_E+C_T)/c_0)

in (HCP1) guarantees, on the entire fixed core,

    M_r^-<=-|T_r|<=T_r<=|T_r|<=M_r^+.                     (HCP14)

The denominator below is strictly positive, and

    theta_r(x,v)=[T_r-M_r^-]/[(Lambda-lambda)(P_r+N_r)]

lies in [0,1]. Define on the core

    k_r(x,v,w)=lambda+(Lambda-lambda)
      [theta_r(x,v) 1_(delta_w^2 f_r>0)
          +(1-theta_r(x,v)) 1_(delta_w^2 f_r<0)],            (HCP15)

with the value lambda at zero curvature. This is Borel and even in w,
with the full bounds lambda<=k_r<=Lambda at every nonzero mark. Its
full generator is exactly

    L_(k_r) f_r=M_r^-+theta_r(M_r^+-M_r^-)=T_r.             (HCP16)

The required original kernel is
`K_r(t,x,v,v')=k_r(x,v,v'-v)|v'-v|^(-d-sigma)`.
There is no source-receiver symmetry assumption and no step moving k
across an integration by parts.

Outside the core, including its boundary, set k_r=lambda and define

    h_r=T_r-L_lambda f_r.

Inside the core set h_r=0. These choices give the exact equation at
all points, with the exterior branch on the core boundary. The
coefficient may jump across that boundary, as the target permits.

## HCP5. Uniform forcing, classical scope, and full exterior values

For each fixed p, the core radius epsilon_p is fixed. Outside that
core, rho_r>=rho_0>=epsilon_p. The local derivatives of the profile
and fixed cutoffs are therefore uniformly bounded as r decreases.
A small-mark Hessian split and the global bounded profile control
L_lambda f_r uniformly there. The same calculation as (HCP6), with
cutoff derivatives included, gives for example a finite bound of the
form

    ||h_r||_infty<=C_(d,sigma)(1+lambda)
                            [1+epsilon_p^(p-sigma)].        (HCP17)

Only finiteness independent of r is needed. The compact cutoffs also
give a uniform profile bound. All principal values are classical;
rho_r is smooth because r>0. No weak existence theorem for the
state-dependent row is used to verify this constructed solution.
The kernel and forcing are Borel, the coefficient floor is never
removed, and every exterior receiver has the actual complete profile
value. No reference-Kato budget is claimed for these rows.

One can divide f_r and h_r by their fixed-in-r data bound if a family
with data norm at most one is desired. The row does not change under
this amplitude normalization. The eventual exponent failure below is
unchanged by that one fixed factor.

## HCP6. The small spatial exponent is attained at explicit interior pairs

Let

    tau_q=log(2)/(2q),       a_q=exp(tau_q)=2^(1/(2q)).

Choose p_0 no larger than min(1,sigma/2) and also small enough that

    exp(p_0 tau_q) cos(tau_q) <= [1+cos(tau_q)]/2 <1.        (HCP18)

Such a strictly positive p_0 exists. Take the sequence

    r_n=exp[-pi/2-2 pi n]

after discarding finitely many terms so r_n<epsilon_p/4. At t=3/4,
v=0, and the two positions 0 and r_n^q e_1, the cutoffs equal one and
the two radii are exactly r_n and a_q r_n. Consequently

    f_(r_n)(3/4,0,0)=r_n^p,
    f_(r_n)(3/4,r_n^q e_1,0)
                   =r_n^p exp(p tau_q) cos(tau_q).

Their absolute difference is at least

    [(1-cos(tau_q))/2] r_n^p,                              (HCP19)

and their Euclidean separation is r_n^q. Thus every alpha>p/q has
Holder quotient bounded below by a fixed positive multiple of
`r_n^(p-q alpha)`, which tends to infinity. The normalized forcing
and exterior data remain bounded by HCP5. This proves HCP2 and the
necessary exponent restriction HCP3.

## HCP7. Relation to the target and to the earlier constructions

The exact fixed-tuple target asks whether at least one positive
structural exponent survives. HCP supplies, for each chosen small p,
one fixed sufficiently large contrast at which exponents above p/q
fail. Sending p to zero simultaneously sends the required contrast to
infinity. Therefore this does not refute the exact quantifier order.

The prior KRL families at each fixed power-Kato budget approach the
additive endpoint with subpower corrections. HCP instead uses a true
smaller power and exact positive/negative full-curvature interpolation.
The annular geometry in HCP3 is a different operation from omitting a
departure term or extending an unaudited theta-dependent asymptotic.
FSO's positive fixed-contrast slope obstruction is consistent with the
contrast divergence in HCP1.

What remains for a fixed-contrast disproof is a profile mechanism whose
curvature/transport feasibility persists as its effective exponent
decreases to zero without changing lambda,Lambda or the data norm.
This construction does not have that property. Conversely it does not
supply the uniform positive-exponent proof for arbitrary rows.

## Sources and audit scope

The smooth kinetic radius and the original endpoint template were
recovered from KRL,
`../2026-11-03-window/communication_kinetic_radius_sharp_modulus_lower.md`,
blob `8b43eac7a29746953277599d9d362edb363e58a1`.
All new curvature signs, constants, row realization, classical
verification, normalization and exponent quantifiers are proved above.
No external literature assertion is load-bearing. Independent audit
is requested before assigning checked status to this construction.
