# Binary-flux amplitude gain for position-independent kernels

Version FLS1, 2026-10-24. Written by the latent-Bessel worker; self-checked
candidate, independent review pending. This extends the additive benchmark
to arbitrary measurable time, velocity and radial dependence when the
kernel is independent of position. It remains a proper subclass of the
target and does not justify a convolution telescoping through other labels.

Dependency: SHF1.3 in `spatially_homogeneous_fourier.md`, verified frozen
blob `e9de79a9fab9997e16dfa03e76c0e0ac93eed51e`, with the separate review
`spatially_homogeneous_audit.md`, blob
`5390dd238389ffc1d1f07faf90875a9381ce8fb4`. The binary Fisher inequality
FLA2 in `finite_label_amplitude.md`, blob
`644af9dca82f6e1b816723983c8a9a0a300454cf`, is also used and restated.

## FLS1 — Statement

Work in d=1 and 1<sigma<2. Let k_delta(t,v,w) be Borel, even in w,
lambda<=k_delta<=Lambda, and equal to lambda for |w|<delta, where
delta>0. Its actual global kinetic process is the full lambda-stable
baseline with finitely many additional state-dependent proposals on
bounded time intervals. It has no x dependence. Let mu_t be its un-killed
law from any initial probability law independent of the subsequent noise.

Let S_h be the GP Gaussian, with covariance

    Sigma_h=c[[h^3/6,-h^2/3],[-h^2/3,h]].

Set g_h=S_h mu_t and form the binary translate of amplitude 0<a<=1:

    p_+=(1/2)g_h(x,v-a), p_-=(1/2)g_h(x,v+a),
    p=p_++p_-, q=a(p_+-p_-), U=q/p,
    I_h(t)=integral p partial_x U=-integral q partial_x log p.

Then, uniformly in delta, a, all coefficient oscillation scales and the
initial law,

    integral_0^infinity integral_0^1 |I_h(t)| dh dt
       <=C_(sigma,lambda,Lambda,c) a^(3sigma/(sigma+1)).  (FLS1.1)

An auxiliary conclusion of independent interest is that every spatial
distributional derivative of the actual joint endpoint law is a finite
signed measure, with

    ||partial_x^j mu_t||_TV<=C_j t^(-j(1+1/sigma)),
    j=0,1,2,... .                                      (FLS1.2)

The joint velocity density need not satisfy any uniform integrability
estimate. Thus this result includes the velocity-dependent radial-shell
families with forward velocity concentration. It makes no claim that
their full joint densities have bounded Fisher information in velocity.

## FLS2 — Centered block operators and differentiated Fourier decay

First use a unit time interval [0,1] and a deterministic initial velocity
v_0. A time translation changes no constant. Put

    S=integral_0^1(V_r-v_0)dr,
    M^xi(A)=E[e^(i xi S) 1_{V_1 in A}].

This is a finite complex measure in the terminal velocity. Partition the
time interval into three equal blocks [b_j,e_j], j=1,2,3, and define

    Y_j=integral_(b_j)^(e_j)(V_r-V_(b_j))dr
                   +(1-e_j)(V_(e_j)-V_(b_j)).

Then S=Y_1+Y_2+Y_3 exactly. The corresponding block operator is

    T_j^xi f(v)=E_(b_j,v)[e^(i xi Y_j) f(V_(e_j))]
       =e^(-i xi(1-b_j)v)
          P_(b_j,e_j)^xi(e^(i xi(1-e_j)(dot))f)(v).      (FLS2.1)

Both multipliers have modulus one, so SHF1.3 implies

    ||T_j^xi||_(infinity->infinity)<=C exp(-c|xi|^kappa),
    kappa=sigma/(1+sigma).                             (FLS2.2)

The product T_1^xi T_2^xi T_3^xi is the centered full-path characteristic
operator. This exact conjugation is why the block phase can be centered
without losing the SHF cancellation estimate.

