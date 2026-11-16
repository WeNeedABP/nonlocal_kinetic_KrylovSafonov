# A transverse moving product source has a full-mark reference gain

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **TMP26**, version 1.
Status: complete conditional reference-map theorem; independent audit requested.
Dimension one, with positive Sobolev gain for 0<sigma<1.
The moving sender is genuine; propagation in the theorem is still the
CONSTANT kinetic stable reference. No actual-propagator replacement is made.

FTC26's fixed spatial carrier can be replaced by an arbitrary bounded-speed
parent path when a positive product receiver slice is uniformly separated
from that parent speed. A direct intercept change of variables supplies
the needed time/velocity averaging identity. No general Calderon or
Carleson theorem for an unseparated moving graph is assumed. The entire
large physical tail is retained as an explicit zeroth-order source.

## 1. Exact moving source and result

Fix H,R<infinity, 0<sigma<2 and a0>0. Let X:[0,H]->R be absolutely
continuous, with

    |X'(s)|<=R for almost every s.

Let eta be a bounded probability density supported in [R+2,R+3].
For any measurable original-even label

    |a(s,v,w)|<=M,       a(s,v,w)=a(s,v,-w),

consider the literal moving product source and reference map

    B_s(dx,dv)=delta_(X(s))(dx)eta(v)dv,

    F(t,dx)=proj_x int_0^t S_(t-s)^* L_(a_s)^* B_s ds,
    0<t<H,                                             (TMP1)

where S_h has backward generator v partial_x+a0 L_0 and
normalized stable symbol -|zeta|^sigma. A bounded source gate
or intensity can be absorbed into a. Dependence of the label
on the whole fixed parent path is allowed for this deterministic
estimate.

For spatial frequency N<=|k|<2N, N>=2,

    ||P_N F||_(L2((0,H) times R))
      <=C M sqrt(H)(1+||eta||_infinity+||eta||_2)
          {N^[(sigma-1)/(2(1+sigma))]
                    +N^[-sigma/(2(1+sigma))]}.          (TMP2)

Constants may depend on R,H,sigma,a0. They do not depend on
higher derivatives, variation or oscillation of X', on
derivatives of the label, or on physical mark cutoffs.

In particular, for 0<sigma<1 and

    0<=alpha<min(sigma,1-sigma)/(2(1+sigma)),

F belongs to L2_t H_x^alpha with a structural bound.
The statement includes the ENTIRE physical tail.
No positive gain is claimed by TMP2 for sigma>=1.

The same result holds for a finite mixture of paths satisfying
the same speed bound, with its mass multiplying the bound.
All actual source masses and intensity factors are retained.

## 2. The exact transverse ballistic averaging identity

Let f(s,v) be square integrable, supported in s in [0,H] and
velocities v>=R+1. Define the unweighted ballistic source integral
over all output times by

    Tf(t,x)=int ds dv f(s,v)
                         delta(x-X(s)-(t-s)v).           (TMP3)

At fixed v, set

    a=X(s)-s v.

