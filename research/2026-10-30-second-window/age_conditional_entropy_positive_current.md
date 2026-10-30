# A positive conditional-entropy current and its vanishing observation error

Date: 2026-10-30. Author: /root/age_entropy.
Status: complete algebraic/quantitative lemma; independent audit requested.
It supplies an exact current identity and an age-integrable error, not a
one-sided singular trace theorem or a resolution of the target.

## CEP1. One prior, one cohort and the actual fluxes

Let a finite latent measure of mass B carry a base variable z and a
velocity V in R^d. Let a second latent measure have density r0 with
0<=r0<=M, M>=1, and total mass L. Pass both through the SAME optional
base observation and the SAME independent centered velocity noise Z,
with E|Z|^2=S<infinity. Write Y=V+Z.

Let m(z,y), n(z,y) be the observed measures, and J(z,y), K(z,y) their
ACTUAL original-velocity currents. Thus J uses V, not the displayed y.
All formulas can be read as disintegrations with respect to a common
base measure. For the entropy-flux formulas, assume integral |V|^2 dmu
is finite; this sufficient condition is supplied by GMS. It pays the
logarithmically weighted base current by Cauchy--Schwarz and the same
cap estimate used in CEP7. The identities also extend whenever their
displayed fluxes are integrable. The error bound below itself uses only
S and the masses/cap, not an original velocity-moment constant.

At each base point write

    m=M0 a(y),   n=N0 b(y),   q=N0/M0,
    r=n/m=q f,   f=b/a,   Phi(u)=u log u-u+1.         (CEP1)

If N0=0 set all conditional-entropy quantities below to zero. Otherwise
a,b are probability laws. Since n<=M m, the phase ratio obeys r<=M,
even if the conditional ratio f has no uniform cap.

The base density and fluxes are M0,N0,J0=int J dy,K0=int K dy. The
Shannon perspective fluxes and their exact difference are

    F_phase=int [K log r+(1-r)J]dy,
    F_base=K0 log q+(1-q)J0,
    F_cond=F_phase-F_base.                           (CEP2)

The conditional entropy is

    D=N0 KL(b||a)=int e(z,y)dy,
    e(z,y)=N0 a(y)Phi(f(y))>=0.                      (CEP3)

In particular e is a genuine nonnegative observed kinetic measure,
not a signed difference of phase and base entropy densities.

## CEP2. The exact positive-current decomposition

There is the identity

    F_cond=int y e(z,y)dy+E(z),                      (CEP4)

where the error has the following latent expression, understood after
disintegrating over the observed base:

    E=-E_latent[ Z {r0 log r(z,Y)-r(z,Y)}
                                      | observed base].       (CEP5)

The conditional expectation in (CEP5) uses the finite old latent measure;
it is an unnormalized base current. To verify the formula, first note

    J=y m-E_latent[Z|z,y]m,
    K=y n-E_latent[Z r0|z,y]m.

Subtract int y m Phi(r)dy from F_phase. The remaining term is
-E[Z{r0 log r+1-r}|base]. The term E[Z|base] vanishes because the noise
is centered and independent of the latent sample and base observation.
Also int y m dy=J0 and int y n dy=K0 for that same reason. Directly
expanding log r=log q+log f now gives

    int y m Phi(r)dy-F_base=int y N0 a Phi(f)dy,

which proves (CEP4)--(CEP5). This derivation does not replace an actual
velocity current by the displayed velocity; it exhibits its exact debit.

## CEP3. A cap-and-noise bound with no conditional q loss

The error obeys

    ||E||_(L1(base))
       <=sqrt(B S M)
             [sqrt(4B/exp(2)+L log^2 M)+sqrt(L)].    (CEP6)

Indeed the Cauchy--Schwarz first factor is
sqrt(E_latent|Z|^2)=sqrt(B S). For the first term in (CEP5),

    E[r0^2 log^2 r(z,Y)]
       <=M E[r0 log^2 r(z,Y)]
       =M integral m r log^2 r
       <=M[4B/exp(2)+L log^2 M].                   (CEP7)

Here max_(0<=u<=1) u log^2 u=4/exp(2), while for 1<=u<=M,
u log^2 u<=u log^2 M. For the second term,

    E[r(z,Y)^2]=integral m r^2<=M L.                (CEP8)

