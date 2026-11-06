# A randomized velocity-return cycle and its exact logarithmic sign

Date: 2026-10-25. Author: `/root/uniform_switching`.

**Complete auxiliary calculation, author checked; not a full-class coupling
cycle and not a proof or disproof of the target estimate.** This examines a
specific proposed renewal mechanism: launch an inward velocity difference,
run the pure baseline reset/doubling coupling until the velocity difference
first vanishes, and use the integrated velocity as a displacement toward the
spatial diagonal. The initial launch and all unmatched residual noise are
excluded here. Even in this favorable isolated model, the sign depends on
sigma. All returns and all spatial overshoots are retained.

## RA1 — The area is an explicit perpetuity

Fix sigma in (0,2) and kappa>0. From a positive velocity difference u the
pure chain jumps to 0 and 2u at equal rates kappa u^(-sigma); it is absorbed
at 0. Let tau be its absorption time. There are finitely many jumps almost
surely: the number N of doublings before the reset satisfies

    P(N=n)=2^(-n-1), n=0,1,... .

Set

    c=2^(1+sigma), p=1/(1+sigma), and E_j iid Exp(2 kappa).

The positive area A_u=int_0^tau V_t dt has the exact law

\[
 A_u\overset{law}=u^{1+\sigma}S,
 \qquad S=\sum_{j=0}^{N}c^j E_j.                       \tag{RA1.1}
\]

Indeed the holding time at 2^j u is (2^j u)^sigma E_j, independently
of the event type. Thus

\[
 S\overset{law}=E+B c S',                              \tag{RA1.2}
\]

where B is an independent Bernoulli(1/2) variable and S' is an
independent copy. Define also

\[
 W_n=\sum_{j=0}^{n}c^{-j}E_j,\qquad
 W=\sum_{j=0}^{\infty}c^{-j}E_j.                       \tag{RA1.3}
\]

Reversing the iid holding times gives the useful exact mixture

\[
 \mathbb E\phi(\epsilon S)
 =\frac12\sum_{n=0}^{\infty}2^{-n}
          \mathbb E\phi(\epsilon c^n W_n).             \tag{RA1.4}
\]

The variable W is positive, has an exponential moment, and has finite
positive p-th moment. Every W_n has density bounded by 2 kappa: convolve
the density of E_0 with the independent nonnegative remainder. The same
bound holds for W. These facts will control the logarithmic singularity
in the next calculation. The area S itself has infinite first moment;
replacing it by its mean is not permitted.

## RA2 — A bounded randomized launch removes the lattice effect

Let H, independent of all the variables above, have density

\[
 2p h^{-1-p}\mathbf1_{[1,c]}(h)\,dh.                  \tag{RA2.1}
\]

This is a probability density because c^(-p)=1/2. For epsilon_m=c^(-m),
the inward launch u=(epsilon_m H)^p, starting at spatial difference 1,
ends at spatial difference

    X_tau=1-epsilon_m H S,

and at velocity difference zero. Then the exact asymptotic is

\[
 \lim_{m\to\infty}\epsilon_m^{-p}
       \mathbb E\log|1-\epsilon_m H S|
 =\pi\mathbb E[W^p]\cot(\pi p).                     \tag{RA2.2}
\]

There is no conditioning on avoiding a spatial overshoot in this formula.
At every fixed epsilon, X_tau=0 has probability zero, so the displayed
logarithm is finite almost surely and integrable.

**Proof.** Write phi(z)=log|1-z|. Substitute n=m+k in RA1.4 and average
over H. Because epsilon_m^(-p)=2^m, the expression on the left before
taking the limit is

\[
 p\sum_{k=-m}^{\infty}2^{-k}
       \int_1^c h^{-1-p}\mathbb E\phi(hc^k W_{m+k})\,dh.
                                                               \tag{RA2.3}
\]

For each fixed k, W_(m+k) converges to W almost surely. The bounded
density estimate controls the logarithmic singularity at hc^k W=1;
the exponential moment controls its positive tail. Consequently the
expectation and the h integral converge for fixed k.

For completeness, uniformly in n>=0 and 1<=h<=c,

\[
 \mathbb E|\log|1-zW_n|||
 \le \begin{cases}Cz,&0<z\le1,\\
 C(1+\log z),&z\ge1.
 \end{cases}                                                   \tag{RA2.4}
\]

