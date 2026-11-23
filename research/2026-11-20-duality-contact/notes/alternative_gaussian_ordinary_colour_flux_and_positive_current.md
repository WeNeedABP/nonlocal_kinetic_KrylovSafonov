# GFC35 — Ordinary Gaussian colour-flux derivatives and a positive full observed current

20 November 2026. Author: /root/duality_alternative.
New scoped calculation; independent audit requested. The exact unrestricted
target is unchanged and open.

This builds on SFM35 (cf32df9ddcd9239de485f8940848088c959eabf6),
AFV35 (98b0ad988d3067d5c6462ea705ff83bdb84d5929), and VPR35
(fb8de88f582eeda59ff1ae208e0cf06c536c5f81). The earlier NCC34
(d6dab477799722eef0ca5d54075e8f8f1b171c90) controls a normalized
coefficient covariance gradient and explicitly leaves its common density
score. Here that score is retained inside the derivative of the
UNNORMALIZED matrix covariance. Gaussian shift moments give a risk-power
estimate for the whole derivative, for the actual moving cutoff r=e.
No pointwise upper Gaussian coefficient bound is assumed.

## GFC1. One original source, the exact segment matrix, and its moments

Fix a finite nonnegative source measure mu of mass M>0. A source xi may
include phase z=(x,v) and predictable history. Let 0<=g(xi)<=1 be a bounded
source tag. Its original increment-even row obeys

    lambda <= k_xi(w) <= Lambda,
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2,
    beta=2-sigma.

All statements below condition on this SAME source measure. Let rho_e be
the centered phase Gaussian with covariance

    Sigma_e=e² [[a h² I,b h I],[b h I,c I]],    h=e^sigma,  (G1)

with the fixed SFM35 shape: c=1, b=-B<0, a sufficiently large. In
particular Sigma_e is positive and

    |Sigma_e^(-1/2)(0,w)| <= C |w|/e.                     (G2)

Velocity-only Gaussians are also allowed in GFC1--GFC3. Write

    P(y)=integral rho_e(y-z)mu(dxi),
    b_g(y)=E[g|y],
    V(y)=Var(g|y),       V_e=integral P(y)V(y)dy.          (G3)

The notation b_g is unrelated to the fixed cross-covariance parameter b
in (G1). The conditional law in (G3) has density rho_e(y-z)/P(y)
relative to mu. Since the Gaussian is strictly positive, P>0.

Let J_v w=(0,w). The exact original small-mark matrix and its tagged
version are

    M_e(y)=integral mu(dxi) integral_(|w|<=e) k_xi(w) ww^T
             integral_0^1(1-r)rho_e(y-z-J_v r w)dr nu(dw),
    M_g,e(y)=the same expression with g(xi)mu(dxi).       (G4)

SFM35 proves that div_v div_v M_e is precisely the observed original
|w|<=e operator, with no Taylor remainder.

Define a matrix a_e(y,xi) by

    a_e=e^(-beta) integral_(|w|<=e) k_xi(w) ww^T
             integral_0^1(1-r)
                rho_e(y-z-J_v r w)/rho_e(y-z) dr nu(dw). (G5)

Thus M_e=e^beta P E[a_e|y]. Put

    N=Sigma_e^(-1/2)(y-z),
    d_r,w=Sigma_e^(-1/2)J_v r w,
    D=Sigma_e^(1/2) grad_y.                              (G6)

The Gaussian ratio in (G5) is exactly
exp(N dot d_r,w-|d_r,w|²/2), and its D derivative is that ratio times
d_r,w. On |w|<=e, (G2) bounds |d_r,w| by a structural constant.

For every finite q>=1,

    integral mu(dxi) integral rho_e(y-z)
       [ |a_e|^q + |D a_e|^q + |N|^q ]dy <= C_q M.       (G7)

Products with any fixed polynomial in N obey the analogous estimate.
To check this, normalize the finite positive measure
e^(-beta)|w|²(1-r)1_(|w|<=e)nu(dw)dr. Its mass is structural.
Jensen reduces each matrix entry and each derivative to Gaussian
moments of exp(N dot d-|d|²/2), with |d|<=C. These are bounded by
exp(C_q). Polynomial Gaussian moments with the same shift are finite.
The upper row bound is the only coefficient input in (G7).

There is no source derivative and no source moment assumption.
For a general finite mu, all differentiation and integrability
statements follow first for finite source/mark cutoffs, then by the
Gaussian moment bounds and dominated convergence. The normalized
coefficient a_e need not be pointwise bounded.

## GFC2. Exact derivative of the ordinary coloured flux

