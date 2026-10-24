# Absolute spatial-flux budget across one prescribed kinetic focus

Version CFS1, 2026-10-24. Written candidate, self-checked; separate review
pending. This is a genuinely position-dependent benchmark, but it retains
the exact closed-focus coefficient structure. It is not a theorem for
general kernels depending independently on x and v.

Frozen dependencies:

* CFO1--CFO4 in `closed_focus_occupation.md`, blob
  `89101a60b6afba1373f5c74e6b8c69d73a740373`, with the complete review in
  `closed_focus_audit.md`, blob
  `e1f3881c125b49de9600f0c2d4c68ed6b2ffe37e`.
* FLS2--FLS4 in `finite_label_spatial_gain.md`, blob
  `878f9c833ae51078c0323d983532a1ac859bdb07`, with the separate review
  `finite_label_spatial_gain_audit.md`, blob
  `fc9b93269d56857693e65bbe458459e3d660753f`.

The weighted extension of FLS needed below is proved explicitly, rather
than included in the scope of its earlier audit by implication.

## CFS1 — Exact statement

Work in d=1 and 1<sigma<2. Fix an arbitrary real focus time T_* and set
a(t)=T_*-t. Let the full coefficient and its actual microscopic cutoff be

    k(t,x,v,w)=b(t,x+a(t)v,a(t)w),  t!=T_*,
    k_delta=lambda for |w|<delta, and k_delta=k otherwise,

where b is Borel, even in its increment, and lambda<=b<=Lambda. At the
single time T_* assign any admissible coefficient. These are exactly the
global finite-proposal laws in CFO3. Let mu_t, s<=t<=s+T, be their
un-killed law from any initial probability at time s, with 0<T<=1.

Let J be any independent probability law added in velocity, and put

    p_h(t)=S_h J_v mu_t,  0<h<=1,

where S_h has covariance c[[h^3/6,-h^2/3],[-h^2/3,h]]. Then the
space-time-auxiliary Fisher budget

    integral_s^(s+T) integral_0^1 sqrt(F_x(p_h(t))) dh dt
       <=C_(sigma,lambda,Lambda,c)                     (CFS1.1)

is uniform in T_*, delta, the coefficient variation, the initial law,
and the choice of J. No finite moment of J is needed for this claim.

If the label eta with law J also satisfies E eta=0 and E eta^2=m<infinity,
define q_h=p_h E[eta | observed state]. Then

    integral_s^(s+T) integral_0^1 integral
       |q_h partial_x p_h|/p_h dz dh dt <=C sqrt(m),    (CFS1.2)

and the same bound holds with denominator 1+p_h. In particular, for
J=J_m Bessel, this bounds the GP mixed flux in absolute value before
phase integration, for every m>0, throughout this closed-focus family.

The physical-time interval has length at most one. No infinite-time
version of CFS1.1 is claimed.

## CFS2 — Weighted spatial derivative estimates with terminal-state control

Consider a closed velocity evolution with the common deterministic
additive baseline and finite residual in CFO1. Let g be deterministic,
g_min<=g<=g_max, and define on a unit interval

    S_g=integral_0^1 g(r)(V_r-v_0)dr,
    M^xi(A)=E[e^(i xi S_g)1_{V_1 in A}].

For three equal blocks [b_j,e_j], put G(b,e)=integral_b^e g(r)dr and

    Y_j=integral_(b_j)^(e_j)g(r)(V_r-V_(b_j))dr
                         +G(e_j,1)(V_(e_j)-V_(b_j)).

Then S_g=sum_jY_j. The exact block operator is

    T_j^xi f(v)
      =e^(-i xi G(b_j,1)v)
        P_(b_j,e_j)^(xi,g)(e^(i xi G(e_j,1)(dot))f)(v). (CFS2.1)

Thus its operator norm has CFO1.4's stretched-exponential decay. For
any fixed p_0 in(1,sigma), the uniform even-kernel velocity-excursion
bound gives E|Y_j|^(p_0)<=C, now with an additional dependence on g_max.
The same estimate is conditional on every initial velocity. Therefore
T_j^xi is operator-norm C1, its derivative is bounded, and its first
derivative is Holder of order p_0-1 in xi.

Differentiating the three-factor product uses one factor; differencing
that derivative uses at most one further factor. At least one untouched
factor still supplies CFO1.4's Fourier decay. Consequently

    ||M^xi||_TV+||(M^xi)'||_TV<=C exp(-c|xi|^kappa),
    ||(M^(xi+u))'-(M^xi)'||_TV
       <=C|u|^(p_0-1)exp(-c|xi|^kappa),  |u|<=1,
    kappa=sigma/(1+sigma).                            (CFS2.2)

The constants depend only on the ellipticity, sigma and g_min,g_max.
The proof of the moment bound is the same truncated-martingale argument
as FLS2 and uses only the upper kernel bound and evenness; a nonconstant
deterministic baseline changes none of it.

For clarity, these operator estimates give global spatial-derivative
total variation, not only pointwise Fourier estimates. For each j>=0,
the function F_j(xi)=(-i xi)^jM^xi and its derivative are integrable in
the terminal-measure TV norm, and

    integral ||F_j'(xi+u)-F_j'(xi)||_TV dxi
       <=C_j|u|^(p_0-1).

The maps are TV-continuous and hence strongly measurable. Bochner
inversion gives the spatial derivative as an integrable measure-valued
function H_j(x). Integration by parts gives ixH_j as the transform of
F_j'. Translate that transform by pi/x. The multiplier has modulus two,
giving ||H_j(x)||_TV<=C_j|x|^(-p_0) for |x|>=pi, while direct inversion
gives a uniform bound for smaller x. This is integrable because p_0>1.
Scalar testing against terminal-velocity functions identifies H_j with
the derivative of the actual joint law, exactly as in FLS3.