Fix p_0 in(1,sigma). Uniformly in the starting velocity and block,

    E|Y_j|^(p_0)<=C.                                   (FLS2.3)

One direct justification is the maximal tail bound

    P(sup_(r<=1)|V_r-v|>R)<=min(1,C R^(-sigma)).

Split off all jumps larger than a fixed multiple of R. Their proposal
probability is at most C R^(-sigma). The remaining compensated
martingale has quadratic variation in expectation at most C R^(2-sigma),
and the L2 maximal inequality gives the same tail order. Evenness removes
the truncated drift. Integrating the tail gives all moments below sigma.
The bound is conditional on every initial state, and |Y_j| is at most
twice the block velocity excursion. No moment of the initial law is used.

Consequently T_j^xi is continuously differentiable in xi in operator norm,

    ||(T_j^xi)'||<=C,
    ||(T_j^(xi+u))'-(T_j^xi)'||<=C|u|^(p_0-1),
    ||T_j^(xi+u)-T_j^xi||<=C|u|^(p_0-1),  |u|<=1.       (FLS2.4)

These follow from the explicit phase and
|y||exp(iuy)-1|<=C|u|^(p_0-1)|y|^(p_0). The ordinary first difference
can also be bounded by |u|E|Y_j|. Uniform p_0 moments justify
operator-norm differentiation through the expectation.

Differentiate the three-factor product. A term uses one differentiated
factor and leaves two unchanged, Fourier-decaying factors. In a first
difference of this derivative, at most one further factor is differenced.
At least one unchanged factor therefore still supplies FLS2.2. It follows
in the total-variation norm of terminal velocity measures that

    ||M^xi||+||(M^xi)'||<=C exp(-c|xi|^kappa),
    ||(M^(xi+u))'-(M^xi)'||
       <=C|u|^(p_0-1)exp(-c|xi|^kappa),  |u|<=1,        (FLS2.5)

after decreasing c and increasing C. An unchanged factor evaluated at
xi+u has the same bound with these altered constants because |u|<=1.
The estimates are uniform in v_0 and the kernel.

## FLS3 — Total-variation Fourier inversion and spatial derivatives

For each integer j>=0 put F_j(xi)=(-i xi)^j M^xi; the sign convention
has no effect on the estimates. The polynomial factor and its derivative
preserve integrability and the first-difference bound:

    integral ||F_j(xi)|| dxi + integral ||F_j'(xi)|| dxi<=C_j,
    integral ||F_j'(xi+u)-F_j'(xi)|| dxi
       <=C_j |u|^(p_0-1),  |u|<=1.                    (FLS3.1)

All these maps are continuous in total variation, hence strongly
measurable as Banach-valued maps. Their Bochner Fourier inverses exist
in the Banach space of finite complex terminal-velocity measures. Define

    H_j(x)=(1/(2pi)) integral exp(-i xi x)F_j(xi) dxi.

The first bound gives ||H_j(x)||_TV<=C_j. Integration by parts gives
ix H_j(x) as the inverse transform of F_j', up to a harmless sign.
Translate the latter integrand by u=pi/x for |x|>=pi. The multiplier
exp(iux)-1 has modulus two, so FLS3.1 yields

    ||H_j(x)||_TV<=C_j |x|^(-p_0),  |x|>=pi.            (FLS3.2)

Since p_0>1,

    integral_R ||H_j(x)||_TV dx<=C_j.                  (FLS3.3)

Testing against a bounded terminal-velocity function identifies H_0 with
the actual centered joint endpoint measure by ordinary scalar Fourier
uniqueness. The same test and distributional differentiation identify
H_j with its j-th spatial derivative. Thus FLS3.3 is exactly the unit-time
version of FLS1.2. This reasoning does not presume a velocity density.

