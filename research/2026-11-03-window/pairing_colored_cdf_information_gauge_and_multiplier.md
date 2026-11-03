# Exact colored-CDF / information-current gauge and an actual multiplier calibration

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: complete positive-copy identity and auxiliary countercalibration.
No target counterexample or favorable information-current sign is asserted.

RVC and KCT now concern compatible actual stopped populations. Their
currents still differ. This note identifies the missing multiplier
and copy term exactly, then shows by an actual full-stable short-slab
example why the total variation of RVC's work alone cannot pay that
multiplier uniformly.

## CIG1. One positive copy and its physical-velocity population

Take a scalar population with immutable binary color, bounded alive
departure velocity \(|V|\le R_*\), and the actual finite phase source
and death conventions of RFC/RVC. Fix a positive spatial stable-copy
horizon \(z\). Its independent spatial increment has density
\(\kappa_z=g_{\ell_z}\), where
\(\ell_z=C A^{1/\sigma}z^{1+1/\sigma}\).

For the PHYSICAL-time calculation hold this independent spatial
increment fixed along each original path. Thus \(Y_t=X_t+G_z\)
has physical velocity \(V_t\), not the full reflected copy velocity.
This is a legitimate positive observation of the same original law;
every actual original row/history mark and every source is copied
together. Define
\[
 p_i(t,y)=E[W_t1_{\rm alive}1_{\{I=i\}}\kappa_z(y-X_t)],
 \quad
 j_i(t,y)=E[W_t1_{\rm alive}1_{\{I=i\}}V_t\kappa_z(y-X_t)],
\]
and let \(s_i\) be its actual copied spatial source. Put
\[
 p=p_0+p_1,\quad j=j_0+j_1,\quad b=p_1/p,\qquad
 G_i(t,y)=s_i(t,(-\infty,y]).
 \tag{CIG1}
\]
The total source CDF is \(G=G_0+G_1\). Below, the subscripts 0,1
always denote COLORS; \(G\) denotes the total source.

At fixed positive copy and on retained compacts with nonzero
surviving mass, \(p>0\), \(b\) and its spatial derivatives are
continuous. Atomless true source-time traces are treated by common
observation and then their continuous limit. Alternatively all
identities can first be read at a positive common time observation.
The exact phase balances give
\[
 \partial_t p_i+\partial_y j_i=s_i,\qquad
 \partial_t F_i=G_i-j_i,\quad \partial_y F_i=p_i .
 \tag{CIG2}
\]
No affine reaction, death or source-caused missing birth has been
deleted from \(s_i\).

This coarse copied population has its OWN MC chart. Its physical
velocity is bounded, so every current below is finite at fixed
positive copy. It is not obtained by smoothing a current directly
in an unrelated old chart. RVC's zero-observation chart is recovered
only through a separately lawful observation limit.

## CIG2. The exact physical information multiplier

Write
\[
 E(t,z)=\int_{\mathbb R}\frac{p_1(t,y)^2}{p(t,y)}\,dy,
 \qquad
 \mathfrak d=pj_1-jp_1 .
\]
The ordinary spatial continuity calculation gives
\[
 \partial_t E
  =\mathcal W_{\rm phys}+\Phi_b(s),\qquad
 \mathcal W_{\rm phys}
   =2\int b_y(j_1-bj)\,dy
   =2\int \frac{b_y}{p}\,\mathfrak d\,dy ,
 \tag{CIG3}
\]
where the COMPLETE source coefficient is
\[
 \Phi_b(s)=\int[2b\,s_1-b^2(s_0+s_1)] .
 \tag{CIG4}
\]
For a positive source its two coefficients have absolute value at
most one. A death enters with its actual negative sign and TRUE
POSTphase; in the stopped BCM case use KCT's
\[
 s_m=(p_{\rm alive}-m_{\rm alive})/\eta
                       -B_\eta-C_{\rm kill},
\]
with both corrections present.

Let \(c=F\circ G_{\rm chart}\), \(F=F_0+F_1\), be the total mass
CDF potential in the SAME coarse MC chart. Let \(\widehat T_1\)
be its color-one original-threshold RHF current, integrated against
a smooth unit-mass threshold test supported above \(R_*\).
On that threshold region its horizontal part is the full
\((p_1,j_1)\). The vertical component contributes zero to \(dc\),
but all threshold-cutoff faces remain in the WHOLE current product.