Let

    A(y)=E[a_e|y],
    C_e(y)=M_g,e(y)-b_g(y)M_e(y)
          =e^beta P(y)E[a_e(g-b_g)|y].                   (G8)

For each output coordinate ell, let
s_ell=partial_ell log rho_e(y-z). Direct differentiation gives

    partial_ell C_e/(e^beta P)
       =E[(g-b_g)
              {partial_ell a_e+(a_e-A)s_ell}|y].         (G9)

Indeed, differentiating the integral in (G8) contributes
E[(g-b_g)(partial a_e+a_e s)], while differentiating b_g contributes
-A partial b_g; and partial b_g=E[(g-b_g)s|y].
In scaled coordinates D log rho_e=-N, hence

    D C_e/(e^beta P)
       =E[(g-b_g){D a_e-(a_e-A) tensor N}|y].            (G10)

This is the derivative of C_e, divided afterwards by P.
It is NOT the derivative of C_e/P. No common density-score term has
been removed.

Set
H(y)=E[|D a_e-(a_e-A) tensor N|²|y]. Conditional Cauchy--Schwarz
and (G7) give

    |D C_e|²/(e^(2beta)P²) <= V H,
    integral P H^q <= C_q M     for every finite q>=1.   (G11)

For the second assertion, Jensen handles D a_e. For the remaining
term use |a_e-A|^(2q)<=C_q(|a_e|^(2q)+|A|^(2q)).
The first part is a mixed Gaussian moment from (G7). For the second,

    integral P |A|^(2q) E[|N|^(2q)|y]
       <= (integral P |A|^(4q))^(1/2)
          (integral P E[|N|^(2q)|y]^2)^(1/2)
       <= C_q M.

Thus the product of two posterior expectations does not require an
unproved independence assertion.

For any fixed 0<theta<1, take q=1/(1-theta)>1. Since 0<=V<=1,
weighted Hölder applied to (G11) yields

    integral |D C_e|²/P
       <= C_theta e^(2beta) M^(1-theta) V_e^theta.        (G12)

The same proof without derivatives gives

    integral |C_e|²/P
       <= C_theta e^(2beta) M^(1-theta) V_e^theta.        (G13)

Using (G2) to recover ordinary vertical derivatives,

    integral |div_v C_e|²/P
       <= C_theta e^(2beta-2) M^(1-theta) V_e^theta.      (G14)

Here div_v C_e is the vector with components
sum_j partial_vj (C_e)_ij. Frobenius norms absorb dimension constants.
Constants may grow as theta approaches 1. No theta=1 endpoint and
no uniform pointwise coefficient upper bound are asserted.

## GFC3. Positive small-mark kinetic Brier current

For binary passive tags i=0,1, let mu_i be the two parts of mu and let
P_i, M_i be their observed densities and segment matrices. Then
b_g=P_1/P. The physical Gaussian transport commutator and the actual
small marks have matrix FLUXES

    mathsf G_i =
       [[-b e²h P_i I, -(c/2)e² P_i I],
        [-(c/2)e² P_i I, M_i]],                         (G15)
    mathsf G=mathsf G_0+mathsf G_1.

These are fluxes, not diffusion coefficients. SFM35 proves, for the
fixed choice of Gaussian shape,

    mathsf G >= kappa e^beta P diag(h² I,I).             (G16)

The colour covariance of (G15) has only a vv block:

    mathsf G_1-b_g mathsf G =
       [[0,0],[0,C_e]].                                  (G17)

All spatial and mixed Gaussian transport blocks are exactly proportional
to the corresponding P_i; their common part has not been approximated.

Let T_0=b_g² and T_1=(1-b_g)². The small-mark plus exact Gaussian
transport contribution to the integrated Brier current is

    J_small=sum_i integral mathsf G_i : D² T_i
       =2 integral grad b_g^T mathsf G grad b_g
          -2 integral C_e:D²_vv b_g
       =2 integral grad b_g^T mathsf G grad b_g
          +2 integral div_v C_e dot grad_v b_g.          (G18)

Therefore (G14), (G16), and Young's inequality give

    J_small >= integral grad b_g^T mathsf G grad b_g
          -C_theta e^(-sigma) M^(1-theta) V_e^theta.     (G19)

The scale is exact: e^(-beta)e^(2beta-2)=e^(-sigma).

The integrations by parts can be justified on expanding output balls.
Gaussian conditional-noise moment bounds give finite weighted moments
of grad b_g, D²b_g, a_e, and C_e at each fixed e. In particular
integral |C_e||grad b_g| is finite, so the cutoff-gradient error
vanishes. No moment of the unobserved phase z is needed.

