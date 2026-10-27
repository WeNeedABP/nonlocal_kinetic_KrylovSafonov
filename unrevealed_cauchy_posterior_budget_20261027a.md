# Unrevealed Cauchy noise gives a square-root logarithmic posterior budget

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete auxiliary candidate, author checked; independent review
requested. The prior below may be singular. This is a different copied
observation from the revealed Gaussian-clock experiment in RGI/ROR/PSR.
The final section states the missing kinetic interface explicitly.

No external regularity theorem is used: the observation kernel is the
explicit one-dimensional Cauchy kernel. RGI
(`rare_gaussian_posterior_clock_identity_20261027a.md`,
`30e254819ea97df36bc50f3ab27a01ce6e23c41d`) and PSR
(`polynomial_separation_rare_passive_obstruction_20261027a.md`,
`b9ba96c22bc23d9ab52d87bf1dcd55e908e2f032`) are comparison results,
not inputs to the proof.

## UCP1. Exact frozen experiment

Let P be any probability supported on a real interval of diameter
R>0, with hidden variable Y. Let F(Y) lie in [0,1], and suppose it is
the restriction of a globally Holder function with exponent
0<beta<=beta_0<1/2 and seminorm H. A bounded clipped McShane extension
may be used if the modulus is initially given only on the support.
Put

    F_bar=E_P F,       V=E_P |F-F_bar|^2.

The case V=0 has identically zero current and is omitted below. Observe

    O=Y+C_t,
    k_t(z)=t/[pi(t^2+z^2)],       t>0,
    p_t(o)=integral k_t(o-y)P(dy),
    m_t(o)=integral F(y)k_t(o-y)P(dy)/p_t(o).

The Cauchy noise C_t is independent and UNREVEALED. At a current channel
q>0, attach to each hidden y an odd increasing map T_(q,y), measurable
jointly in its variables, with fixed bounds

    0<ell<=T'_(q,y)<=L<infinity   almost everywhere.

An independent normal B_q has variance q. Replace O by
O+T_(q,Y)(B_q), retaining the OLD posterior m_t, and define

    T_q(t)=E[2F(Y)(m_t(O_post)-m_t(O))
                         -(m_t(O_post)^2-m_t(O)^2)].       (UCP1.1)

Use the Cauchy current clock nu(dq)=c q^(-3/2)dq, with any fixed positive
normalization. Then

\[
 \boxed{\quad
 \int_0^\infty dt\int_0^\infty\nu(dq)|T_q(t)|
 \le C V\left[1+\sqrt{
       {1+\log_+(H R^\beta/\sqrt V)\over\beta}}\right].
 \quad}                                                   \tag{UCP1.2}
\]

The constant depends on beta_0, ell, L and the current-clock
normalization. It does NOT depend on a density, atom count, minimum
atom mass, or separation scale of P. The absolute value is taken
before integrating q. The maps may depend on q and on the full hidden
state: the same proof permits extra latent variables, provided F is
still the stipulated Holder function of the observed hidden coordinate
Y. No regularity of the maps in Y is assumed.

## UCP2. A weighted current bound from a bounded logarithmic kernel gradient

The pushed Gaussian current has an even density r_y(j) satisfying

    r_y(j)<=g_q(j)
      :=(ell sqrt(2pi q))^(-1) exp[-j^2/(2L^2q)].