At smooth common observation, its complete work density is
\[
 \Omega_{F,1}
 =\operatorname{div}(c\widehat T_1)-c\operatorname{div}\widehat T_1
 =\frac{G p_1+\mathfrak d}{J}\,d\widehat t\,d\widehat x .
 \tag{CIG5}
\]
This is RVC13 summed over the first color index. It uses the actual
total mass source \(G\), which is generally nonzero after killing
or age weighting.

For a compact physical time/spatial test \(\chi\), change variables
through that SAME chart. With
\[
                         m=\frac{2b_y}{p},
 \tag{CIG6}
\]
the exact identity is
\[
 \int\chi\,2b_y(j_1-bj)\,dt\,dy
 =\left\langle\Omega_{F,1},
                    (\chi m)\circ G_{\rm chart}\right\rangle
       -\int\chi\,m\,p_1\,G(dt,dy).
 \tag{CIG7}
\]
The last notation means the cumulative-source time measure times
Lebesgue \(dy\), with its continuous positive-copy multiplier.
At a common smooth observation it is the ordinary displayed
integral; the observation limit defines the same complete source
product. The Jacobian \(J\) cancels in the integrated formula.
There is no remaining determinant denominator that bounds \(m\).

At fixed positive copy and compact output, \(m\) is bounded, so
CIG7 is a legitimate identity. Its bound depends on that copy,
the output compact and the lower observed density. It is NOT
uniform as the copy is removed. The relative kernel score gives
\(|b_y|\le C/\ell_z\), but leaves the factor \(1/p\). Even if
\(p\) has a favorable lower bound on a chosen core, the inverse
copy scale remains.

## CIG3. The full EWR current contains a further positive copy term

For the matched independent stable spatial copy,
\[
             \partial_z p_i=\mathfrak a'(z)L_\sigma p_i,
                         \qquad \mathfrak a'(z)>0 ,
\]
where \(\mathfrak a(z)\) is its exact stable scale parameter.
The symmetric stable generator normalization is kept in \(L_\sigma\).
Its quadratic-perspective identity gives
\[
 \mathcal H_z:=-\partial_z E
   =\mathfrak a'(z)
      \int_{\mathbb R}p(y)\int_{\mathbb R}
           [b(y+w)-b(y)]^2\,\nu_\sigma(dw)\,dy
                   \ge0.
 \tag{CIG8}
\]
This identity is first justified with the usual output cutoff and
then its actual integrable limit. At fixed positive copy all
derivatives are smooth; the perspective is bounded by total mass.

Thus the full EWR directed current is
\[
 \mathcal W_{\rm EWR}
      =\mathcal W_{\rm phys}+\mathcal H_z,\qquad
 (\partial_t-\partial_z)E
      =\mathcal W_{\rm EWR}+\Phi_b(s).
 \tag{CIG9}
\]
Equivalently the full reflected kinetic copy supplies its regression
velocity. In the inherited normalization its covariance uses
\(V+c_zX\), \(c_z=(\sigma+1)/(\sigma z)\); the output-dependent
translation drops from the covariance. That extra covariance is
exactly the copy contribution in CIG8.

Consequently CIG7 alone covers only the PHYSICAL part of EWR.
KCT transfers the complete current with all four faces; RVC
transfers its own CDF work. To infer a favorable EWR bound one
must pay the nonlinear multiplier and source product in CIG7
AND account for CIG8. LCA shows that the latter can retain the
entire positive large-copy information ledger.

## CIG4. An actual full-row calibration for the multiplier

The following example isolates the failure of a uniform estimate
of physical information work by the total variation of the CDF
work. It has actual full stable rows, genuine martingale profiles,
fixed velocity separation, small true profile energy and genuine
randomized stops. Its physical interval shrinks, so it does NOT
satisfy a fixed positive-age/macroscopic-duration premise.