For a general bounded passive tag g, the same computation uses
the conditional squared-error loss (g-b_g(y))² and the weighted flux
M_g,e. Its derivative in the observed prediction is the same, so
(G18)--(G19) remain valid with V_e from (G3). If g is a physical
space-time field rather than a passive tag, its actual tagged
source/current must be retained; (G19) alone is then only the
displayed flux calculation.

## GFC4. The original large marks retain a positive jump current

The original marks |w|>e are not dropped. Define, at each output y,

    A(y,w)=E[k_xi(w)|y],
    c_g(y,w)=E[k_xi(w)(g-b_g(y))|y].                      (G20)

Both quantities use the unshifted original source posterior. Put
delta_w b_g(y)=b_g(y+J_v w)-b_g(y).
The exact observed large-mark Brier current is

    J_large = integral P(y) integral_(|w|>e)
       [ A(y,w)|delta_w b_g|²
           -2 c_g(y,w)delta_w b_g ]nu(dw)dy.             (G21)

This follows by expanding
(b_g(y+J_vw)-g)²-(b_g(y)-g)² before taking the original
source conditional expectation. In particular no receiving row and
no receiving posterior odds replace the original source row.

Since A>=lambda and |c_g|²<=Lambda² V(y),

    J_large >= (lambda/2) integral P(y)
                   integral_(|w|>e)|delta_w b_g|²nu(dw)dy
                   -C e^(-sigma)V_e.                   (G22)

The entire large-mark tail is finite for each e because the prediction
is bounded and integral_(|w|>e)nu=C e^(-sigma).

Combining (G19) and (G22), and using V_e<=M, gives the main estimate

    J_full >= integral grad b_g^T mathsf G grad b_g
       +(lambda/2) integral P integral_(|w|>e)
                                      |delta_w b_g|²nu(dw)
       -C_theta e^(-sigma) M^(1-theta) V_e^theta.         (G23)

Here J_full is the actual full observed collision current plus the
EXACT Gaussian transport commutator. Original physical births,
killing, exterior exits, and nonpassive tag sources remain their
actual additional terms. The estimate holds even if the two passive
cohorts originally have different elliptic rows: their rows are
retained as part of xi in the single conditional calculation.

## GFC5. Payments that are valid, and the remaining interface

For velocity-only observation, VPR35 gives on the original source law

    V_e<=C e^sigma E_g,
    E_g=integral mu(dxi) integral
                 |g(t,x,v+w)-g(t,x,v)|²k_xi(w)nu(dw),    (G24)

when the tag is the indicated original physical field. Consequently
(G12)--(G14) are source-paid. In the natural auxiliary-age measure
dh=sigma e^(sigma-1)de, their negative-current scale obeys

    integral_(0<e<epsilon_*) e^(-sigma)
                    M^(1-theta)V_e^theta dh
       <= C_theta M^(1-theta) E_g^theta
                                  epsilon_*^(sigma theta). (G25)

The full-phase positivity (G16) is NOT asserted for a velocity-only
observation. Equation (G25) then pays the ordinary covariance bound
or a velocity elliptic current, not a nonexistent positive kinetic
matrix.

For the full kinetic Gaussian, suppose binary source supports have
same-time phase separation at least Delta>0, and 0<e<=1. A nearest-
support classifier and the Gaussian tail give

    V_e <= C M exp(-Delta²/(C e²)).                       (G26)

The maximal covariance eigenvalue in (G1) is at most C e², so this
Euclidean bound is valid despite the smaller spatial scale.
The segment coefficient is still treated exactly through (G5).
Equations (G23) and (G26) give a genuinely positive full kinetic
current up to an exponentially small remainder. Its all-age debit is

    <=C_theta M integral_0^epsilon_*
                  exp(-theta Delta²/(C e²))de/e <infinity, (G27)

and tends to zero exponentially for epsilon_* much smaller than Delta.
PSG35 supplies (G26) for genuine native contact priors. FHK34 supplies
fixed-height separated LIVE original cohorts, provided all their
actual killing and source terms remain in the physical identity.
No high-height source is silently included in (G26).

For a full-phase original source without an independently paid joint
observation risk, (G24) cannot be used after adding spatial blur.
Also, at a fixed coarse age band the risk need not vanish with the
native alpha parameter. The fixed-band FHK34/BHK34 constrained
current lower bound is therefore not proved by (G23).
The real source constraint and endpoint/killing payments remain.

The new supported result is the ordinary coloured flux-divergence
estimate (G14), followed by the positive full observed current (G23).
It improves the Gaussian covariance resource without claiming a
uniform adjoint density estimate, an original communication theorem,
or any Hölder exponent for the target.