Scaling a duration ell to one changes the weighted phase scale to
ell^(1+1/sigma), preserves the bounds of the rescaled g, and preserves
the common-baseline finite-residual class. Thus the joint law of

    (integral_u^(u+ell)g(r)V_r dr, V_(u+ell))

has, for every deterministic start, the uniform derivative estimate

    ||partial_X^j Law||_TV<=C_j ell^(-j(1+1/sigma)),    (CFS2.3)

where X is differentiated with the terminal velocity held fixed.
Deterministic spatial translations and arbitrary mixtures of initial
states preserve this bound.

## CFS3 — The exact direction regularized away from the focus

Fix t>s with r=a(t)!=0, and put

    ell=(1/2)min(t-s,|r|),  u=t-ell,
    Y_z=X_z+a(z)V_z,  U_z=Y_z/r,  u<=z<=t.

On this interval q(z)=a(z)/r belongs to[1/2,3/2]. As proved in CFO4,
U is a closed velocity process with coefficient

    k_tilde(z,U,w)=|q(z)|^sigma b_delta(z,rU,rw).

It has structural ellipticity bounds, the deterministic baseline
lambda|q(z)|^sigma, and a uniformly finite residual vanishing for
|w|<delta/2. The exact position identity is

    X_t=(r/a(u))X_u+integral_u^t (r/a(z))^2 U_z dz.      (CFS3.1)

The weight is in[4/9,4]. Conditional on the complete state at u, the
first term is deterministic and the remaining phase has CFS2's form.
Thus the joint law of (X_t,U_t) has the derivative estimate CFS2.3,
uniformly in that complete state; averaging preserves it.

At the endpoint U_t=V_t+X_t/r. The linear coordinate map

    (x,v)->(X,U)=(x,v+x/r)

has determinant one. Differentiation in X with U fixed corresponds
exactly to

    D_r=partial_x-r^(-1)partial_v.

Consequently the actual original-coordinate law satisfies

    ||D_r^j mu_t||_TV<=C_j ell^(-j(1+1/sigma)).         (CFS3.2)

Neither independence of X_u and U_u nor regularity of the density in
the closed phase U is asserted or needed. The argument remains valid
if the process crossed the focus before u: the final interval [u,t]
avoids it.

## CFS4 — Fisher control and the two integrable time singularities

For each fixed t the direction D_r is constant in phase space, so its
distributional derivatives commute with convolution by S_h and by
any velocity probability law J. Apply the nonnegative Fisher
interpolation lemma FLS4 in the determinant-one (X,U) coordinates and
then use CFS3.2 with j=3. Writing b=1+1/sigma gives

    sqrt(F_(D_r)(p_h(t)))<=C ell^(-b).                 (CFS4.1)

Gaussian score contraction, independently of J, also gives

    sqrt(F_v(p_h))<=C h^(-1/2),
    sqrt(F_x(p_h))<=C h^(-3/2).

Since partial_x=D_r+r^(-1)partial_v, the weighted L2 triangle
inequality yields

    sqrt(F_x(p_h(t)))
       <=C min(h^(-3/2), ell^(-b)+h^(-1/2)/|r|).       (CFS4.2)

This step retains a logarithmically integrable focus singularity; it
does not pretend that the fixed-time Fisher information stays uniformly
bounded at t=T_*.

Use min(A,B+C)<=min(A,B)+min(A,C). The ell term has at most two singular
centers, t=s and t=T_*. Since b>1, integration on an interval of length
at most one gives, uniformly in the position of the focus,

    integral_s^(s+T) min(h^(-3/2),ell^(-b))dt
       <=C h^(-3/(2sigma+2)).                         (CFS4.3)

For example, split each of the two distance-to-center integrals at
distance h^(3/(2b)); integrating min(h^(-3/2),distance^(-b)) over the
whole real line proves the bound. For the other term, split at
|t-T_*|=h and use that the time interval has length at most one:

    integral_s^(s+T) min(h^(-3/2),h^(-1/2)/|t-T_*|)dt
       <=C h^(-1/2)(1+|log h|).                       (CFS4.4)

Both right sides are integrable for 0<h<1. The time t=T_* itself is a
single null time. This proves CFS1.1 uniformly in every real T_*.

## CFS5 — Continuous-label flux and exact limitation

For a mean-zero label with variance m, conditional Jensen gives

    integral q_h^2/p_h<=m.

At each t,h, Cauchy--Schwarz gives

    integral |q_h partial_x p_h|/p_h
       <=sqrt(m) sqrt(F_x(p_h)).

With denominator 1+p_h the second Cauchy factor is even smaller, since
p_h|partial_x p_h|^2/(1+p_h)^2<=|partial_x p_h|^2/p_h.
CFS1.1 therefore proves both versions of CFS1.2. For a Bessel label,
q_h=-m partial_v(1-partial_vv)^(-1)p_h, so this is precisely an absolute
bound on the GP flux, with its stated denominator.

The result concerns un-killed laws. It does not transfer a nonlinear
Fisher or flux bound to killed laws by measure domination. More
fundamentally, it retains the single closed phase X+(T_*-t)V and the
weighted Fourier operator based on that closure. A general admissible
kernel has no such closed coordinate. The unrestricted Holder question
and unrestricted mixed-flux bound remain unresolved.
