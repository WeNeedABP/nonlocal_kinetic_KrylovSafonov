# Exact positive matrix-potential factorization of every frozen row

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: exact operator and forward-measure identities, using SDK's bounded
Stein kernel. No local Brownian kinetic equation for the original density
is inferred. The transport remains on the original measure.

Use `sigma in (0,2)`, `alpha=sigma/2`, and the normalized Gaussian mixture

    integral_0^infinity g_Q(w) c Q^(-1-alpha)dQ
                        =|w|^(-d-sigma).

Here g_Q has covariance Q I_d. Freeze one even row multiplier k(w),
`lambda<=k<=Lambda`, and write

    a_k(Q)=integral k(w)g_Q(w)dw,
    p_(k,Q)(z)=k(sqrt(Q)z)g_1(z)/a_k(Q).

Let tau_(k,Q) be the SDK Stein kernel for this normalized tilt, with ONE
fixed choice of structural lower/upper tilt bounds and Gaussian-component
weight for the whole family. Its ellipticity constants are denoted ell,L.

## PMP1. A coherent scalar finite-variance observation

For R>0 define the nonnegative scalar kernel

    J_R(w)=c integral_0^(R^2) Q^(-alpha)
                            integral_0^1 g_(Qu)(w)du dQ.  (PMP1)

It is locally integrable, with total mass

    Z_R=integral J_R=c R^(2-sigma)/(1-alpha).              (PMP2)

Consequently `Psi_R=J_R/Z_R` is a probability observation kernel. It is
isotropic, even, and has covariance

    [(1-alpha)/(2(2-alpha))] R^2 I_d.                     (PMP3)

This follows by integrating the covariance Qu of each Gaussian component:
the u integral contributes 1/2. All its higher moments are finite. The
kernel scales as `J_R(w)=R^(2-d-sigma) J_1(w/R)`.

## PMP2. The exact uniformly positive matrix kernel

Define

    N_(k,R)(w)
      =c integral_0^(R^2) Q^(-alpha) integral_0^1
          tau_(k,Q)(w/sqrt(Qu)) k(w/sqrt(u))
                                      g_(Qu)(w) du dQ.   (PMP4)

Values at w=0 may be chosen arbitrarily on a null set when the integral
is infinite there. It is a symmetric positive matrix kernel and satisfies

    lambda ell J_R(w) I_d
       <=N_(k,R)(w)<=Lambda L J_R(w) I_d                 (PMP5)

almost everywhere. Thus its matrix bounds use ONE common scalar
observation kernel, with constants independent of the row and R.
Also N_(k,R) is increasing in R in Loewner order, since its unnormalized
integrand is positive and its SDK choice is fixed as Q varies.

This is a receiving-velocity kernel: the frozen row k is kept at the
original departure state. PMP5 does not assert source-receiver symmetry.

## PMP3. Exact decomposition of the physical generator

For a bounded C^2 test phi with bounded derivatives, let

    L_k phi(v)=integral [phi(v+w)-phi(v)-appropriate centered subtraction]
                                  k(w)|w|^(-d-sigma)dw.

Equivalently use the centered second difference. Split the Gaussian
variance mixture at Q=R^2. The remaining large-Q channel has jump kernel

    K_(k,>R)(w)=k(w)c integral_(R^2)^infinity
                                   Q^(-1-alpha)g_Q(w)dQ

and finite rate

    integral K_(k,>R)<=Lambda c R^(-sigma)/alpha.           (PMP6)

Call its ordinary finite-rate jump generator L_(k,>R). Then the EXACT
identity is

    L_k phi(v)
       =(1/2) integral N_(k,R)(w):D^2 phi(v+w)dw
                                      +L_(k,>R)phi(v).   (PMP7)

To prove it, at each fixed Q use SDK's dilation density. Its scaled weak
forward equation gives

    integral phi(v+w) [k(w)g_Q(w)/a_k(Q)]dw-phi(v)
       =(Q/2) integral_0^1 integral
            tau_(k,Q)(w/sqrt(Qu)):D^2phi(v+w)
                [k(w/sqrt(u))/a_k(Q)]g_(Qu)(w)dw du.

Multiply by `a_k(Q)cQ^(-1-alpha)dQ` and integrate Q<=R^2. The normalizer
a_k(Q) cancels exactly, yielding PMP4 and PMP7. Bounded Hessian and the
finite integral `integral_0^(R^2)Q^(-alpha)dQ` justify Fubini. This proof
uses only SDK's weak dilation identity, not a formal Taylor remainder or
an unproved path realization.