Fix \(0<a<1/2\), a smooth compact probability density \(q\), and
an integer \(n\to\infty\). Put
\[
 q_n(x)=\frac{q(x)(1+a\cos nx)}{Z_n},\qquad
 Z_n=\int q(x)(1+a\cos nx)\,dx\longrightarrow1 .
\]
Let \(I\) be balanced, let \(X_0\) have this SAME \(q_n\) under
both colors, and set \(V_0=4I\). Drive velocity by one independent
constant isotropic symmetric \(\sigma\)-stable process \(L_t\):
\[
 V_t=4I+L_t,\qquad
 X_t=X_0+4It+\int_0^tL_s\,ds .
 \tag{CIG10}
\]
This is an actual admissible full-row law with fixed strict
ellipticity constants. Its initial phases lie in one fixed compact.
Define
\[
                 T_n=\frac{\pi}{4n},\qquad
                 \ell_n=n^{-2}.
\]
Choose the compatible positive stable copy horizon \(z_n\) so that
its spatial width is \(\ell_n\), keeping the copy amplitude fixed.

At \(t=0\) both spatial color laws are identical, even after the
copy, so \(E_n(0,z_n)=1/4\). At \(t=T_n\), the color-one deterministic
translation is \(\pi/n\). The integrated stable noise has scale
\(C T_n^{1+1/\sigma}\), hence \(n\) times that scale tends to zero.
The added copy also has \(n\ell_n\to0\).

For completeness, convolution by this combined noise changes
\(q_n\) by \(o(1)\) in \(L^1\). Indeed
\[
 \|q_n(\cdot-h)-q_n\|_1\le C\min(1,n|h|)
\]
uniformly in \(n\), after adjusting the constant for \(n\ge1\).
The rescaled combined noise has \(n\) times its size converging
to zero in probability. Bounded convergence applied to that
translation modulus proves the claim, without a first stable
moment. Translating the smooth envelope by \(\pi/n\) costs
\(O(1/n)\) separately.

Thus the terminal color densities are \(L^1\)-close to
\[
 \frac{q(y)}{2Z_n}(1+a\cos ny),\qquad
 \frac{q(y)}{2Z_n}(1-a\cos ny).
\]
The quadratic perspective is 1-Lipschitz in color \(L^1\).
Using the vanishing Fourier coefficients of \(q\) gives
\[
       E_n(T_n,z_n)\longrightarrow\frac14+\frac{a^2}{8}.
 \tag{CIG11}
\]
In the conservative law the physical source is zero. Therefore
\[
          \int_0^{T_n}\mathcal W_{{\rm phys},n}(t,z_n)\,dt
                         \longrightarrow\frac{a^2}{8}>0.
 \tag{CIG12}
\]

## CIG5. Genuine original profiles and randomized stops remain compatible

Choose a fixed smooth nondecreasing \(\chi\), zero on \(v\le1\),
one on \(v\ge3\), with Lipschitz constant at most one. Let
\[
                  U_n(t,v)=P_{T_n-t}\chi(v),
                  \qquad 0\le t\le T_n ,
 \tag{CIG13}
\]
where \(P\) is the SAME symmetric stable velocity semigroup.
This is a bounded classical backward solution, and
\(U_n(t,V_t)\) is its true bounded original martingale. It is not
a substituted profile at receiving points.

Its range lies in \([0,1]\), and its velocity Lipschitz constant
is at most one. Therefore, for \(\alpha_n=T_n<1\), it satisfies
the exact same-time FSG modulus:
\[
 |U_n(t,x,v)-U_n(t,y,w)|
 \le\min(1,|v-w|)
 \le (|v-w|^8+|x-y|^{8/(1+\sigma)})^{\alpha_n/8}.
\]
The upper stable maximal bound shows that the probability of
\(\sup_{t\le T_n}|L_t|>1/2\) is \(O(T_n)\). While that event has
not occurred, the semigroup tail bound gives the pointwise error
\[
                         |U_n(t,V_t)-I|\le C T_n .
\]
Choose one fixed sufficiently large \(K\), independently of \(n\).
The RFC fidelity threshold in \([K\alpha_n,2K\alpha_n]\) is then
not reached on that core. Add RVC's independent velocity threshold
in \([R,2R]\), with one fixed \(R>5\). The combined genuine death
probability is
\[
                            p_{d,n}\le C T_n.
 \tag{CIG14}
\]
The actual terminal profile error, expected square error and full
martingale bracket are \(O(T_n)\). For the bracket, use the bounded
martingale variance identity and its terminal label error.
All true receiving values and exit POSTphases are kept.

