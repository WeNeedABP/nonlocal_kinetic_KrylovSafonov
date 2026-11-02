# The remaining spatial transport is a precise coarse flux commutator

Date: 2026-11-02. Author: `/root/copy_current`.
Status: complete auxiliary candidate; independent audit requested.
This note isolates an actual bilinear transport term and pays the ORIGINAL
conditional color/velocity covariance by EBR. It does not give that remaining
term a favorable sign and does not remove any time, copy, or exit face.

Dependencies: EPM/CRP/EBR on one actual selected law; EBR final
`58cccc89ca4faf951889cf176e478cef7756d6d1`; SFC's standard reflected
additive copy and its exact directed balance. The old ILE note,
`../../immutable_initial_label_entropy_balance_20261026b.md`, frozen
`6f56dbe0f659a0255b67401345a3a03d3be2582a`, was read in full: its whole
SIGNED immutable-label replacement and signed zero-copy limit are already
established ideas, not contributions being claimed anew here.

## SFT1. Actual velocity exits, without a first velocity moment

Use the one conservative full-row kinetic law with X'=V, initial binary
label I, pure initial phase labels, bounded initial velocity |V_0|<=R_0,
and total actual information loss L. EBR gives

    integral_0^T E Var(I|X_t)dt <= C sqrt(L).             (SFT1.1)

Take R above a fixed structural threshold, in particular R>2R_0, and
let tau_R=inf{t:|V_t|>R} be the FIRST ACTUAL strict crossing of the closed
velocity ball, with infimum of the empty set equal to infinity. This
convention also makes its joint measurability in R a direct rational-time
debut argument for cadlag paths. Define the unnormalized
surviving spatial measures

    rho_t^R=E[1_(t<tau_R) delta_(X_t)],
    q_t^R=E[I 1_(t<tau_R) delta_(X_t)],

and the genuine exit measures on (0,T] times space

    beta_R^0=E[1_(tau_R<=T) delta_(tau_R,X_(tau_R))],
    beta_R^1=E[I 1_(tau_R<=T) delta_(tau_R,X_(tau_R))].

They have beta_R^1<=beta_R^0 and mass

    delta_R=beta_R^0(total)<=C T R^(-sigma).            (SFT1.2)

This is EBR's actual maximal weak-sigma estimate. The velocity overshoot
at tau_R is not bounded or erased: the spatial death trace uses the actual
X_(tau_R), which is continuous through every velocity jump. This is a
test of the unchanged law, not a law run with truncated jumps.

Before death the spatial velocity is bounded by R. Thus there are jointly
Borel conditional functions

    m_R(t,x)=E[I|X_t=x,t<tau_R],
    u_R(t,x)=E[V_t|X_t=x,t<tau_R],      |u_R|<=R,
    c_R(t,x)=Cov(I,V_t|X_t=x,t<tau_R).

Write j_R=u_R rho_R and j_R^1=(m_R u_R+c_R)rho_R. The pathwise transport
identity for X, including the true death, proves the exact measure equations

    partial_t rho_R+div_x j_R=-beta_R^0,
    partial_t q_R+div_x j_R^1=-beta_R^1.                (SFT1.3)

No integrable untruncated V, phase density, ordinary/source trace equality
at death, or regularity of m_R is needed. In particular the exit color
is beta_R^1/beta_R^0 on its OWN measure; it is not set equal to an arbitrary
ordinary Borel value of m_R.

## SFT2. The original covariance flux is paid by actual information loss

Let r_R(t)=integral m_R(1-m_R)d rho_R. Conditional-mean optimality, using
the FULL spatial posterior m(t,X_t) as a comparison estimator on survivors,
gives r_R(t)<=E Var(I|X_t). Also binary I gives exactly

    |c_R(t,x)|<=R E[|I-m_R||X_t=x,t<tau_R]
                 =2R m_R(t,x)(1-m_R(t,x)).

Consequently the vector measure C_R=c_R rho_R dt satisfies

    ||C_R||TV <=2R integral_0^T r_R(t)dt<=C R sqrt(L). (SFT2.1)

This is the actual unresolved transport flux in its UNSMOOTHED spatial
conditional law, and it is now small at every fixed R. It must not be
confused with the different coarse-observation covariance below.

## SFT3. An exact convolved spatial information identity

Let g_r be a positive smooth spatial probability density satisfying
|grad g_r|<=C_g r^(-1)g_r, with integrable first derivatives. A product
Student density is an explicit example. Set

    p=g_r*rho_R, q=g_r*q_R, b=q/p,
    J=g_r*j_R, J1=g_r*j_R^1, E_R,r(t)=integral q^2/p.

