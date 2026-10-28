# Independent audit of the finite-jump entropy layer

Date: 2026-10-28. Auditor: `/root/source_geometry/anomaly_audit`.

**Verdict: NO_GAP_FOUND** in the exact law/source formulas, the compact
rescaled density and derivative asymptotics, the triangular limiting
profile, and the logarithmic entropy and relative-moment lower bounds
of `source_branching_entropy_layer.md` at final reviewed Git blob hash
`839288c098831b3cf7188fa8859eedc91abe36f8`.

The initially supplied blob was
`94234eb2dc97cc1cef326a599c6879ef50741ff3`. Its final BEL4 sentence called
the delta^(1-p) rate an Lp norm rate. I reported that terminology/rate
issue; the author corrected it to the pth moment rate, with the norm
rate delta^((1-p)/p). I checked that correction and the final hash above.
No theorem-file edit was made by this auditor.

This verdict is an independent analytic reconstruction, not formal proof
certification. The law is a finite-jump diagnostic with no persistent
stable lower bound. Nothing here establishes the unrestricted Holder
target or a counterexample to it.

## 1. The law and triangular source

The martingale assertion uses the natural filtration of the observed
branching process: the sign S is not revealed before the jump. With
that convention, a waiting particle's future signed velocity has
conditional mean zero, while a particle that already jumped keeps its
velocity. If S were placed in the initial sigma-field, the martingale
assertion would instead fail; such an enlargement is neither needed
nor asserted for the diagnostic law.

The full predictable jump compensator is

    1_(t<tau) (q/2) [delta_1(dw)+delta_(-1)(dw)] dt.

The deterministic-time waiting mass is a=e^(-qt). A positive moving
particle at x in (0,t) jumped at tau=t-x, so its spatial density is
`(q/2)e^(-q(t-x))=c(t)e^(qx)`; the negative density follows by reflection.
These are exactly BEL1's three populations. The identity V=b(X) holds
apart from the single jump instant, which has zero occupation time.

The waiting population therefore produces

    c(t)[eta(1)+eta(-1)-2eta(0)] dt delta_0(dx).

Taylor's formula on the two unit segments gives

    eta(1)+eta(-1)-2eta(0)
      = integral_0^1 (1-xi)eta''(xi) dxi
        +integral_(-1)^0 (1+xi)eta''(xi) dxi.

This checks the triangular source and its coefficient. Its total
velocity mass is c(t); for eta(v)=v^2, the quadratic source is 2c(t).
No source is produced by the moving population.

## 2. Layer exponent and uniform one-derivative asymptotics

Set `gamma=(2m-1)/(2m)` and `delta=r^gamma`. The identity
`2m-1-2m gamma=0` gives

    phi_r(delta z)=C_m[z^2+(r/delta)^2]^(-m),
    d_z phi_r(delta z)
      =-2m C_m z[z^2+(r/delta)^2]^(-m-1).

Since `r/delta=r^(1/(2m))->0`, these formulas converge uniformly with
their displayed derivative on every fixed interval `0<z0<=z<=z1`.
Multiplication by a(t), bounded and continuous on the chosen compact
time interval, preserves uniform convergence. Thus BEL2.1 and the
rescaled atom derivative are exact. Also, phi has finite third moment
exactly when `2m>4`, as required here by m>2.

For an explicit check of the moving populations, write

    H_+(t,y)=c(t) integral_0^t e^(qx) phi_r(y-x) dx,
    H_-(t,y)=c(t) integral_(-t)^0 e^(-qx) phi_r(y-x) dx.

Both underlying spatial densities are bounded uniformly by q/2. At
`y=delta z`, the observation point approaches zero from the positive
side, but its distance from zero in kernel units obeys
`y/r=(delta/r)z->infinity` uniformly. The distance to the far endpoint
t is bounded below for all small r because t>=t0>0. Approximate-identity
concentration, or direct tail estimates after setting x=y-rs, therefore
gives uniformly in the compact t,z rectangle

    H_+(t,delta z)->c(t),       H_-(t,delta z)->0.

For clarity, differentiation and integration by parts give the exact
endpoint formulas

    partial_y H_+ = q H_+ + c(t)phi_r(y)
                                  -c(t)e^(qt)phi_r(y-t),
    partial_y H_- = -q H_- - c(t)phi_r(y)
                                  +c(t)e^(qt)phi_r(y+t).

Here H_+ and H_- are uniformly bounded, phi_r(delta z) is uniformly
bounded by the atom calculation, and the two far-endpoint kernels tend
uniformly to zero. Multiplication by delta proves

    partial_z H_+(t,delta z)->0,
    partial_z H_-(t,delta z)->0.

Thus the derivative conclusion is established independently of the
zeroth-order asymptotic; it is not obtained by formally differentiating
an asymptotic relation.