Fix t,q and abbreviate m=m_t. For o'=o+j, write

    a=k_t(o-y),   b=k_t(o'-y),   delta=m(o')-m(o),
    u=F(y)-m(o),  v=F(y)-m(o').

Evenness in j and the change of variables (o,j)->(o+j,-j) give the
EXACT paired identity

    T_q(t)=(1/2) integral P(dy) do dj
                r_y(j) (a-b) delta [2F(y)-m(o)-m(o')].    (UCP2.1)

This identity retains the state-dependent current density. It does
not replace the shifted law by the pre-observation law.

The explicit Cauchy kernel obeys

    |partial_o log k_t(o-y)|<=1/t.

For |j|<=t the fundamental theorem of calculus, or the ratio bound
exp(-|j|/t)<=b/a<=exp(|j|/t), therefore gives

    |a-b|<=C min(1,|j|/t)(a+b)                           (UCP2.2)

for every j; the large-j part is simply |a-b|<=a+b.
Set epsilon_j=min(1,|j|/t). The elementary inequality

    (a+b)(u+v)^2
          <=8(a u^2+b v^2)+2(a+b)delta^2

follows by writing u+v=2u-delta in the a term and 2v+delta in the b
term. Consequently

    [(a-b)^2/(a+b)] (u+v)^2
       <=C epsilon_j^2[a u^2+b v^2+(a+b)delta^2].         (UCP2.3)

Define

    E_pre(t)=E[(F-m_t(O))^2]=V-E(t),
    E(t)=integral p_t|m_t-F_bar|^2,
    D_q(t)=integral do dj p_t(o) g_q(j)
                              |m_t(o+j)-m_t(o)|^2,
    I_q(t)=integral g_q(j) min(1,j^2/t^2)dj.

The integrals of a u^2 and b v^2 over y,o are each E_pre(t).
The integral of (a+b)delta^2 over y,o,j against the even g_q is
2D_q(t). Cauchy--Schwarz in (UCP2.1), followed by (UCP2.3), proves

    |T_q(t)|<=C [D_q(t)+sqrt(E_pre(t) I_q(t) D_q(t))].    (UCP2.4)

Integrating the explicit Gaussian envelope in q gives

    integral nu(dq) g_q(j)=C_* |j|^(-2).

Let L=-|D| be normalized by the Levy density 1/(pi j^2), and put

    D(t)=integral p_t(o) Gamma_L m_t(o)do,
    Gamma_L m(o)=integral |m(o+j)-m(o)|^2/(pi j^2)dj.

Thus integral nu D_q=C D(t), while integral nu I_q=C/t.
Cauchy--Schwarz over the current channels now yields

\[
 \int\nu(dq)|T_q(t)|
       \le C\left[D(t)+
           \sqrt{{E_{\rm pre}(t)D(t)\over t}}\right].     \tag{UCP2.5}
\]

This is the key new point. The true observation density p_t may be
arbitrarily far from comparable to Lebesgue measure. The bounded
logarithmic gradient of each Cauchy likelihood replaces that premise.

## UCP3. Exact matched-semigroup energy and the fine-time integral

Both p_t and q_t=p_t m_t solve the SAME Cauchy heat equation
partial_t p=L p, partial_t q=L q. Quotient differentiation and
self-adjointness of L give

    E'(t)=-D(t).                                        (UCP3.1)

For completeness, the uncentered derivative is

    d/dt integral q^2/p
      =integral [2m Lq-m^2 Lp]
      =integral p[2m Lm-L(m^2)]
      =-integral p Gamma_L m.

All functions are smooth for t>0. The explicit kernel and its
derivatives justify this first on finite time intervals with spatial
cutoffs, then by dominated convergence. The kernel tails are O(|o|^-2),
the posterior is bounded, and its derivatives are bounded; the
displayed nonnegative energy also permits monotone spatial cutoffs
after using the centered form.

As t decreases to zero, conditional-mean optimality and the Holder
extension give

    E_pre(t)<=E|F(Y)-F(Y+C_t)|^2
             <=C_(beta_0) H^2 t^(2beta).                (UCP3.2)

Indeed the 2beta moment of a standard Cauchy variable is bounded
uniformly for 0<beta<=beta_0<1/2. Thus E(0+)=V. Section UCP4 proves
E(infinity)=0, so

    integral_0^infinity D(t)dt=V.                       (UCP3.3)

On the fine range 0<t<R, the additional trivial bound E_pre<=V gives

    J:=integral_0^R E_pre(t)dt/t
       <=C V [1+log_+(H R^beta/sqrt(V))]/beta.           (UCP3.4)

This is the elementary integral of
min(V,C H^2 t^(2beta))/t; splitting at the equality point proves it
also when that point lies beyond R. Therefore

    integral_0^R sqrt(E_pre D/t)dt<=sqrt(V J).           (UCP3.5)

No weighted energy inequality for the prior density was invoked.

## UCP4. Coarse times are integrable even on the real line

Translate the support to |Y|<=R. For t>=R, the explicit likelihoods
obey, uniformly in o and |y|<=R,

    k_t(o-y)/k_t(o)=1+O(R/t),
    |partial_o k_t(o-y)-partial_o k_t(o)|
                                      <=C R t^(-2) k_t(o),
    p_t(o) is between fixed positive multiples of k_t(o).

The first estimate follows by integrating the logarithmic gradient;
its O(R/t) constant is uniform for R/t<=1. For the second, use
|partial_o^2 k_t|<=C t^(-2)k_t and the same local ratio comparison.
Since E_P(F-F_bar)=0 and E_P|F-F_bar|<=sqrt(V), these estimates and
quotient differentiation imply

    ||m_t-F_bar||_infinity<=C (R/t)sqrt(V),
    ||partial_o m_t||_infinity<=C R t^(-2)sqrt(V).       (UCP4.1)

In particular E(t) tends to zero. Splitting the stable difference
integral at |j|=t and using (UCP4.1) gives pointwise

    Gamma_L m_t<=C V R^2 t^(-3),
    D(t)<=C V R^2 t^(-3).                              (UCP4.2)

With E_pre<=V,

    integral_R^infinity sqrt(E_pre D/t)dt<=C V.

Combining this, (UCP3.3)--(UCP3.5), and (UCP2.5) proves (UCP1.2).
The argument works for atomic, singular continuous, or absolutely
continuous priors without any change.

## UCP5. An exact rare binary calculation

Take prior mass a=1-p at 0 and p at 1, 0<p<=1/2, and let r_t be the
posterior probability of the rare atom. Direct substitution gives

    r_t(s)=p(t^2+s^2)/[t^2+(s-a)^2+pa].                 (UCP5.1)

Put c=sqrt(t^2+pa) and q=t+c. The elementary Poisson convolution
identities

    P_r[(s-a)/((s-a)^2+c^2)](0)=-a/[a^2+(r+c)^2],
    P_r[1/((s-a)^2+c^2)](0)
                       =(r+c)/[c(a^2+(r+c)^2)]

can be checked by Fourier transform, or by the harmonic extension
formula for the Cauchy kernel. Write

    r_t(s)=p+[2pa(s-a)+pa(1-2p)]/[(s-a)^2+c^2].

Differentiating the Poisson convolution in r at r=t, while keeping
the t-dependent posterior fixed, gives

    A_p(t):=E_(C_t)[L r_t(C_t)]
      =pa[(1-2p)(a^2-q^2)/c+4a q]/(a^2+q^2)^2.        (UCP5.2)

The substitution t=(q-pa/q)/2 and dt=(c/q)dq simplifies this exactly:

    A_p(t)dt =pa dq/[q(a^2+q^2)],       sqrt(pa)<q<infinity.

Therefore A_p(t)>=0 and

\[
 \boxed{\quad
   \int_0^\infty A_p(t)dt={p\over2(1-p)}\log{1\over p}.
 \quad}                                                \tag{UCP5.3}
\]

For the mixture w_t=a k_t(s)+p k_t(s-1), (UCP3.1) applied to the
binary color gives the other exact identity

    integral_0^infinity integral w_t Gamma_L r_t ds dt
                                                     =p(1-p).       (UCP5.4)

To compare literally with RGI's rare-level model, attach an unresolved
fair sign H to each atom, color a_0+epsilon H+delta B, common-atom
current intensities c_+,c_-, and rare intensity
c_0=(c_++c_-)/2. Centered first-variation algebra gives the FULL signed
matched-Cauchy current

    J_p=(epsilon delta(c_+-c_-)/2) p log(1/p)
                                      -delta^2 c_0 p(1-p).           (UCP5.5)

Here the negative additive charge is retained. This particular latent
example need not satisfy the single-valued Holder-color premise in
UCP1; (UCP5.5) is a direct finite calculation. Its rare positive gain
is O(p log(1/p)), in contrast to RGI's much larger logarithmic-tail
gain for the revealed Gaussian observation.

## UCP6. Genuine Cauchy future-position observation and the remaining gap

For kinetic order sigma=1, let L be a standard Cauchy velocity process.
The position component of a free future kinetic increment over horizon
h is

    integral_0^h (h-s)dL_s =_law C_(h^2/2).

This follows directly from the characteristic exponent
integral_0^h |(h-s)xi|ds=(h^2/2)|xi|. For a hidden phase point
(Y,V), the future-position observation alone is

    O_h=Y+hV+C_(h^2/2).                                 (UCP6.1)

An initial velocity current j changes this observation by hj. For
a prior with ONE fixed hidden velocity, subtract hV and apply UCP1.
Cauchy current scaling multiplies its spatial generator by h, while
the observation time t=h^2/2 has dt=h dh. Hence UCP1.2 is exactly the
full physical-current / horizon bound for this future-position
observation, with arbitrary singular spatial prior and fixed velocity.
The covariance clock and the terminal velocity are both undisclosed.

For an arbitrary phase prior, however, the projected hidden coordinate
is Y+hV and changes with h. Its posterior energy derivative contains
the additional transport of that projected prior; it is NOT (UCP3.1).
Nor does a general kinetic color remain a single-valued Holder function
of Y+hV. This theorem does not delete those terms.

There is a useful exact bookkeeping identity at the density level.
For an actual forward process dX=V dt, with a conserved hidden label,
put p(t,h,o)=E k_(a h^2/2)(o-X_t-hV_t). Then

    (partial_t-partial_h)p
       =the true current with observation increments hj
                                      -a h L_o p.        (UCP6.2)

The same identity holds for its label-weighted density. The common
transport terms cancel, but the current retains its full state
dependence and its sign; (UCP6.2) is not a closed scalar heat equation.
At a fixed physical time, UCP1 supplies no bound on the omitted
h-dependent-prior term. Establishing a paid actual-law balance, or a
full phase analogue that controls this term, is the next concrete
obligation. No unrestricted kinetic Holder conclusion is claimed.