Here is a direct verification of the only delicate first bound. On
W_n<=1/(2z), use |log(1-zW_n)|<=2zW_n. On the complement the density
can be bounded by C exp(-b w), uniformly in n: tilt the convolution
by any b in (0,2 kappa), using the common finite exponential moment
of the remainder in RA1.3. After y=zw, the remaining integral is at
most C z^(-1) int_(1/2)^infinity exp(-b y/z)|log|1-y||dy, which is O(z).
For z>=1, split W_n below 1/(2z), in [1/(2z),2/z], and above 2/z;
the bounded density controls the middle logarithmic singularity, while
E|log W_n| is uniformly bounded because W_n>=E_0 and E W_n is bounded.
This proves RA2.4. It also gives uniform integrability for the fixed-k
limit just used.

The negative-k terms in RA2.3 are therefore dominated by C c^((1-p)k),
and the positive-k terms by C 2^(-k)(1+k). Dominated convergence gives

\[
 p\sum_{k\in\mathbb Z}2^{-k}
       \int_1^c h^{-1-p}\mathbb E\phi(hc^kW)\,dh
 =p\int_0^\infty t^{-1-p}\mathbb E\phi(tW)\,dt
 =p\mathbb E[W^p]J_p,                                  \tag{RA2.5}
\]

where the substitutions t=hc^k and then z=tW are justified absolutely,
and

\[
 J_p=\int_0^\infty\log|1-z|z^{-1-p}dz
     ={\pi\over p}\cot(\pi p).                         \tag{RA2.6}
\]

To verify the last identity, integrate by parts on the intervals on
either side of 1, with a symmetric deleted interval about 1. The two
boundary terms at 1 cancel in the limit, giving
J_p=p^(-1) PV int_0^infinity z^(-p)/(z-1)dz. Splitting at 1 and
substituting z=1/y above 1 gives

    PV int_0^infinity z^(-p)/(z-1)dz
      = int_0^1 (y^(p-1)-y^(-p))/(1-y)dy
      = pi cot(pi p).

The final equality is the classical cotangent partial-fraction identity;
it also follows by integrating the geometric series termwise and pairing
the terms 1/(n+p)-1/(n+1-p). This completes the proof.

## RA3 — Consequences, including the adverse overshoot term

Since p=1/(1+sigma), the leading logarithmic displacement is strictly
negative when sigma<1, zero when sigma=1, and strictly positive when
sigma>1. Thus a small inward launch followed by a pure velocity return
does not automatically contract the spatial coordinate: for sigma>1,
the rare long excursions and their full overshoots reverse its leading
logarithmic sign.

The same proof applies to phi_beta(z)=|1-z|^beta-1 for 0<beta<p. It gives

\[
 \lim_{m\to\infty}\epsilon_m^{-p}
    \big(\mathbb E|1-\epsilon_m H S|^\beta-1\big)
 =p\mathbb E[W^p]\int_0^\infty
          (|1-z|^\beta-1)z^{-1-p}dz.                   \tag{RA3.1}
\]

The integral divided by beta converges to J_p as beta decreases to zero,
by dominated convergence with beta restricted to a compact subinterval
of [0,p). In particular, for each sigma!=1, all sufficiently small fixed
positive beta have the same leading sign as RA2.2. This is a genuine
fractional-position-moment contraction for the isolated inward model
when sigma<1; it is expansion when sigma>1.

If the launch is inward with independent probability theta and outward
otherwise, the corresponding leading logarithmic coefficient is

\[
 {\pi\mathbb E[W^p]\over\sin(\pi p)}
       [1-\theta(1-\cos(\pi p))].                      \tag{RA3.2}
\]

Indeed the outward integral is
int_0^infinity log(1+z)z^(-1-p)dz=pi/[p sin(pi p)], by integration
by parts and the beta integral. Equal probabilities give the strictly
positive coefficient (pi/2) E[W^p] cot(pi p/2). Even below sigma=1,
negative drift requires theta>1/(1-cos(pi p)); an arbitrary residual
sign error cannot be dismissed.

## RA4 — Exact scope and unresolved bridge

This calculation deliberately supplies neither a cost for the initial
inward launch nor a uniform treatment of unmatched residuals. The
arbitrary-contrast kernels in the target can create sign changes during
the velocity-return excursion, and the scalar small-power capture theorem
does not preserve the one-sided area law RA1.1. The holding-time law and
area law here concern the pure reset/doubling chain only. They do not
describe the entire two-stage kinetic coupling from general starting data.

The bounded randomization is a rigorous way to remove the discrete scaling
oscillation in this particular cycle. It does not remove the adverse
overshoot sign above sigma=1, nor does it establish positive exact
full-state capture at a fixed budget. No obstruction to noncoadapted
terminal overlap or to the target Holder estimate is asserted.
