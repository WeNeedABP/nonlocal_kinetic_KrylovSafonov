# Stable coefficient Bregman drops pay every output shift

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **BSD**, version 2.
Status: proved auxiliary inequalities and exact projected-current
interface; independent audit requested. No projected Krylov theorem or
native PCC6 closure is claimed.

The small-shift estimate retains a quadratic shift factor. The large
shifts use their own, explicitly larger stable amplitudes. All physical
marks are retained. The coefficient potential is still mark dependent;
it is not replaced by one unproved scalar corrector.

## 1. Positive pairs and one convex potential

Let 0<sigma<2, let P_a be the full isotropic stable convolution with
Fourier multiplier exp(-a c_(d,sigma)|xi|^sigma), and fix

    0<m<=M<infinity,       1<=gamma<=gamma_0<2.

Let mu be a finite nonnegative measure on R^d and let n be another
measure satisfying m mu<=n<=M mu. For a>0 set

    p_a=P_a mu,       Q_a=P_a n,       C_a=Q_a/p_a,
    Phi(p,Q)=Q^2 p^(gamma-2),
    V(a)=int Phi(p_a,Q_a)=int p_a^gamma C_a^2.       (BSD1)

The zero measure is trivial; otherwise p_a>0. Stable convolution makes
V(a) finite. Every C_a belongs to [m,M]. The function Phi is convex for
1<=gamma<=2, and Jensen and conservation of mass show that V decreases
with a. All constants below can be chosen uniformly for
gamma in [1,gamma_0]. No regularity of n/mu is used.

Here and below the stable heat-kernel facts used are the two-sided
bound p_a(z) comparable to a/(a^(1/sigma)+|z|)^(d+sigma), its relative
first-derivative bound, and the convolution identity. These are the
same full stable kernels fixed in SVS v1,
`9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`. No physical mark is cut off.

### 1.1 A coefficient-sensitive Bregman inequality

