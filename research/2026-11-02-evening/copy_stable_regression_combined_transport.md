# Stable-copy regression absorbs the spatial transport and copy debit exactly

Date: 2026-11-02. Author: `/root/copy_current`.
Status: complete auxiliary candidate; independent audit requested.
The regression and combined-flux route were developed with `/root`;
`/root/trace_geometry` independently checked the Fourier coefficient,
conditional first moment and cancellation. No sign estimate on the
remaining observed-velocity current is claimed.

Dependencies: SFC's reflected additive kinetic copy and exact directed
balance; SFT's actual velocity-exit spatial equations and exact source
functional; PST5's uniform spatial trace. The physical process keeps the
original full row. The sharp two-anchor initialization has bounded initial
position and velocity, as required below.

## RFX1. Conditional copy-velocity first moments exist for EVERY stable order

Let k_h(x,v) be SFC's reflected additive kinetic stable density, of amplitude
A>0 and 0<sigma<2. Set

    kappa_h(x)=integral k_h(x,v)dv,
    n_h(x)=integral v k_h(x,v)dv.

The second integral is absolutely convergent at every FIXED x, even when
the unconditioned first velocity moment is infinite. Here is the precise
primary-source check. Hou--Zhang,
[arXiv:2410.18614v2](https://arxiv.org/html/2410.18614v2), Theorem 1.1
(1.12)--(1.14), bounds the unit-time additive density by
C(1+|(x,v)|)^(-d-sigma-1): the remaining displayed profile factor is at
most one because d+sigma>1. Therefore

    integral |v| k_1(x,v)dv<=C(1+|x|)^(-sigma)<infinity. (RFX1.1)

More generally the conditional q-th moment is finite at every x for
0<=q<1+sigma. On compact x sets these moments are uniformly bounded,
and kinetic scaling gives the corresponding statement for each h>0.
In particular some q>1 is available for EVERY sigma>0; q=2 is obtained
by this argument only when sigma>1. This is not a finite global moment.

The same locally uniform integrable tail and continuity of k_h show that
n_h is continuous. It is locally integrable and defines a tempered vector
distribution. Reflection of the spatial coordinate preserves all these
claims.

## RFX2. The exact all-order linear regression

The copy equation in SFC is

    partial_h k_h-v dot grad_x k_h=A L_v k_h.

Integrating in v, in spatial distributions, gives

    partial_h kappa_h=div_x n_h.                      (RFX2.1)

To justify this without a global first moment, test by a compactly supported
smooth spatial function and truncate v. RFX1.1 pays the transport integral
on that spatial compact. The stable generator of a velocity cutoff at
radius N has uniform size O(N^(-sigma)), so its contribution tends to zero.
Time tests may be restricted to a compact positive-h interval. This proves
RFX2.1 with no unconditioned E|G_v| assumption.

The spatial marginal has exact scale h^(1+1/sigma), hence

    partial_h kappa_h=-c_h div_x(x kappa_h),
    c_h=(sigma+1)/(sigma h).                          (RFX2.2)

Joint isotropy makes n_h a continuous radial vector field: for every
orthogonal Q, n_h(Qx)=Q n_h(x). Thus
n_h+c_h x kappa_h is continuous, radial and distributionally divergence
free. Such a field vanishes. Indeed its radial flux through every sphere
is constant; continuity at zero forces that flux to be zero. In dimension
one the field is odd and has zero distributional derivative, with the same
conclusion. Therefore

    n_h(x)=-c_h x kappa_h(x),
    E[G_h^v|G_h^x=x]=-c_h x.                          (RFX2.3)

The expectation in RFX2.3 is the absolutely integrable conditional one
proved in RFX1. It is valid for all 0<sigma<2.

As an independent sign/coefficient check, the reflected characteristic
function is exp[-A c integral_0^h |eta-r xi|^sigma dr]. At eta=0 its eta
derivative is -((sigma+1)/(sigma h)) times its xi derivative. The integral
of r^(sigma-1) is finite for every sigma>0. For sigma=2 the coefficient
agrees with the familiar reflected Gaussian value -3/(2h).

## RFX3. The actual killed latent law and its centered observed flux

Use SFT's strict velocity crossing tau_R=inf{t:|V_t|>R}, with R above
the fixed initial threshold. The surviving phase subprobability is

    mu_t^R=E[1_(t<tau_R) delta_(X_t,V_t)],
    mu_t^{R,1}=E[I 1_(t<tau_R) delta_(X_t,V_t)].

Before death |V|<=R. If |X_0|<=M_0, then |X|<=M_R:=M_0+TR on this
surviving population. The original process and all its small jumps are
unchanged; these are unnormalized testing measures. Its true spatial
exit mass is delta_R<=C T R^(-sigma).

Convolve these two measures with the SAME full joint copy k_h, obtaining
p_Z^R(y,z), q_Z^R(y,z), b_Z^R=q_Z^R/p_Z^R. Their spatial marginals are
p_X^R=kappa_h*rho_R, q_X^R=kappa_h*q_R, b_X^R=q_X^R/p_X^R in SFT's
measure notation. Define the locally finite observed-velocity moments

    N_R(y)=integral z p_Z^R(y,z)dz,
    N_R^1(y)=integral z q_Z^R(y,z)dz.

RFX1 pays their absolute v integrals for each output y and locally uniformly
in y. Let j_R,j_R^1 be the original surviving physical spatial fluxes. The
regression formula gives exactly

    N_R=kappa_h*j_R-c_h[y p_X^R-kappa_h*(x rho_R)],
    N_R^1=kappa_h*j_R^1-c_h[y q_X^R-kappa_h*(x q_R)].  (RFX3.1)

The apparently nonintegrable output-y terms cancel in the CENTERED flux:

    Q_R:=N_R^1-b_X^R N_R
       =kappa_h*j_R^1-b_X^R(kappa_h*j_R)
         +c_h[kappa_h*(x q_R)-b_X^R kappa_h*(x rho_R)]. (RFX3.2)

Since the hidden surviving X,V are bounded and I,b_X^R lie in [0,1],

    |Q_R(t,h,y)|<=(R+c_h M_R)p_X^R(t,h,y).           (RFX3.3)

Thus Q_R is globally L1 even when N_R is not. This cancellation occurs
BEFORE taking absolute values. No bound on E|G_v| or on the indiscriminate
quantity integral |G_v||grad_x k_h| is used.

There is also the exact posterior representation

    Q_R=p_X^R Cov(I,O_v | O_x=y,t<tau_R)
       =integral (b_Z^R(y,z)-b_X^R(y))
                     (z-N_R(y)/p_X^R(y))p_Z^R(y,z)dz. (RFX3.4)

Both conditional first moments in this identity exist by RFX1. Its
conditional information is

    J_R(t,h)=integral |b_Z^R-b_X^R|^2 p_Z^R
                         =E_Z^R(t,h)-E_X^R(t,h)>=0.  (RFX3.5)

## RFX4. Transport and the positive spatial-copy debit are one observed flux

SFT's actual spatial continuity equations and RFX2.1 give

    (partial_t-partial_h)p_X^R=-div_y N_R-kappa_h*beta_R^0,
    (partial_t-partial_h)q_X^R=-div_y N_R^1-kappa_h*beta_R^1. (RFX4.1)

In particular the noise flux is ADDED to the physical flux in this directed
derivative. This is the exact cancellation of the coarse spatial transport
and positive spatial-copy debit that were separate in SFT6.

The quadratic perspective identity now gives, on positive-h rectangles,

    (partial_t-partial_h)E_X^R=W_R+Exit_R,
    W_R(t,h)=2 integral grad_y b_X^R dot Q_R dy.       (RFX4.2)

The spatial-copy logarithmic gradient bound and RFX3.3 make W_R absolutely
integrable at each fixed h>0. The true exit functional is EXACTLY SFT3's
continuous-source contribution plus its removal-segment integral at every
time atom. It has total absolute contribution at most H delta_R on a
rectangle of upper copied horizon H.

For the spatial integration by parts, retain a cutoff chi_N(y). The
uncentered entropy flux 2b_X^R N_R^1-(b_X^R)^2 N_R has magnitude at most
C[R+c_h(|y|+M_R)]p_X^R. Its cutoff boundary is at most a fixed positive-h
constant times the p_X^R mass in |y|>=N, and therefore tends to zero.
This justifies the cancellation even when the uncentered flux fails to
have a global first moment. Singular continuous death times and possible
time atoms are retained by the SFT source convention.

## RFX5. Full original current, all true J faces, and a small exit error

Let E_Z,E_X,J=E_Z-E_X denote the FULL original-law informations and their
conditional-velocity difference. Let B_f(h0,H) denote all four actual
rectangle edges, as in SFT6. For the immutable I, the exact SFC identity is

    integral_rectangle T_(k-A)^I=B_(E_Z).

Static deletion of a subpopulation of mass delta_R changes E_X(t,h) by
at most delta_R, uniformly in h; this is SFT4's exact perspective bound.
Initially the killed and full populations agree. Therefore

    integral_rectangle T_(k-A)^I
          =integral_rectangle W_R+B_J(h0,H)+Err_R,
    |Err_R|<=2(H+T)delta_R.                           (RFX5.1)

Proof: write E_Z=E_X^R+J+(E_X-E_X^R). Apply RFX4.2 to the first term.
The difference field contributes at most H delta_R on the terminal time
edge and 2T delta_R on the copied-horizon edges. The integrated true exit
source costs at most H delta_R. There is no need to assert a separate
common Markov equation for a normalized surviving population.

This removes SFT's explicit spatial-copy debit by combining it EXACTLY
with transport. The only remaining signed integral is the observed-velocity
covariance W_R, together with the three unremoved J faces after PST pays
the lower one. No sign has been assigned to W_R.

For the sharp family take ANY R_alpha increasing to infinity, and
h_alpha=alpha^p with a fixed p>0. PST5 pays
integral_0^T J(t,h_alpha)dt<=C_p/sqrt(log(1/alpha)). Thus

    integral_[0,T]x[h_alpha,H] T_(k-A)^I
       =integral_[0,T]x[h_alpha,H] W_(R_alpha)
          +integral_(h_alpha)^H [J(T,h)-J(0,h)]dh
          -integral_0^T J(t,H)dt+o(1).               (RFX5.2)

The exit error has no negative power of h_alpha; it was paid through the
complete true boundary comparison. R_alpha need not depend on h and no
special velocity/horizon diagonal is needed in this combined formulation.

For each fixed law and R, the zero-noise information limits also make the
COMPLETE SIGNED integral of W_R have a limit as h0 decreases to zero.
This follows from its own four-edge identity and the finite exit source.
Separate positive/negative or absolute integrability at h=0 is not asserted.
The original-profile NBM/FMC interfaces remain the route for an absolute
microscopic current statement.

## RFX6. What J alone actually bounds

For 1<q<min(2,1+sigma), put q'=q/(q-1)>2. On any fixed compact output
ball |y|<=Q and any fixed positive copied horizon, RFX1 and bounded latent
phase give a finite q-th observed-velocity moment. Holder and |b_Z-b_X|<=1
therefore give the legitimate local estimate

    |integral_(|y|<=Q) grad b_X^R dot Q_R dy|
      <=||grad b_X^R||_infinity
           J_R(t,h)^(1-1/q)
           [integral_(|y|<=Q) integral |z|^q p_Z^R(y,z)dzdy]^(1/q).
                                                               (RFX6.1)

Subtracting the conditional mean of z is optional here because
integral(b_Z-b_X)p_Z dz=0 at every y. The uncentered z in the displayed
local moment has a finite integral in this compact-y statement.
Outside the output ball, the EXACT centered formula RFX3.3 gives

    |integral_(|y|>Q) grad b_X^R dot Q_R dy|
       <=C h^(-1-1/sigma)(R+c_h M_R)
                                  integral_(|y|>Q) p_X^R(y)dy. (RFX6.2)

These estimates give genuine J control at fixed positive observation
scale and actual velocity cutoff. Their constants deteriorate as h
decreases or R increases. They do NOT supply a summable bound on the
combined current in RFX5.2. In particular no global second copy-velocity
moment is inserted for sigma<=1, and the new spatial reciprocal-square-root
logarithm cannot by itself absorb these constants.

The next closing obligation is a favorable estimate of W_R plus its three
true J faces on the fixed sharp two-anchor family, or a stronger interpolation
using the kinetic directed balance. This note provides the exact legal
combined expression in every dimension and every 0<sigma<2; it does not
establish the target estimate or an admissible counterexample.

## RFX7. Fixed-h constant spatial diffusion and a finite hidden linear coordinate

Root proposed the following equivalent form as a possible next pressure
route. At fixed h the spatial marginal obeys
partial_h kappa_h=A h^sigma L_x kappa_h. Thus RFX4.1 is equivalently

    partial_t p_X^R+div N_R=A h^sigma L_x p_X^R-kappa_h*beta_R^0,
    partial_t q_X^R+div N_R^1=A h^sigma L_x q_X^R-kappa_h*beta_R^1. (RFX7.1)

Both displayed spatial equations have the SAME constant stable diffusion.
Their transport fluxes are different; replacing N_R^1 by b_X^R N_R would
discard precisely W_R. No coefficient-field covariance has been set to
zero by this velocity integration.

Define the bounded hidden coordinate on the surviving law

    Y_h=V+c_h X,             |Y_h|<=R+c_h M_R.

Regression yields the exact finite-dimensional conditional-mean drift

    N_R/p_X^R=-c_h y+E[Y_h|O_x=y,t<tau_R],
    Q_R=p_X^R Cov(I,Y_h|O_x=y,t<tau_R).               (RFX7.2)

The first formula is affine in the output and a conditional average of
only d bounded hidden coordinates. It identifies a potential finite-
dimensional pressure interface, rather than an infinite collection of
radial coefficient fields. The second formula does not pay that covariance
or prove its sign. Conditional moments exist because the HIDDEN surviving
coordinates are bounded; they are distinct from the possibly infinite
conditional variance of the observed copy velocity at sigma<=1.

An actual evolution equation for these hidden coordinates still needs
care. At sigma<=1 the original untruncated V has no generally finite first
moment, and the genuine exit velocity V_(tau_R) can have infinite first
moment. One may not split a linear-coordinate equation into an allegedly
zero mean-jump term and a finite overshoot source. All cancellations in
RFX1--6 avoided such a split.

There is a legal bounded-test interface for pursuing the idea. Choose a
fixed smooth cutoff chi equal to one on B_1 and zero outside B_2, and put
psi_R(v)=v chi(v/R), componentwise. The centered original row gives

    |L_k psi_R|<=C Lambda R^(1-sigma),
    Gamma_k psi_R<=C Lambda R^(2-sigma),              (RFX7.3)

uniformly over every admissible predictable coefficient. The bounds follow
by Taylor expansion below mark radius R, boundedness above R, and the
original stable integrals. Therefore psi_R(V_t) has a genuine bounded-test
martingale/drift decomposition with finite quadratic jump energy for every
sigma>0, while it agrees with V on the surviving velocity ball. The true
overshoots stay inside that bounded test and are not erased.

For any component a_R=L_k psi_R, EBR's actual spatial posterior m gives

    integral_0^T |E[(I-m(t,X_t))a_R(t,Z_t)]|dt
                         <=C R^(1-sigma) sqrt(L).    (RFX7.4)

The same conclusion with the appropriate scaling holds for any fixed
bounded smooth velocity test. It is only a finite-test color replacement;
it does not close a pressure system or supply derivatives of m. A successful
use of RFX7 must keep the complete bounded-test equations, genuine exits,
the coarse covariance W_R, and the three remaining J faces together.
