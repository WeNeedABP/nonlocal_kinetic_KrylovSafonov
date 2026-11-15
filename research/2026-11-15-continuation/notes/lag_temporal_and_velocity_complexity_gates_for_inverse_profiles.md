# Temporal and velocity complexity gates for inverse profiles

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **TCG**, version 1.
Status: exact restricted-class estimates; no unrestricted target conclusion.

The two estimates below constrain an asymptotic inverse-Pucci search. They
do not invalidate an explicit finite-scale profile or a correctly reported
residual certificate. Both estimates permit the full measurable even mark
row, with no finite-factor assumption.

## 1. A bounded physical time derivative is already a closed class in d=1

The COMPLETE stationary theorem ST1--ST6 was reread at
`../../legacy-root/notes/undated/stationary_holder.md`, blob
`6284deb73f74ef832b40ac7e9d3773ce692776c7`, together with its complete
independent audit `stationary_holder_audit.md`, blob
`e296abd175f1835afc2514ec329a5ff978d87899`.

Its precise input is a bounded function on (-1,1)_x times the ENTIRE
receiving velocity line, locally C1 in x and C2 in v, satisfying the
stationary extremal sandwich with bounded error. It permits every
sigma in (0,2), every fixed ellipticity contrast, and arbitrary measurable
base and increment dependence. It proves a structural positive Euclidean
Holder exponent alpha_ST in the interior. It is not merely a theorem for
one special stationary ansatz.

Let f be a classical solution of the original physical-time equation and put

    M=||f||_(L_infinity(D)), H=||h||_(L_infinity(Q)),
    T=||partial_t f||_(L_infinity(Q)).                         (TCG1)

Suppose T is finite. At almost every fixed physical t, Fubini gives

    M^- f(t)-H-T <= v partial_x f(t) <= M^+ f(t)+H+T.          (TCG2)

Apply ST to that SAME time slice, with error H+T and unchanged receiving
values. Its constants are independent of t, of the selected row, and of T.
The resulting spatial/velocity estimate extends from almost every t to
every interior t by the classical time continuity of f. The time increment
itself is at most T|t-s|. Combining the two bounds and decreasing the
exponent below one if necessary gives

    ||f||_(C^alpha_ST(target interior)) <= C(M+H+T).           (TCG3)

This is a direct application of the established stationary theorem with
an additional controlled forcing. No physical-time derivative of the row
or of h is taken. In particular every class with T <= B(M+H) satisfies
the complete target estimate with constants also depending on B.

For a time polynomial of fixed degree D, the usual Markov inequality on
[0,1] gives T <= 2D^2 M. The mere fixed-degree conclusion also follows
without that sharp inequality by interpolation at D+1 fixed time nodes:
the derivative of each Lagrange basis polynomial has a finite supremum,
so T <= C_D M. Thus a fixed time polynomial degree is a closed ansatz
class, even if all spatial/velocity frequencies and mark complexity grow.

The actual Bernstein-control objective in the root numerical search gives
the stronger elementary estimate relevant to its reported normalization.
If

    f(t,x,v)=sum_(j=0)^D B_j^D(t) f_j(x,v),
    ||f_j||_(L_infinity((-1,1) times R)) <= M_B,

then the exact Bernstein derivative formula and nonnegative partition of
unity give

    T <= D max_j ||f_(j+1)-f_j||_infinity <= 2D M_B.           (TCG4)