The large-Q channel is retained as a positive finite-rate channel. It has
not been removed from the original operator.

## PMP4. Exact forward equation and its limitation

Let mu be any finite actual kinetic population, including a positive
history-weighted population with the actual own-history rows retained.
At each base point (t,x), average the kernels PMP4 over its departure
velocities and histories. Let

    F_R(t,x,dv)=integral N_(k,R)(v-v_0) mu(t,x,dv_0),
    g_R=Psi_R *_v mu.

These are respectively a symmetric matrix measure and a scalar positive
measure in the base variables, with ordinary locally integrable densities
in the receiving velocity. Matrix domination PMP5 and disintegration give

    F_R=Z_R A_R g_R,
    lambda ell I_d<=A_R<=Lambda L I_d.                    (PMP8)

No spatial density is assumed. Each population may have a different
conditional A_R because its actual history weights differ.

The exact distributional forward equation is

    (partial_t+v.grad_x)mu
        =(Z_R/2) sum_ij partial_(v_i)partial_(v_j)
                               (A_R,ij g_R)
                     +L_(>R)^*mu+the retained source.    (PMP9)

The finite-rate term has total variation at most `C R^(-sigma)mass(mu)`.
The matrix flux is globally integrable in velocity by PMP2 and PMP5, so
PMP9 needs no original first or second velocity moment.

Crucially the left side contains mu, while the elliptic matrix flux
contains its observed version g_R. Replacing mu by g_R in the transport
or time derivative would be a different equation. In particular PMP9
is not an immediate application of a local Brownian kinetic theorem.
Convolving the whole equation with another observation also convolves
both its flux and its transport current, whose exact commutator must
then be retained.

## PMP5. The full Riesz-potential form when d+sigma>2

If `d+sigma>2`, the positive increasing limit R->infinity is finite
for w!=0 and

    J_infinity(w)
        =(c/alpha) integral_0^infinity r^(-alpha)g_r(w)dr
        =C_(d,sigma)|w|^(2-d-sigma).                     (PMP10)

The Gaussian integral is finite at infinity precisely under the displayed
dimensional condition. Thus

    c_*|w|^(2-d-sigma) I_d
       <=N_(k,infinity)(w)<=C_*|w|^(2-d-sigma) I_d.        (PMP11)

For compact smooth tests, PMP7 passes to this limit and its finite-rate
term tends to zero. Local integrability at w=0 follows from sigma<2;
at infinity the compact Hessian test and PMP11 justify passage. The
corresponding matrix flux is locally finite even if its total velocity
mass is infinite. This yields an exact uniformly elliptic matrix acting
on a velocity Riesz potential of order 2-sigma in the forward equation,
with the original measure still retained in transport.

There is also an explicit first divergence away from w=0:

    div_w N_(k,infinity)(w)
      =-w |w|^(-d-sigma) integral_0^1
                                  u^(alpha-1) k(w/sqrt(u))du
      =-2w |w|^(-d-sigma) integral_1^infinity
                                      r^(-1-sigma)k(rw)dr. (PMP12)

Indeed SDK15 gives the first divergence before Q integration, and the
full Gaussian mixture then supplies the original stable kernel. The
formula is distributional with the centered principal-value interpretation
when sigma>=1; the vector is odd and its centered test integral is locally
integrable because sigma<2. There is no source-receiver interchange.

When `d+sigma<=2`, the full matrix potential diverges in its coarse
Gaussian part. The finite-R identity PMP9 remains valid in every case,
so no divergent full potential is used there.

## PMP6. Scope

PMP supplies a coherent positive matrix factorization of the ENTIRE
small-Gaussian-variance channel and a retained bounded-rate complement.
It has no Taylor remainder and no hidden change of the physical row.
It may be useful in a scale/covariance rectangle because N_(k,R) itself
is monotone before normalization.

The normalized coefficient A_R, the observation g_R, and the receiving
velocity current all vary with R. Their entropy potentials do not acquire
a telescope merely from PMP5. A proof still has to connect the observed
matrix flux to the original physical-time/base trace and retain the
finite-rate source and all commutators. No unrestricted regularity or
singular-base exclusion is claimed here.