The map s->a is strictly decreasing and absolutely continuous,
with derivative X'(s)-v<=-1. It is one-to-one on [0,H].
Let s=s(a,v) be its measurable inverse on its image and set

    G(a,v)=f(s(a,v),v)/[v-X'(s(a,v))],

extended by zero outside that image. The one-dimensional
change-of-variables formula gives

    Tf(t,x)=int G(x-tv,v)dv,

    ||G||_2^2
       =int ds dv |f(s,v)|^2/[v-X'(s)]
       <=||f||_2^2.                                   (TMP4)

No derivative of X' is taken. Null sets at which X' is undefined
are harmless in this absolutely continuous change of variables.

Fourier transform in x, followed by Plancherel in t, gives the
EXACT free averaging identity

    int dt dk |k| |(Tf)^hat_x(t,k)|^2
                            =C int da dv |G(a,v)|^2.    (TMP5)

Indeed (Tf)^hat_x(t,k)=int exp(-iktv)Ghat_a(k,v)dv;
for each k nonzero, the change of time Fourier variable has
Jacobian |k|. Thus on the spatial N block,

    ||P_N Tf||_(L2_(t,x))<=C N^(-1/2)||f||_2.            (TMP6)

The same proof holds for a fixed shifted receiver v+c whenever
its entire support remains at least one above the parent speed
range. This is a true transversality condition, not a substitution
of an instantaneous or averaged parent velocity.

## 3. Smooth age and stable reference factors preserve this bound

Choose a smooth dyadic age partition chi(h/b), supported in
b/2<=h<=2b, and write

    A_(k,b)(h)=chi(h/b)
         exp[-a0 |k|^sigma h^(1+sigma)/(1+sigma)],
    D=N^sigma b^(1+sigma).

Its Fourier expansion in the scaled age has the form

    A_(k,b)(h)=int beta_(k,b)(lambda)
                                  exp(i lambda h/b)d lambda,

    sup_(N<=|k|<2N)|beta_(k,b)(lambda)|
       <=C_L exp(-cD)(1+|lambda|)^(-L).             (TMP7)

To verify it, differentiate the compactly supported function
chi(r)exp[-a0 |k|^sigma b^(1+sigma)r^(1+sigma)/(1+sigma)]
in r. Every derivative is bounded in L1 by a fixed polynomial
in D times exp(-c_0D); absorb the polynomial into exp(-cD).
Take L>1.

For each lambda, exp(i lambda(t-s)/b) multiplies the output
by exp(i lambda t/b) and replaces f(s,v) by
exp(-i lambda s/b)f(s,v). The latter has the SAME L2 norm
and remains independent of the spatial frequency k. TMP6
therefore applies. The remaining beta_(k,b)(lambda) is only
a bounded spatial Fourier multiplier. Minkowski in lambda
and TMP7 yield

    ||age-band reference map||_2
                           <=C N^(-1/2)exp(-cD)||f||_2. (TMP8)

The frequency-dependent Fourier coefficient has not been
inserted into the transformed source. This order of operations
is essential to retain TMP5.

## 4. All small physical marks, with their exact paired cancellation

For fixed w, take f_w(s,v)=a(s,v,w)eta(v). Its L2 norm is at
most M sqrt(H)||eta||_2. The physical multiplier is
cos(hkw)-1.

For |w|<=min(1,1/(Nb)), insert that multiplier in A_(k,b).
Its scaled-age Fourier coefficients obey TMP7 with the
additional factor C(Nb|w|)^2. This follows by differentiating
chi(r)exp(-c_k r^(1+sigma))[cos(kbw r)-1]:
when |kbw|<=2, each of its finitely many derivatives has the
same quadratic bound. Thus TMP8 has this extra factor.

For 1/(Nb)<|w|<=1, write the cosine as its two shifted
ballistic velocities v+w and v-w, minus the original velocity.
All three supports lie above R+1, because eta is supported
in [R+2,R+3]. TMP8 applies to every term with the SAME constants.

Minkowski over the complete interval |w|<=1 gives a factor
bounded by C(Nb)^sigma:

    int_(|w|<=min(1,1/(Nb))) (Nb|w|)^2 nu_sigma(dw)
       +int_(1/(Nb)<|w|<=1) nu_sigma(dw)
                               <=C_sigma (Nb)^sigma.       (TMP9)

When Nb<1 the second integral is absent; the first is
C(Nb)^2<=C(Nb)^sigma. No singular small-mark rate was
integrated without its centered cancellation.

Hence the full small-mark part on this age band has norm

    <=C M sqrt(H)||eta||_2
                   N^(-1/2)(Nb)^sigma exp(-cD).           (TMP10)

Summing dyadic b around b_N=N^(-sigma/(1+sigma)) gives

    ||P_N F_small||_2
       <=C M sqrt(H)||eta||_2
                   N^[(sigma-1)/(2(1+sigma))].            (TMP11)

The age power b^sigma sums at zero, and the reference damping
sums the large ages. There is no logarithmic loss in this
transverse calculation.

## 5. The complete large tail is a bounded receiver-density source

The original even large-mark operator is exactly the forward
gain minus loss with |w|>1. At the same source point X(s), its
velocity density is

    f_tail(s,u)
      =int_(|u-v|>1) eta(v)a(s,v,u-v)|u-v|^(-1-sigma)dv
         -eta(u)int_(|w|>1)a(s,u,w)|w|^(-1-sigma)dw,

with the fixed normalization of the Levy measure understood.
Because eta has fixed compact support and is bounded,

    |f_tail(s,u)|
       <=C_R M(1+||eta||_infinity)<u>^(-1-sigma).          (TMP12)

This retains arbitrary dependence of a on both sender and mark.
It is not a deletion of large receivers. Near the fixed receiver
compact the truncated kernel is bounded; far away its density
is at most C_R<u>^(-1-sigma). The outgoing term has compact
support and the same bound.

We need the following elementary zeroth-order estimate along
ANY bounded-speed path: if |f(s,u)|<=C_f<u>^(-1-sigma), then

    Z(t,x)=proj_x int_0^t S_(t-s)^*
                       [delta_(X(s))(dx)f(s,u)du]ds

satisfies

    ||P_N Z||_(L2((0,H) times R))
                     <=C C_f sqrt(H)N^[-sigma/(2(1+sigma))].
                                                          (TMP13)

Here is a direct proof. Enlarge the block to a smooth annular
multiplier equal to one on its support. The spatial kernel of
that multiplier times the stable reference has, for every L,

    |K_(N,h)(z)|
        <=C_L exp[-cN^sigma h^(1+sigma)]
                            N(1+N|z|)^(-L).              (TMP14)

Derivatives of the smooth annular multiplier and of the
reference exponential prove this by integration by parts,
with their polynomial factors again absorbed in the damping.

For h in [b/2,2b] with Nb>=1, the projected absolute source
density is bounded by
C_f b^(-1)<(x-X(s))/b>^(-1-sigma).
Convolution with TMP14, choosing L>2+sigma, preserves this
envelope up to a constant. Since |X(t)-X(s)|<=R h<=2Rb,
the same envelope can be centered at X(t). Integrating the
age band of length O(b) gives

    |Z_N,band(t,x)|
       <=C C_f exp(-cD)<(x-X(t))/b>^(-1-sigma).

Its spatial L2 norm is at most C C_f sqrt(b)exp(-cD).
For Nb<1, use only the projected source's finite L1 mass
and the kernel L2 norm C sqrt(N)exp(-cD). The age integral
is at most C C_f b sqrt(N)exp(-cD), no larger than
C C_f sqrt(b)exp(-cD). After integrating physical time,

    ||Z_N,band||_2<=C C_f sqrt(Hb)exp(-cD).

Summing at b_N proves TMP13. Apply it to TMP12 to get the
second term of TMP2. This separate positive gain is why the
FULL physical tail is harmless for the stated subcritical
reference theorem, even though those receivers need not
remain transverse to the parent path.

## 6. Full marks, mixtures, and a genuine source interface

At finite physical annulus all formulas follow by ordinary
Fourier and Fubini identities. For fixed t,k the full paired
Fourier integral is dominated by
C M |k|^sigma int_0^t h^sigma ds, exactly as in DPF4.
This proves convergence of the full Fourier map. All preceding
bounds are uniform in the annulus, so Fatou passes TMP2 to
all physical marks. The low-frequency estimate on (0,H)
is elementary, and the strict dyadic square sum gives the
stated Sobolev exponent.

For a finite mixture of parent paths, apply TMP2 to each path
and then Minkowski. A bounded source gate/intensity is absorbed
in its label. This remains valid even if conditioning on the
parent path reveals future information, because the estimate
holds deterministically for EVERY bounded label and path.
No compensator is evaluated under a future-conditioned law.

For the native source application one may first select an actual
parent path up to its compact-velocity exit. The continuous stopped
path X(s cap tau) is R-Lipschitz because its derivative is the
pre-exit V on s<tau and zero afterward. Absorb the original
predictable source gate 1_(s<tau) and bounded intensity in a.
Select a fixed positive receiver slice in [R+2,R+3] from the
genuine Student product channel. Its fixed positive probability
and normalization stay in the source mass/intensity. It is a
selection of actual birth events, not a change to their future
law or the full physical collision row.

Thus the moving source itself can be literal. What remains
conditional is its use in TMP1: the propagated collision term
uses S_h, not the full actual variable-row propagator. A full
Duhamel identity still retains the nonproduct old-prior forcing,
as DPF/WPG and HVR explicitly record. TMP2 supplies no estimate
for that forcing and no native noisy-decoder bound.

A natural-ground application additionally requires its exact
terminal ground weight and conjugated equation. TMP2 is stated
for the ORIGINAL even-row constant reference. Bounded whole-prefix
domination alone does not transfer this Sobolev seminorm.

## Provenance

- FTC26 v1, 55552e80bb7e33cc20fcac8e8f017e2ef4c95a37:
  fixed spatial carrier time-frequency calculation. TMP uses a
  different exact intercept transform to handle moving parents.
- DPF26 v1, 1edf8332b697796585f76f4aadda2016e786e186:
  exact constant kinetic reference, full-mark formula and the
  explicit product-forcing scope.
- BPO, research/2026-11-15-continuation/notes/
  spatial_product_source_time_overlap_and_forced_native_position_debit.md,
  384988fe8e6ae5c421d1a614f4f1ebe8cb73b982, read completely:
  genuine parent-compact/product-receiver separation and ballistic
  source-time geometry already existed. TMP does not claim that
  geometry as new; it proves the reference collision/source norm.
- HVR v1, 39f5d7e13dbbb32466bbae912a7c1c5a05834c14:
  complete actual product-reset commutator and the retained
  actual-propagator/source-minus-square obligation.
- WPG26 v1, 5c5a8185c805bdb999c3d2bec025b4dd2cc00d3e:
  exact warning about natural ground and terminal weights.

Root proposed testing a Lipschitz moving-parent extension after FTC.
The uniform transverse estimate, direct full-tail treatment and
source-path realization above are derived here and await an
independent written audit.