Consequently for every interior pair at Euclidean distance delta,

    |f(z)-f(z')|/(M_B+H)
                       <= C(1+2D) delta^alpha_ST.             (TCG5)

For a target countersequence with normalized oscillation
rho(delta) >= delta^o(1), (TCG5) requires D to grow at least a positive
power of delta^(-1), up to the displayed rho factor. Merely increasing
the formal degree with negligible new coefficients is insufficient:
(TCG3) directly requires T/(M+H) to grow at least a positive power.
The qualitative stationary exponent is not assigned a numerical value.

## 2. Finite velocity bandwidth controls every spatial mode

This estimate is independent of the stationary theorem and does NOT
assume a time polynomial or any uniform bound on partial_t f.

Work in d=1. Suppose f is periodic in x with period ell <= 2, and periodic
in v with period 2R, where R>1. Its velocity Fourier degree is at most M_v.
Let kappa=2pi/ell and omega=pi M_v/R. Write the full stable measure as

    nu_sigma(dw)=c_sigma |w|^(-1-sigma)dw,
    lambda_0 <= q(t,x,v,w) <= Lambda_0, q(w)=q(-w).

The actual physical kernel bounds are c_sigma lambda_0 and
c_sigma Lambda_0. The Cauchy certificate convention is c_1=1/pi.
The row itself need not be periodic in x or v.

The trigonometric Bernstein inequality, applied to the real velocity
polynomial and then once more to its derivative, gives

    ||partial_v f|| <= omega M,
    ||partial_vv f|| <= omega^2 M.                            (TCG6)

Here the supremum is over the full receiving velocity period, all x in a
period inside the target strip, and all physical times. The classical
Bernstein inequality follows from the zero-count comparison with an
extremal sine of the same degree; it has no coefficient-l1 or aliasing
loss. Applying it before taking an x Fourier coefficient is legitimate.

For D_w f=[f(v+w)+f(v-w)]/2-f(v), Taylor's integral remainder and global
boundedness give the FULL physical-mark bound

    |D_w f| <= M min(omega^2 w^2/2, 2).

Splitting the integral at |w|=2/omega, with the omega=0 case separate,
therefore yields

    int |D_w f| nu_sigma(dw) <= C_sigma omega^sigma M,
    C_sigma = 2^(3-sigma)c_sigma/[sigma(2-sigma)].             (TCG7)

Both tails are included. In particular for sigma=1 this is

    ||L_q f|| <= (4Lambda_0 M_v/R) M.                         (TCG8)

Choose one whole spatial period inside (-1,1), using endpoint limits if
ell=2. Let

    F_n(t,v)=ell^(-1) int_period f(t,x,v) exp(-i n kappa x)dx,
    G_n=partial_t F_n+i n kappa v F_n.

The equation and (TCG7) imply, for every nonzero n,

    |partial_v F_n| <= L := omega M,
    |G_n| <= G := H+C_sigma Lambda_0 omega^sigma M.            (TCG9)

The bound on G_n initially holds almost everywhere by Fubini. Since
G_n, defined by the derivatives of the finite smooth profile, is
continuous in the equation region, the bound holds everywhere there.
No Fourier coefficient of q is assumed or estimated.

## 3. The exact characteristic rectangle

Fix t in (1/2,1), |v|<1/2, and n>=1. Write K=n kappa. For

    2pi/K <= s <= 1/4,
    delta_v = plus or minus pi/(Ks),

choose the sign towards zero, so v and v+delta_v remain inside (-1,1).
The scalar equation in (TCG9) gives

    F_n(t,v)=exp(-iKvs) F_n(t-s,v)+E_v, |E_v|<=sG.

Use the same formula at v+delta_v. The relative phase is exactly -1.
The two velocity differences, at t and t-s, are each at most L|delta_v|.
Subtracting the formulas therefore gives

    2|F_n(t-s,v)| <= 2L|delta_v|+2sG,
    |F_n(t,v)| <= pi L/(Ks)+2sG.                            (TCG10)

This uses the SAME original finite profile over an actual past time
interval. It introduces no auxiliary Markov row or terminal law.

If K>=8pi the displayed interval for s is nonempty. Minimize (TCG10),
clipping the unconstrained optimizer to that interval. The elementary
clipping bound gives

    |F_n(t,v)| <= 2 sqrt(2pi L G/K)+4pi(L+G)/K.               (TCG11)

For clarity, set a=pi L/K and b=2G. On [s_0,T_0], the clipped minimum
of a/s+bs is at most 2sqrt(ab)+a/T_0+b s_0. Here T_0=1/4 and
s_0=2pi/K. Formula (TCG11) follows, including L=0 or G=0 by limits.
For smaller K the global bound |F_n|<=M suffices.

## 4. A quantitative gate for a fixed number of spatial harmonics

Suppose additionally that the x Fourier degree is at most N. For the
half-fundamental-period interior pair x and x+pi/kappa at a common
t and v, the spatial mean and even harmonics cancel. Realness gives

    Delta := |f(t,x,v)-f(t,x+pi/kappa,v)|
                                <= 4 sum_(1<=n<=N, n odd)|F_n|.

For kappa>=8pi, put S_p(N)=sum_(1<=n<=N, n odd)n^(-p). Then

    Delta <= 8 sqrt(2pi L G/kappa) S_(1/2)(N)
                       +16pi(L+G) S_1(N)/kappa.              (TCG12)

In particular S_(1/2)(N)<=2sqrt(N) and S_1(N)<=1+log N.
After normalization by M+H, (TCG9) yields

    Delta/(M+H)
      <= 8 sqrt(2pi omega(1+C_sigma Lambda_0 omega^sigma)/kappa)
                                                        S_(1/2)(N)
       +16pi[omega+1+C_sigma Lambda_0 omega^sigma]
                                                        S_1(N)/kappa.
                                                               (TCG13)

For fixed N and fixed R in the Cauchy case, this is at most a structural
constant times (1+M_v)/sqrt(kappa). Thus a fixed velocity degree cannot
produce normalized oscillations decaying more slowly than every positive
power, irrespective of how the time coefficients or the full row vary.
At the natural kinetic threshold M_v comparable to kappa^(1/(1+sigma)),
the leading term of (TCG13) is order one and this gate no longer decides
the issue. That is the scale a genuinely asymptotic search must resolve.
It is a necessary scale condition, not a sufficient construction.

## 5. Consequences for the current search and piecewise time coordinates

The root fixed-D=M_v=4 runs are finite-scale calibrations. Their source
grid refinements are material and must be retained. Neither arbitrary
mark complexity nor the presence of multiple spatial modes removes the
two independent gates above.

A next family with M_v and temporal complexity both growing on the
kinetic scale is not excluded by TCG. Piecewise Bernstein time coordinates
can make such a search sparse. On a physical interval [a_j,a_(j+1)] of
length h_j, the derivative is EXACTLY

    partial_t f=(D/h_j) sum_(r=0)^(D-1) B_r^(D-1)(u)
                                  (f_(j,r+1)-f_(j,r)),
    u=(t-a_j)/h_j.                                           (TCG14)

A classical global profile must at least match values and first time
derivatives at every knot; matching only values produces a nonclassical
corner and is insufficient for the target's stated interface. The
complete source, including the factors h_j^(-1), must be certified on
EVERY interval. No omitted prehistory interval or knot cost is permitted.
For matched C1 profiles, source bounds from each closed interval and their
common knot limits give a bound for the full physical [0,1] cylinder.

This note supplies exact architecture restrictions and a sparse-coordinate
interface. It supplies neither a full-class countersequence nor the
unpaid native source/transport estimate needed for a target proof.