Choose the fixed lower threshold for R so delta_R<=1/2. Then rho_R has
positive mass at every time and p>0 everywhere. Quotient differentiation
gives |grad b|<=C_g/r because 0<=q<=p. Decompose

    J1-bJ = g_r*(c_R rho_R)+K_R,r,
    K_R,r=g_r*(m_R u_R rho_R)-b[g_r*(u_R rho_R)].       (SFT3.1)

The second term is EXACTLY

    K_R,r(t,y)=p(t,y) Cov(m_R(t,X_t),u_R(t,X_t)
                                      | X_t+G_r=y,t<tau_R),

where the conditioning uses the unnormalized surviving law. Thus it is a
coarse spatial transport commutator; the first term in SFT3.1 is the
different original conditional velocity covariance paid by SFT2.

The perspective chain rule for SFT1.3, followed by integration in y, gives

    E_R,r(T)-E_R,r(0)
       = 2 integral_0^T integral grad b dot K_R,r dy dt
         +2 integral_0^T integral grad b dot[g_r*C_R](t,y)dy dt
         +Exit_R,r.                                  (SFT3.2)

Here the exit functional retains ALL true source faces, including possible
time atoms. Its exact convention is as follows. On the time-nonatomic part
of the source it is

    integral [-2 b(t,y)(g_r*beta_R^1)(dt,dy)
                         +b(t,y)^2(g_r*beta_R^0)(dt,dy)].

At a time atom let a(y)=(g_r*beta_R^0({t}))(y),
s(y)=(g_r*beta_R^1({t}))(y), and p_-,q_- be the predeath densities.
Add, integrated over y,

    integral_0^1 [-2 b_theta(y)s(y)+b_theta(y)^2 a(y)]dtheta,
    b_theta=(q_--theta s)/(p_--theta a).               (SFT3.3)

Values at a zero endpoint denominator are assigned by a limiting value;
the single endpoint theta=1 has zero integration weight. The removed
population is a genuine subpopulation, so 0<=s<=a and 0<=b_theta<=1.
Formula SFT3.3 is simply the exact perspective difference along the removal
segment. It prevents silently dropping the Bregman remainder that would
arise from using only a pre- or postdeath derivative at a time atom.

In all cases |b^2-2bc|<=1 for b,c in [0,1], hence

    |Exit_R,r|<=delta_R.                              (SFT3.4)

The remaining original covariance term is bounded by C R sqrt(L)/r.
Spatial cutoffs and then monotone domain exhaustion justify integration
by parts: the fluxes have finite total variation, b is bounded, and its
gradient is bounded. The convolved equations are BV in time, with continuous
transport part; the perspective derivatives are bounded on 0<=q<=p.
Regularization by p+epsilon and passage under these bounds gives the stated
chain rule if desired, including singular continuous source times.

## SFT4. Compare the killed and full observations at their real time faces

Let E_X,r(t) be the information integral for the FULL spatial observation
X_t+G_r. The killed densities differ by a deleted subpopulation of mass at
most delta_R. The same removal-segment calculation as SFT3.3 gives

    |E_X,r(t)-E_R,r(t)|<=P(tau_R<=t)<=delta_R.          (SFT4.1)

Initially the populations agree. Define the complete spatial commutator

    K_R(r)=2 integral_0^T integral grad b dot K_R,r dy dt.

Combining SFT2--4 proves the actual-law comparison

    |E_X,r(T)-E_X,r(0)-K_R(r)|
                           <=C[R sqrt(L)/r+R^(-sigma)]. (SFT4.2)

Every quantity in K_R(r) is a conditional moment of the one genuinely
surviving population. No equation for a refitted law is asserted. At fixed
r, optimize R above its fixed threshold. For sufficiently small L this
gives an error of order

    (sqrt(L)/r)^(sigma/(sigma+1)).                     (SFT4.3)

This holds for ALL 0<sigma<2. It neither assumes nor manufactures a first
velocity moment when sigma<=1.

## SFT5. The exact spatial marginal of the compatible stable copy

For SFC's additive amplitude A, the spatial marginal kappa_h of the reflected
phase copy has characteristic exponent

    A c_(d,sigma) h^(1+sigma)|xi|^sigma/(1+sigma).

It is an isotropic spatial stable density at scale r_h=h^(1+1/sigma), up
to the fixed amplitude constant. It satisfies

    partial_h kappa_h=A h^sigma L_x kappa_h,
    |grad_x kappa_h|<=C h^(-1-1/sigma) kappa_h.        (SFT5.1)