For a duration t>0, apply kinetic scaling to the increments about the
initial velocity: V-v_0=t^(1/sigma) V_tilde and
X-X_0-tv_0=t^(1+1/sigma) X_tilde. The rescaled coefficient is

    k_tilde(r,u,w)=k_delta(tr,v_0+t^(1/sigma)u,t^(1/sigma)w),

with the appropriate initial-time translation if the interval does not
start at zero. It has the same bounds, is position independent, and is
constant below the rescaled cutoff delta/t^(1/sigma). Applying the
unit-time result proves FLS1.2. Mixture over an arbitrary initial law
preserves the total-variation estimate, since it is uniform in the
initial state and spatial translations.

## FLS4 — A nonnegative Fisher interpolation lemma

For every smooth nonnegative integrable function f on R with f''' in L1,

    integral |f'|^2/f
       <=C ||f||_1^(1/3)||f'''||_1^(2/3).             (FLS4.1)

The integrand is zero where f=f'=0; approximation handles any remaining
zero-set convention. Here is a direct proof. Let r>0 and
M_x=sup_(|y-x|<=r)|f''(y)|. Taylor expansion towards decreasing f, together
with f>=0, gives

    |f'(x)|^2/f(x)<=C[M_x+f(x)/r^2].

Indeed, if |f'|<=rM_x use a Taylor displacement |f'|/M_x. Otherwise use
the full displacement r, obtaining |f'|<=2f/r. For the first term,

    integral M_x dx<=C[||f''||_1+r||f'''||_1].

This follows by bounding a local supremum of |f''| by its local average
plus the integral of |f'''| on that interval. Finally, convolution with
a fixed smooth mollifier at scale r gives

    ||f''||_1<=C[r^(-2)||f||_1+r||f'''||_1].

Combine these bounds and choose r=(||f||_1/||f'''||_1)^(1/3).
The zero cases follow by a limit or by integrability of a polynomial.

Apply this to x->g_h(t,x,v) for almost every v and then use Holder's
inequality in v. By FLS1.2 and convolution contraction of the total
variation of the third spatial derivative,

    F_x(g_h(t))
       <=C ||g_h(t)||_1^(1/3)||partial_x^3 g_h(t)||_1^(2/3)
       <=C t^(-2-2/sigma).                             (FLS4.2)

The Gaussian convolution also supplies

    F_x(g_h(t))<=18/(ch^3),   F_v(g_h(t))<=3/(ch).        (FLS4.3)

Thus the spatial Fisher information is controlled even though the
underlying velocity law can concentrate arbitrarily strongly.

## FLS5 — Finishing the amplitude gain and its exact limitation

The elementary binary Fisher bound is

    |I_h(t)|<=min(a,a^2 sqrt(F_v(g_h(t))))
                                      sqrt(F_x(g_h(t))).

Therefore, using only FLS4.2--FLS4.3,

    |I_h(t)|<=C min(a,a^2 h^(-1/2))
                         min(t^(-1-1/sigma),h^(-3/2)).

The spatial crossover is t_x=h^(3sigma/(2sigma+2)), and integration
over all physical time gives

    integral_0^infinity |I_h(t)|dt
       <=C min(a,a^2 h^(-1/2)) h^(-3/(2sigma+2)).        (FLS5.1)

Integrate h in(0,a^2) using the a bound, and in(a^2,1) using the a^2
bound. Both contributions are bounded by C a^(3sigma/(sigma+1)), exactly
as in FLA4. This proves FLS1.1 without requiring a favorable sign of I.

The new input is genuine spatial regularization of the actual law,
obtained from the previously audited SHF cancellation theorem. For
x-dependent kernels, the terminal-velocity Fourier operator is not
closed: spatially different paths have different future kernels. The
three-block proof then has no SHF factor to retain. Consequently this
result neither proves the unrestricted amplitude gain nor closes the
full target. It does show that the known position-independent radial
concentration constructions do not obstruct this particular binary
amplitude estimate.