Static deletion and its actual death source change the time
integral in CIG12 by at most \(C p_{d,n}\), uniformly in the copy
width. The alive physical information work therefore still has
the positive limit \(a^2/8\). No inverse copy factor is needed
for this deletion ledger.

The alive supports have a fixed opposite-color velocity clearance:
the profile is independent of position and 1-Lipschitz, so their
velocity difference is at least \(1-4K\alpha_n\). Consequently the
KRC colored-CDF estimates hold uniformly at fixed \(K,R\), even
for this full-support spatial copy. No bad far spatial pair changes
that clearance.

## CIG6. Its complete CDF work has vanishing variation

The original spatial densities satisfy
\(\sup_{n,t\le T_n}\|p_n(t,\cdot)\|_\infty\le C_q\), since
additive displacement and the copy are probability convolutions.
The killed densities are dominated by the original ones.
Before death, \(|V|\le2R\), hence
\[
 |\mathfrak d|=|pj_1-jp_1|\le4R p^2,\qquad
 \int_0^{T_n}\int|\mathfrak d|\,dy\,dt\le C T_n.
\]
The only extra ordinary-alive source is its true death. Its
cumulative source satisfies
\(|G|(dt,y)\le B_0(dt,\mathbb R)\), and
\(\int p_1(t,y)\,dy\le1\). Thus
\[
                  \int p_1\,|G|(dt,dy)\le C T_n .
\]
By CIG5 and the actual change of variables, the COMPLETE total-CDF
work obeys
\[
                         \|\Omega_{F,1,n}\|_{\rm TV}
                                      \le C T_n\longrightarrow0 .
 \tag{CIG15}
\]
This is a bound on the whole work measure, including its true
source term. It is independent of the forward chart distortion.
One may add the normalized clock \(dt/T_n\) on the short buffer;
the chart stays in a common bounded region, while CIG15 is
unchanged.

The physical current in CIG12 stays order one. Therefore no
uniform estimate
\[
 |\text{physical information work}|
       \le C\|\Omega_{F,1}\|_{\rm TV}+o(1)
\]
can follow solely from these work-variation, fixed-\(K,R\)
clearance, small-energy and small-death premises at arbitrary
short scales. The unbounded multiplier and its source term in
CIG7 are mathematically necessary, not removable by naming the
same two colors.

The calculation can be restricted to an interior fraction
\([\varepsilon T_n,(1-\varepsilon)T_n]\): by continuity of the
limiting phase-shift information, choose a fixed sufficiently
small \(\varepsilon=\varepsilon(a)>0\) so that the gain remains
positive. The work and death bounds remain \(O(T_n)\). Thus
the issue is not a sharp endpoint convention.

## CIG7. Exact unresolved bridge

The calibration does NOT have a fixed positive physical age
uniformly in \(n\), nor a macroscopic physical duration. It is not
a target Hölder counterexample and does not rule out a new
positive-age or source-sensitive multiplier estimate. The copy
height also shrinks; CIG12 is a fixed-height physical-time slice,
not a claim of an order-one value after integrating a shrinking
copy-height interval.

The precise remaining task is to control CIG7's nonlinear
multiplier/source pairing, at the actual required joint
physical/copy limit, using an additional original-law mechanism.
Even such a control must be combined with the explicit nonnegative
copy contribution CIG8. Normality, Lipschitz colored CDFs,
canonical source-face transfer and KCT's copied-current transfer
do not by themselves provide that missing estimate.

Exact source versions:
RVC `pairing_randomized_fixed_velocity_binary_work.md`,
`0bdf8fe8a4b11ce565e1f8fc5d3025048f9b0b64`;
RFC `pairing_randomized_fidelity_continuous_clock_transfer.md`,
`5f5d0ffd7dba356623fee72f2c4e773e7ca0dc2d`;
KCT `alternative_stopped_broad_mixture_copy_current_transfer.md`,
`e2deac5b94b709d4e98cdf6826e0b44f1d364d1e`;
EWR `../2026-11-02-evening/root_exponential_rectangle_current_reduction.md`,
`eef042befe06f2fde5a5e206bba7b154bb39a08b`;
LCA `root_large_copy_current_asymptotic.md`,
`a65d9e5a73d3e7e3f0c0fa7614578907adf795ec`.