Define `A(t,z)=a(t)C_m z^(-2m)` and `p0=A+c`. Since c is bounded below
by a positive number on the compact time interval, p0 is uniformly
positive there. The exact relations

    p_r=a phi_r+H_++H_-,
    j_r=H_+-H_-,          P_r=H_++H_-

and their rescaled derivatives consequently yield

    p_r(t,delta z)->p0,
    j_r(t,delta z), P_r(t,delta z)->c,
    u_r(t,delta z)->U=c/p0
       =[1+(2C_m/q)z^(-2m)]^(-1),
    delta partial_y u_r(t,delta z)->U'(z)>0,
    pi_r(t,delta z)->c(1-U).

All these convergences are uniform on the stated compact rectangles.
This verifies BEL2.2, including the layer exponent and quotient
derivative. The layer has delta/r tending to infinity, so it is larger
than the nominal observation width.

## 3. Source profile and the meaning of exhaustion

On each compact positive z interval, the previous limits give the
positive limiting anomaly measure

    pi_r(t,delta z) [delta partial_y u_r(t,delta z)] dz
      -> c(t)(1-U(z))U'(z) dz.

The strictly increasing bijection `xi=U(z)` maps `(0,infinity)` onto
`(0,1)`. Its pushforward is exactly `c(t)(1-xi) dxi`. Reflection gives
the negative-velocity half `c(t)(1+xi) dxi` on `(-1,0)`.

The assertion about all of `(0,1)` can be read rigorously as an iterated
compact exhaustion: first let r tend to zero at fixed z0,z1, and then
let z0 decrease to zero and z1 increase to infinity. No uniform
asymptotic on the noncompact z interval is needed for this limiting
profile statement. In particular, this computation alone should not be
read as an independently proved uniform total-variation bound for the
entire prelimit signed anomaly. BEL's entropy lower bound needs only
one fixed compact sublayer.

The profile's positive half has mass c/2, and its reflected half also
has mass c/2. Applying the quadratic entropy multiplies their sum by
eta''=2, recovering source 2c. This independently checks the
conservative coefficient and the general-entropy normalization.

## 4. Entropy coefficient and relative moment rates

Let

    g_r(t,z)=delta f_r(t,delta z),
    F(z)=U(z)(1-U(z))U'(z).

The limits in Section 2 imply `g_r->F` uniformly. F is strictly positive
on a fixed compact interval [z0,z1], so g_r is bounded above and away
from zero there for all sufficiently small r. Hence

    log f_r(t,delta z)=gamma log(1/r)+log g_r(t,z),

with the last term uniformly bounded. After the change y=delta z,
the sublayer entropy is exactly

    integral vartheta(t) integral_(z0)^(z1)
      [p_r g_r log(1/delta)+p_r g_r log g_r
                           -p_r g_r+delta p_r] dz dt,

where p_r in this expression is evaluated at (t,delta z). The last
three terms have uniformly bounded integrals, and

    p_r g_r -> p0 F = c(t)(1-U(z))U'(z)

uniformly. Division by log(1/r) therefore proves BEL4.2 with exactly
the coefficient gamma shown there. The coefficient is strictly
positive because vartheta is nonzero and nonnegative, c>0, and
`(1-U)U'>0` on the selected interval.

The chosen spatial cutoff equals one on the sublayer for all small r.
Although a velocity cutoff equal to one on U([z0,z1]) need not be
identically one at every finite-r observed endpoint velocity, uniform
convergence ensures `chi(u_r(t,delta z))->1` uniformly. Thus it changes
neither the asymptotic coefficient nor the resulting lower bound for
the full cutoff entropy. Nonnegativity of ell then supplies the stated
full-entropy liminf bound. The note proves a lower bound for the full
entropy, not an exact upper asymptotic for that full quantity.

More precisely, for any fixed p>1 the unweighted sublayer pth moment has

    delta^(p-1) integral vartheta(t)
        integral_(delta z0)^(delta z1) p_r f_r^p dy dt
      -> integral vartheta(t) integral_(z0)^(z1) p0 F^p dz dt >0.

The same coefficient is retained by the cutoffs just discussed. Thus
the full relative pth moment is bounded below at scale delta^(1-p),
and its conventional Lp norm is bounded below at scale
delta^((1-p)/p). The corrected BEL4 wording has the correct exponents.
The sublayer reference mass is asymptotic to a positive constant times
delta, while its anomaly mass has a positive limit.

## 5. Scope

Every checked limit is local in positive time and on a fixed compact
rescaled interval unless an explicit iterated exhaustion or lower-bound
passage is stated. The calculation shows that a whole-graph bounded
martingale law with a continuous jump clock and positive convex entropy
sources can exhibit diverging anomaly entropy and relative moments.
Its atomic jump kernel and complete cessation of noise after branching
violate the stable model's assumptions. The diagnostic therefore
identifies a limitation of source-insensitive upper-bound arguments;
it does not supply, refute, or close an estimate using persistent stable
noise.