The score statement was checked against the PRIMARY source on this date:
Hou--Zhang, [arXiv:2410.18614v2](https://arxiv.org/html/2410.18614v2),
Theorem 1.1 (1.13)--(1.14) and Remark 1.3, with constant additive multiplier.
Its spatial logarithmic bound, integrated in the other velocity variable,
gives SFT5.1 for this marginal. The Fourier exponent above also follows
directly by setting the velocity frequency to zero in SFC1. No heat-kernel
theorem for the arbitrary state-dependent ORIGINAL row is used.

Let E_X(t,h) be full spatial observed information with this kappa_h and
let b_X,p_X be its posterior and density. Its exact positive copy debit is

    partial_h E_X(t,h)=-A h^sigma D_X(t,h),
    D_X=integral p_X(y) integral |b_X(y+u)-b_X(y)|^2 nu(du)dy >=0.
                                                               (SFT5.2)

This is the constant stable-generator perspective identity. Its integral
on any positive copied rectangle is at most T/4 for binary labels, since
increasing copied noise loses only the available variance of I.

## SFT6. A precise full-phase versus spatial face decomposition

Write E_Z(t,h) for the immutable-label information observed with the FULL
joint phase copy k_h. Its spatial coordinate is exactly the observation
used in E_X(t,h), so

    J(t,h)=E_Z(t,h)-E_X(t,h)
          =E Var(E[I|O_x,O_v]|O_x)>=0.                (SFT6.1)

For the immutable initial label the SFC balance, with no live-color cross
or source term, is

    (partial_t-partial_h)E_Z=T_(k-A)^I.               (SFT6.2)

This is the same bounded-attached-label principle already proved in ILE,
now for SFC's unrevealed additive stable copy. It follows directly by
convolving the unchanged uncolored and I-colored weak equations and using
the exact SFC1 transport identity. Positive horizons make its centered
full-row currents integrable. All following formulas are first on h>=h0>0.

Define the actual four-edge functional

    B_J(h0,H)=integral_(h0)^H [J(T,h)-J(0,h)]dh
                         +integral_0^T[J(t,h0)-J(t,H)]dt.

Using E_Z=E_X+J and SFT5.2, the exact rectangle identity becomes

    integral_0^T integral_(h0)^H T_(k-A)^I dh dt
       = integral_(h0)^H [E_X(T,h)-E_X(0,h)]dh
         +integral_0^T integral_(h0)^H A h^sigma D_X(t,h)dh dt
         +B_J(h0,H).                                 (SFT6.3)

Replace ONLY the first displayed spatial time-face term by SFT4.2, using
an actual radius R(h) at each fixed copied horizon. Then

    integral_rectangle T_(k-A)^I
       =integral_(h0)^H K_(R(h))(h)dh
            +integral_rectangle A h^sigma D_X+B_J(h0,H)+Error,
    |Error|<=C integral_(h0)^H
             [R(h)sqrt(L) h^(-1-1/sigma)+R(h)^(-sigma)]dh.  (SFT6.4)

This explicitly isolates the unknown coarse spatial transport commutator,
the genuine positive spatial copy debit, and the CONDITIONAL-VELOCITY
information faces. Nonnegativity of J does not justify deleting B_J.

## SFT7. A legal quantitative diagonal and the remaining endpoint debt

For the sharp family L<=C alpha, take any fixed

    0<p<sigma/[2(sigma+1)], h_alpha=alpha^p,
    R_alpha(h)=h^(1/sigma) alpha^(-1/[2(sigma+1)]).

On h_alpha<=h<=H these actual radii exceed the fixed threshold for small
alpha. Both terms in SFT6.4 are at most
C alpha^(sigma/[2(sigma+1)])/h. Therefore

    |Error|<=C alpha^(sigma/[2(sigma+1)])log(H/h_alpha)->0. (SFT7.1)

The killing rules vary with h but always test the SAME original law;
joint measurability follows from the running velocity maximum and the
deterministic continuous radius function. No unproved conditional moment
bound or critical stable moment is inserted.

For each individual law, as h decreases to zero,

    J(t,0)=E B_t^2-E m(t,X_t)^2=r_X(t)-r_Z(t),
    integral_0^T J(t,0)dt<=C sqrt(L).                 (SFT7.2)

The zero-noise limits follow by bounded continuous comparison estimators
and approximation in L2 for the two actual priors. However SFT7.2 DOES NOT
give a uniform rate for J(t,h_alpha)->J(t,0) along the sharp family.
The phase-profile NBM trace rate is not automatically a spatial-only
trace rate: the spatial posterior m has no proved sharp modulus. Thus
the h_alpha face in B_J remains explicit in SFT6.4--7.1. The other three
J faces remain explicit as well.

## SFT8. Exact next mathematical obligation

The original color/velocity covariance at fixed spatial location is paid
by the genuine information loss, even for sigma<=1 after actual velocity
exit localization. The unresolved transport is the specifically displayed
coarse covariance of m_R and u_R, together with the spatial copy debit and
all J faces. A closing estimate must control that COMBINATION on the fixed
two-anchor family. Declaring m_R a transported classical scalar, replacing
the coarse covariance by c_R, or dropping nonnegative-J faces would be
invalid. This note establishes no positive communication or target theorem.