For two positive pairs (p,pC),(p',p'C') with C,C' in [m,M],

    D_Phi((p',p'C') | (p,pC))
       >=c p^(gamma-1) p' (C'-C)^2.                (BSD2)

The constant c>0 is uniform as gamma decreases to one. To see this,
put q=p'/p and t=C'/C. Direct differentiation gives

    D_Phi/(p^gamma C^2)
      =q^gamma t^2-2qt+(2-gamma)q+gamma-1.

For gamma>1, minimization of the right side divided by q gives

    q^(gamma-1)t^2-2t+2-gamma+(gamma-1)/q
       >=gamma t^(2/gamma)-2t+2-gamma.

The last function and its first derivative vanish at t=1, and its
second derivative is

    2(2-gamma)/gamma * t^(2/gamma-2).

It is bounded below by a positive structural constant for
t in [m/M,M/m] and gamma in [1,gamma_0]. This proves BSD2. At gamma=1
the expression is exactly q(t-1)^2, so the endpoint follows directly.

If z(y)=(p(y),p(y)C(y)), K is a probability kernel, and
bar z=int K(y)z(y)dy=(bar p,bar p bar C), BSD2 and cancellation of the
linear Bregman term give

    int K Phi(z)-Phi(bar z)
      >=c bar p^gamma Var_(K p/bar p)(C).           (BSD3)

This is stronger than using uniform convexity only in density-power
coordinates: it has no factor tending to zero with gamma-1.

## 2. Quadratic small shifts and one amplitude drop

Define

    W_gamma(p,p')=p p' (p+p')^(gamma-2),
    E_delta(a)=int W_gamma(p_a(x),p_a(x+delta))
                       |C_a(x+delta)-C_a(x)|^2 dx. (BSD4)

For |delta|<=a^(1/sigma),

    E_delta(a)
      <=C |delta|^2/a^(2/sigma) [V(a/2)-V(a)].     (BSD5)

In fact the same assertion holds with W_gamma replaced by
p_a(x)^gamma+p_a(x+delta)^gamma in this small-shift range.

Proof. Regard (p_a,Q_a) as P_(a/2) applied to the pair at a/2. At fixed
x let pi_x be the probability with density

    p_(a/2)(x-y) p_(a/2)(y)/p_a(x)

in y; the first p_(a/2) is the stable kernel and the second is the
smoothed input density. Let k denote that stable kernel and put

    r_x(y)=k(x+delta-y)/k(x-y),       b_x=int r_x dpi_x.

The full stable kernel estimates imply, uniformly in x,y,

    c<=r_x(y),b_x<=C,
    |r_x(y)-1|<=C |delta|/a^(1/sigma).

Both statements hold throughout the stated shift range; the constants
absorb the fixed factor between a and a/2. Conditional expectation gives

    C_a(x+delta)-C_a(x)
      =b_x^(-1) int (r_x-b_x)(C_(a/2)(y)-C_a(x))dpi_x.

Cauchy--Schwarz bounds its square by
C |delta|^2/a^(2/sigma) Var_pi_x(C_(a/2)). Moreover
p_a(x+delta)=b_x p_a(x). Apply BSD3 at x and integrate. The integrated
Jensen gap is exactly V(a/2)-V(a). This proves BSD5, including the
stronger comparable-density weight. All latent coefficients remain the
same n/mu; none is evaluated at a shifted physical state.

## 3. Every large shift is paid at its own amplitude

For every delta and every a>0,

    E_delta(a)
       <=C [V(a)-V(a+|delta|^sigma)].               (BSD6)

This statement uses the harmonic density weight in BSD4. It does not
assert the stronger sum of powers at arbitrary density ratios.

Here is a positive-kernel proof. Write B_delta=(Id+T_delta)/2, with
T_delta a spatial translation, and b=|delta|^sigma>0. Stable scaling
and the global kernel bound show

    p_b(z-delta)<=C_* p_b(z)      for every z.

Choose one structural theta in (0,1) small enough that

    s_delta(z)=
      [p_b(z)-theta(p_b(z)+p_b(z-delta))/2]/(1-theta)

is nonnegative. Its integral is one. Thus, as probability convolutions,

    P_b=theta P_b B_delta+(1-theta)S_delta.         (BSD7)

There is no circular inference in BSD7: it is an explicit identity of
nonnegative kernels. For any positive pair z, Jensen first across this
mixture, then under each probability convolution, gives

    int Phi(P_b z)
       <=theta int Phi(B_delta z)+(1-theta)int Phi(z).

Therefore

    V(z)-V(P_b z)>=theta [V(z)-V(B_delta z)].       (BSD8)

For a pair of input points with densities p,p' and coefficients C,C',
the binary mean has coefficient (pC+p'C')/(p+p'). Apply BSD2 to the two
points relative to that mean. Their binary Jensen gap is at least

    c 2^(-gamma) p p' (p+p')^(gamma-2) (C-C')^2.

After spatial integration its left side is V(z)-V(B_delta z). Take
z=(p_a,Q_a) in BSD8 to obtain BSD6. Delta=0 is immediate.

The finite amplitude shift is essential. Replacing the right side of
BSD6 by C[V(a/2)-V(a)] for all |delta|>=a^(1/sigma) is false in the
spatially uniform periodic test: a coefficient varying on wavelength
L much greater than a^(1/sigma) has one-step drop of size a/L^sigma,
whereas a shift comparable to L changes it by order one. That test
explains why a capped small-shift factor cannot cover the full marks.

## 4. The coefficient term in the exact entropy current

For p,p'>0, C,C' in [m,M], and 1<gamma<=gamma_0,

    (p'^(gamma-1)-p^(gamma-1))(p'C'-pC)
      >=(m/2)(p'^(gamma-1)-p^(gamma-1))(p'-p)
        -C (gamma-1) W_gamma(p,p') (C'-C)^2.        (BSD9)

This elementary inequality retains the favorable density form. By
symmetry assume r=p'/p>=1. If r>=2M/m, then
p'C'-pC>=m(p'-p)/2 and no error is needed. For 1<=r<=2M/m, split
p'C'-pC=C'(p'-p)+p(C'-C) and use Young's inequality. The resulting
coefficient is bounded by

    C p^2 (p'^(gamma-1)-p^(gamma-1))/(p'-p)
      <=C (gamma-1)p^gamma
      <=C (gamma-1)W_gamma(p,p').

The case p'=p follows by continuity. The constants are uniform near
gamma=1 and require no derivative of C.

Consequently, whenever the exact spatial projected density current is

    partial_s p=(1/2) int delta_(h w)^2(p C_w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,       m<=C_w<=M,

one has, with H_gamma=int p^gamma,

    partial_s H_gamma
      <=-gamma m/4 int nu(dw) int
            delta_(h w)p * delta_(h w)(p^(gamma-1)) dx
        +C gamma(gamma-1) int E_(h w),w nu(dw).     (BSD10)

Here each C_w has its own positive-pair potential V_w. The factor
gamma-1 in the unfavorable term is retained.

## 5. The full physical mark integral

Suppose the pairs at one fixed physical state/time are all obtained by
the SAME stable convolution amplitude a:

    p=P_a mu,      Q_w=P_a n_w,      m mu<=n_w<=M mu,
    V_w(b)=int (P_b n_w)^2 (P_b mu)^(gamma-2).

Let r_a=a^(1/sigma)/h for h>0. BSD5 and BSD6 give the full-mark estimate

    int E_(h w),w(a) nu(dw) <= C [J_small(a,h)+J_large(a,h)],

    J_small=
      int_(|w|<=r_a) h^2 |w|^2/a^(2/sigma)
                          [V_w(a/2)-V_w(a)]nu(dw),

    J_large=
      int_(|w|>r_a)
                 [V_w(a)-V_w(a+h^sigma |w|^sigma)]nu(dw). (BSD11)

Both integrands are nonnegative. This is an exact two-amplitude
interface, with the amplitudes displayed separately for every physical
mark. It retains arbitrarily small and arbitrarily large marks. It
does not identify the latent coefficient for one mark with the
coefficient for another mark.

Finiteness follows directly from V_w(b)<=M^2 H_gamma(b), monotonicity,
and the two full radial integrals. In particular

    J_small+J_large
       <=C h^sigma/a [H_gamma(a/2)+H_gamma(a)].     (BSD12)

SAE v1, `6bd59fc3388162d8ca1bd1ab7f4622e0164e974a`, gives the sharper
near-mass comparison H_gamma(a/2)<=(1+C(gamma-1))H_gamma(a), after
possibly shrinking the fixed range of gamma. That comparison can be
inserted into BSD12, but BSD11 retains strictly more information.

Each amplitude difference in BSD11 may equivalently be written as
the integral of -V_w'(b) over its displayed amplitude interval. The
derivative, whenever computed first for smooth positive approximants,
is

    -V_w'(b)=(1/2) int dx nu(dz)
      [grad Phi(z_w,b(x+z))-grad Phi(z_w,b(x))]
                        dot [z_w,b(x+z)-z_w,b(x)],
    z_w,b=(p_b,Q_w,b).                              (BSD13)

It is nonnegative by convexity. Semigroup Jensen and monotone
amplitude differences give the same integrated statements without
requiring a pointwise derivative. The auxiliary shift z in BSD13 is
independent of the physical mark w. Discarding that distinction would
be the old unpaid diagonal step.

## 6. Native projected interpretation and remaining obligation

For the actual original kinetic law at physical s, fix a future horizon
T and h=T-s. Let mu be the law of X_s+hV_s and let n_w be its
ORIGINAL row-weighted pushforward, using q_s(w) in [lambda,Lambda].
The construction uses the actual q_s(w), frozen at its original parent,
and then conditions onto the projected output.
Choose

    a(h)=kappa h^(sigma+1)/(sigma+1)

with 0<kappa<=lambda/2. The exact
projected forward identity in PSK then has precisely the form in
BSD10: differentiation of the stable amplitude subtracts the constant
core kappa, while the transport characteristic contributes h w.
Its coefficient in BSD9 is C_w-kappa, with coercivity at least lambda/2.
However the spatial coefficient difference is unchanged:

    delta_(h w)(C_w-kappa)=delta_(h w)C_w.

Consequently the potential V_w used to pay that difference in
BSD5--6 and BSD11 can and should be built from ORIGINAL n_w, rather
than the residual n_w-kappa mu. This keeps n_w fixed when kappa is
varied in an auxiliary amplitude integral. There is no differentiation
of a kappa-dependent residual numerator. Thus BSD10--11 apply to that
actual projected current with constants uniform for
0<kappa<=lambda/2. A positive extra fixed stable amplitude may also be
included. For one fixed kappa, using the residual positive pair is
also valid; the original pair is the useful choice for comparisons
between kappa values.

The crude consequence of BSD12 is only a C(gamma-1)H_gamma/h term at
the kinetic amplitude. It does not give a uniform density estimate as
h decreases to zero. The stronger unresolved task is to integrate the
mark-dependent amplitude drops in BSD11 through the exact physical
time and horizon geometry, without replacing them by that critical
clock and without comparing mu_(s,h) for different h by an unproved
convolution ordering. PSK's focal age-order obstruction still applies.

In particular no derivative of q in its physical variables, no
source/receiver symmetry, no finite physical tail replacement, and no
uniform actual phase-density assumption has entered this lemma. Its
value is a new full-mark coefficient-potential bound with the correct
large-shift amplitudes and no inverse gamma-1 loss. Closing the native
projected occupation or signed risk gate remains open.

Source context: PSK v1,
`8bf29928c3b0fff0af6131d50a08a73629856437`, supplied the exact projected
current and isolated the mark diagonal. SAE and SVS are identified
above. BSD2--11 are direct calculations in this note, rather than an
imported local diffusion theorem.