Apply Cauchy--Schwarz to each term and use the triangle inequality.
Neither a lower bound for q nor a bound on log q is needed. In
particular the estimate remains valid when the recent base mass becomes
small or vanishes. The logarithm always pairs with the correct latent
r0, and its squared moment is paid before any limit is taken.

For actual recent cohorts M=1/h, with uniformly bounded old and recent
masses, and the SAME isotropic FVO noise of variance S=d R(h)^2,

    ||E_h||_1<=C R(h)h^(-1/2)[1+log(1/h)].          (CEP9)

At the kinetic collision scale R(h)=h^(1/sigma), 0<sigma<2, put
gamma=1/sigma-1/2>0. Then

    ||E_h||_1<=C h^gamma[1+log(1/h)],
    integral_0^delta ||E_h||_1 dh/h
          <=C_sigma delta^gamma[1+log(1/delta)] ->0. (CEP10)

This is stronger than mere age integrability. It is a bound for the
conditional-entropy CURRENT in L1, not for its spatial divergence.
The constant is independent of common base-observation widths.

## CEP4. Gaussian velocity observation makes the error exactly zero

For centered Gaussian noise with covariance R^2 I, the exact identities
are

    J=y m+R^2 grad_y m,
    K=y n+R^2 grad_y n.                              (CEP11)

The derivative contribution to the integrated phase entropy flux is

    R^2 int [grad n log r+(1-r)grad m]dy
       =R^2 int [-n grad log r+m grad r]dy=0.        (CEP12)

Thus in this case

    F_cond=int y e(z,y)dy EXACTLY.                  (CEP13)

One may prove (CEP12) first for compact velocity priors and positive
finite ratios, then pass by truncation and the integrability in CEP7--8;
the GMS finite moments also directly justify the standard cutoff
integration by parts. At a base point with N0=0 both sides are zero.
This identity is algebraic; it does not assert that Gaussian observation
has FVO's prior-uniform collision bound or scale generator.

## CEP5. A second exact expression for the isotropic FVO error

For the isotropic rational observation from IMO,

    p_R(z)=(d+1)c_d R^3/(R^2+|z|^2)^((d+3)/2),
    C_R(z)=c_d R/(R^2+|z|^2)^((d+1)/2),

the scalar Stein kernel is

    tau_R(z)=(R^2+|z|^2)/(d+1),
    grad_z[tau_R p_R]=-z p_R,
    tau_R p_R=R^2 C_R.                              (CEP14)

Consequently, if m_C=C_R*mu and n_C=C_R*nu after the same base
observation, the exact actual fluxes are

    J=y m_R+R^2 grad_y m_C,
    K=y n_R+R^2 grad_y n_C.                         (CEP15)

Integration by parts gives the equivalent error formula

    E=-R^2 int (n_C-r m_C) grad_y log r dy.          (CEP16)

The Cauchy density is a further common observation of p_R:
its Fourier ratio is (1+R|xi|)^(-1), a probability resolvent. Equivalently
C_R=R integral_R^infinity p_s ds/s^2. These identities verify that the
extra term in (CEP16) is a genuine change-of-observation commutator;
it cannot be deleted by calling p_R a Gaussian. Bound (CEP6) pays it
without needing a second moment of that additional Cauchy observation.

## CEP6. Monokinetic source carriers and the unresolved trace

At an exact base point where the old and recent conditional velocity
laws are the SAME delta_b, any common velocity observation gives f=1,
e=0 and F_cond=0. RSC supplies nonzero recent conditional mass on the
retained source carrier in d=1, in the required spacetime-a.e. sense.
The zero-mass convention also makes the full positive entropy quantities
well defined elsewhere; it does not assign an otherwise undefined
standalone conditional KL source difference there.

The new identity represents the conditional entropy by a nonnegative
kinetic measure and its actual current by the corresponding displayed-
velocity current plus a quantitatively vanishing error. For Gaussian
observation the representation is exact. For the collision-compatible
finite-variance FVO observation, the error is even integrable with dh/h
at the natural radius.

Nevertheless an L1-small current can have an uncontrolled divergence
against a sequence of source-carrier cutoffs with diverging gradients.
Likewise a nonnegative density and a flux vanishing on a measure's
singular carrier do not alone determine the sign of their boundary
trace. A valid use of (CEP4) on that carrier still needs a kinetic
one-sided trace/renormalization argument or a quantitative cutoff
estimate, with the exact physical-time and age terms retained. No
restriction of a continuity equation to the carrier is made here.
