# A slower native fine diagonal transfers the complete signed tail

Date: 20 November 2026. Author: `/root`.
Identifier: **SFT34**.
Status: complete same-law, floor-free transfer lemma for the SOURCE-FROZEN
physical finite-tail tangent. It does not prove that the tail is positive,
or identify this frozen tangent with a full height action without the
separate receiving-height/source calculation.

Complete inputs read at this use: QFF34
**949ea65754b77b3dd9e5481fa1a77b6ed45585e1**; QMT34
**7bf5c6334bb2b4c6e899d802caa505eacb2f694b**, with audit
**077c71f42a2561f748e98c3e3899ec49f4c60921**; TDP34
**301a78ee51cf9631920dd14fe1927989dab99e2d**; and SFG34
**e2ee7ca3bf540b79bc180e7ff3d541058da119d3**. The native
law, immutable anchor label, actual receiver, original kernel and
classical j-first order are retained throughout.

## 1. A useful freedom in the already proved fine face

QFF's separation and bad-mass proof applies to EVERY m tending to
infinity with alpha m small. Its particular choice m=log L, where
L=log(1/alpha), is sufficient but is not required. Choose instead

    L=log(1/alpha),       m=sqrt(log L),
    p=c_p log L/L,        M_cap=alpha^(-K), K>1,
    e=exp(-B m),          B>8 sigma+2,
    delta=c_w log m/m,    0<c_w B<1,
    kappa=c_* delta^(1/(4-2 sigma)),
    w(h)=(H/h)^delta,     0<e<h<H<=1.                (SFT1)

Here H and the positive small c_* are structural and fixed before
alpha decreases. The small constant c_* can meet TQB's inner-error
allocation. Indeed kappa^(4-2 sigma)/delta=c_*^(4-2 sigma), while
kappa^(4-sigma) tends to zero. The original j limit is FIRST at
every fixed finite parameter tuple in SFT1.

The exact weight obeys

    w(e)=m^(c_w B+o(1)),
    w(e)/m ->0.                                      (SFT2)

Thus QFF's native fine face still vanishes. In addition, writing
E_alpha=p+alpha^p+alpha, for EVERY fixed N,A,D>=0,

    E_alpha e^(-N) kappa^(-A) delta^(-D) w(e) ->0.     (SFT3)

Here e^(-N) means the inverse power of the positive fine age e,
not the exponential function with exponent -N. To verify SFT3,
alpha^p=L^(-c_p), p=O(log L/L), and

    log[e^(-N) kappa^(-A) delta^(-D) w(e)]
                              =NB sqrt(log L)+O(log log L)
                              =o(log L).

The small error E_alpha decays as a fixed positive power of L,
up to a logarithm. This proves the claim. More generally any
m tending to infinity with m=o(log L) has the same property if
log m=o(log L), as is automatic. No original PDE coefficient or
physical law has changed when the analysis diagonal is slowed.

QFC's cap factor also remains valid: p^2 log(1+tau M_cap)->0.
All source errors of the form a fixed power of kappa^(-1) times
sqrt(p), and the QMT critical-age error, still vanish. This does
not authorize an arbitrary extra power of the native cap itself.

## 2. The exact source-frozen tail functional

Fix one physical time and the SAME actual finite latent carrier mu
on (z,I), including the immutable original cohort label I. Its mass
is at most one. Let f_i and g_i be nonnegative bounded features,
at most one, and set

    a_i=K_h[f_i mu],      b_i=K_h[g_i mu],
    E(f,g)=sum_i int |f_i-g_i|dmu.                  (SFT4)

In the native application f_i=(1+tau rho_(M_cap)(H_i))^(-p) and
g_i=1_(I=i). For a conservative continuation after the true stop,
the comparison also includes the at most constant times exit
probability, which disappears in the declared j-first limit.

Let r_z(w) be the actual nonnegative even residual row after its
declared common stable reserve has been removed, with
0<=r_z(w)<=C_0. It may depend measurably on all the actual time,
phase, alpha, j and already chosen feedback law. No continuity
or label-wise equality of conditional rows is assumed. Define

    j_R(w)=c_(d,sigma) int_0^infinity
       [1-(1+theta/R^2)^(-L_cut)]
                   theta^(-1-sigma/2) gamma_theta(w)dtheta,
    R(h)=kappa h^(1/sigma),
    L_tail phi(z)=int r_z(w)j_R(w)[phi(z+D_0w)-phi(z)]dw.
                                                               (SFT5)

The fixed cutoff exponent is the one required by TQB; the proof
uses only

    int j_R <=C R^(-sigma),    j_R(w)<=C|w|^(-d-sigma). (SFT6)

These are SFG's positive full-mark decomposition. Put

    C_i(f)(y)=int f_i(z,I)mu(dz,dI) int r_z(w)j_R(w)
                    [K_h(y-z-D_0w)-K_h(y-z)]dw,
    T_0(a)=[a_1/(a_0+a_1)]^2,
    T_1(a)=[a_0/(a_0+a_1)]^2,
    Tail_h^fr(f)=sum_i int T_i(a)(y) C_i(f)(y)dy.    (SFT7)

This is the complete NONLINEAR source-frozen tangent, including
the change of optimal classifiers when f changes. For the passive
features g_i, it is exactly the signed Tail in TQB/TNF. For native
features f_i, the receiving feature in SFT7 is still its SOURCE
value f_i(z,I). That distinction is explicit and essential.

## 3. Finite physical marks give relative domination

For fixed V>=1 restrict the w integral in SFT7 to |w|<=V, and
call its signed latent kernel L_(h,R,V;z). TDP's full-tail
translation estimate, with M_*=2(d+sigma), gives

    |L_(h,R,V;z)(y)|
       <=C R^(-sigma)(1+V h^(-1/sigma))^(M_*) K_h(y-z).
                                                               (SFT8)

Indeed each shifted K_h is bounded by the displayed polynomial
multiple of the unshifted kernel, and the complete tail rate is
bounded by SFT6. No receiver is truncated, and no moment of mu
is used. This is a bound for the actual r_z, not an averaged or
replacement coefficient.

Apply QMT's signed-kernel lemma to this SAME latent carrier and
both changing quadratic tests. It gives

    |Tail_(h,V)^fr(f)-Tail_(h,V)^fr(g)|
      <=C kappa^(-sigma)h^(-1)
                    (1+V h^(-1/sigma))^(M_*) E(f,g). (SFT9)

There is no colour floor. A Gaussian observer without the verified
relative translation bound cannot be substituted into this argument.

## 4. Every larger physical mark is retained and paid

For the complementary marks |w|>V, bounded tests and features,
unit observation mass, and SFT6 give separately for f and g

    |Tail_(h,>V)^fr(f)|+|Tail_(h,>V)^fr(g)|<=C V^(-sigma).
                                                               (SFT10)

The constant is independent of h, R, alpha and j. In particular
this uses the full original stable outer tail, not its much larger
total rate R^(-sigma). Both sides retain their own actual optimal
classifier. SFT7 splits exactly into the two mark pieces because
the classifiers are fixed by the complete observed input, rather
than recomputed after a mark truncation.

Let 0<=psi(t)<=1 and 0<=t<=T. Since delta<1/2 eventually,

    int_e^H w(h)dh<=H/(1-delta)<=2H.

Therefore the integrated price of SFT10 is at most CTH V^(-sigma).
The cutoff V is used only in this estimate; it is not part of the
physical law, the observer, or the native feedback experiment.

## 5. Complete signed-tail transfer on the actual native history

Suppose the original native budgets on this actual law give, at
every fixed finite tuple and after its classical limit,

    sup_(0<=t<=T) E(f(t),g(t))<=C_T E_alpha+o_j(1).  (SFT11)

This is QFF6, plus the already paid true-exit correction if the
conservative TNF carrier is used. For each FIXED V, integrate SFT9:

    int_0^T int_e^H psi w |Tail_(h,V)^fr(f)-Tail_(h,V)^fr(g)|dhdt
      <=C_(T,V) E_alpha kappa^(-sigma) e^(-M_*/sigma)
                                         [w(e)-1]/delta+o_j(1).
                                                               (SFT12)

Every finite j remainder is first sent to zero with e,kappa,delta
and V held fixed. The right side then tends to zero by SFT3.
Combining SFT10--12 proves, for every V>=1,

    limsup_(alpha->0) limsup_j
       int_0^T int_e^H psi w
                |Tail_h^fr(f)-Tail_h^fr(g)|dhdt
                                      <=C T H V^(-sigma).

Now let V tend to infinity ONLY in this numerical bound. We obtain

    lim_(alpha->0) limsup_j
       int_0^T int_e^H psi w
                |Tail_h^fr(f)-Tail_h^fr(g)|dhdt=0.   (SFT13)

The same conclusion holds on a measurable subregion of this
time/age rectangle, including the shrinking wedge. It is uniform
over all actual rows with the declared structural bounds and over
all actual laws satisfying SFT11. Thus it can be applied AFTER a
new drift-preserving law has been constructed and its own native
budgets verified. It does not transfer an estimate between laws.

## 6. What this closes, and what it does not

The slower fine choice removes the complete full-tail obstruction
to comparing the SOURCE-FROZEN native feature tangent and the
actual passive cohort tangent, with both nonlinear tests and all
physical marks retained. In particular a drift-preserving selector
may optimize the frozen-feature functional, whose source features
are deterministic, and its achieved value may then be transferred
on that SAME resulting law using SFT13.

To use this for the target, one still needs a favorable bound on
one of those actual tangents, or an exact receiving-height/source
action comparison followed by a favorable signed estimate. The
measurable row may correlate with the hidden label after observation;
SFT13 does not turn its signed action into a positive convolution
action. The ODP constraint preserving the original W drift also
remains in force, and its component parallel to delta^2 W is not
removed by this transfer. No complete target solution is claimed.
