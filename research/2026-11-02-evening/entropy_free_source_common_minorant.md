# A common free-source minorant and its exact sharp-profile comparison

Date: 2026-11-02. Author: /root/entropy_gate.
Status: complete auxiliary derivation; independent audit requested.
This concerns the freely extrapolated receiving source of AFD, not actual
future phase overlap. The final quantitative constant comparison is open.

## FCM1. A genuine fixed annulus and two actual colors

Use one scalar actual kinetic law with X'=V, cadlag V, and the original
stable lower bound lambda |w|^(-1-sigma), 0<sigma<2. Let I in {0,1} be
measurable in the initial filtration. Suppose that for D,R,T>0 the events

 G_i={I=i, |X_0|<=D, sup_(0<=s<=T)|V_s|<=R}

have probabilities p_i>0, i=0,1. This is just a compact good-path
restriction. For compact initial phase and positive initial color masses,
such R exists by cadlag boundedness; the usual stable maximal estimate
gives structural R in the normalized sharp-family setting.

Choose v_* so that

 v_*>=2R,       T v_*>=3D+RT.                          (FCM1)

Put a=v_*-R, b=2v_*+R, and attach the genuine independent source channel

 j(w)=lambda |w|^(-1-sigma) 1_(a<=|w|<=b).

It is an even finite original channel. Its acceptance probability at an
actual jump is j(w)/K_s(w), between zero and one. Let beta_i be its actual
marked birth measure with the additional color indicator 1_(I=i).
Map each birth to the free phase at time zero,

 F(t,x,v)=(x-tv,v),
 nu_i=F_# beta_i.

Then both colors dominate a common positive rectangular measure:

 nu_i(dx,dv)>=p_i lambda (2v_*+R)^(-2-sigma)
      1_(-2D<x<-D)1_(v_*<v<2v_*) dx dv.                (FCM2)

Consequently a common submeasure has mass

 m_*=min(p_0,p_1) lambda D v_*(2v_*+R)^(-2-sigma)>0.    (FCM3)

Both color measures are also absolutely continuous by AFD. That upper
density theorem is useful but is not needed for this lower bound.

## FCM2. The monotone sweep is performed after compensation

For any nonnegative output test phi, actual source compensation gives

 int phi dnu_i
  =E 1_(I=i) int_0^T ds int j(v-V_s)
                             phi(X_s-sv,v)dv.          (FCM4)

The equality is legitimate because I is initial-past measurable and the
birth test is a predictable function of the prephase and current mark.
The equality does NOT contain the future event G_i.

Only AFTER FCM4 has been established, discard the nonnegative part of
its right side outside G_i. Fix one retained actual path and a receiving
velocity v in [v_*,2v_*]. The continuous absolutely continuous function

 f_v(s)=X_s-sv

has derivative V_s-v between -(2v_*+R) and -(v_*-R), almost everywhere.
It is strictly decreasing. Moreover

 f_v(0)=X_0>=-D,
 f_v(T)<=D+RT-Tv_*<=-2D.

It therefore covers the entire interval (-2D,-D). The one-dimensional
change of variables along this monotone path gives, for nonnegative phi,

 int_0^T j(v-V_s)phi(f_v(s),v)ds
   >=lambda (2v_*+R)^(-2-sigma)
                         int_(-2D)^(-D) phi(x,v)dx.    (FCM5)

The source density is bounded below by lambda(2v_*+R)^(-1-sigma), and
the inverse-speed Jacobian is at least (2v_*+R)^(-1). Integrating in v
and then over retained paths proves FCM2.

This order matters. On a good path the proposed postvelocity v can be
larger than R, so that source jump would itself leave the good event.
FCM2 is nonetheless a valid SUBMEASURE inequality for the expected
birth characteristic, obtained from the compensated nonnegative path
integral. It is not a claim that these source events occur on paths
that remain in G_i, and no future event has been used as a compensator
weight or as an actual stopping-time condition.

## FCM3. Actual birth selection and coupling on one free output

Let nu_* be the common rectangular minorant with the smaller coefficient
from FCM2. Since nu_*<=nu_i, disintegration of the ACTUAL birth measure
over F gives a submeasure beta_i^*<=beta_i whose free output is nu_*.
Concretely multiply beta_i by the Borel Radon--Nikodym derivative
dnu_*/dnu_i evaluated at its birth output (x-tv,v). This is a bounded
actual postbirth-state weight; it is not the earlier good-path event.

Disintegrate beta_0^* and beta_1^* over their common output and take the
product of the two conditional birth kernels there. This gives a
coupling of actual colored births of mass m_*. In every paired birth,
the postvelocities are the SAME v and their positions satisfy

 x_1-x_0=(t_1-t_0)v,          0<=t_0,t_1<=T.             (FCM6)

This is only a coupling of birth measures. No coupling or alteration of
their actual future kinetic paths is needed for the next deterministic
profile comparison.

## FCM4. The exact error that must be beaten

Let U(t,x,v) be any deterministic real profile satisfying the free-
characteristic modulus on the births under consideration,

 |U(t_1,x+(t_1-t_0)v,v)-U(t_0,x,v)|
                      <=omega(|t_1-t_0|),             (FCM7)

where omega is nondecreasing. Let its actual unnormalized source
fidelities be

 e_i=int |U(t,x,v)-i| d beta_i(t,x,v).

Every coupled pair from FCM3 obeys

 1<=|U(t_0,x_0,v)-0|+|U(t_1,x_1,v)-1|+omega(T).

Integrating, using beta_i^*<=beta_i, proves

                  m_*[1-omega(T)]<=e_0+e_1.           (FCM8)

The same conclusion holds for any larger common submeasure and its
actual mass. This is a true inequality between the original source
fidelity and a deterministic free-characteristic comparison; it has
no frozen-current sign assumption and no omitted time face.

For the sharp transport modulus proposed in the current investigation,

 omega_alpha(T)=exp(C_0 alpha)T^(alpha/sigma),

choose T<exp(-sigma C_0) and put
d_T=(1/sigma)log(1/T)-C_0>0. Then

 e_0+e_1>=m_*[1-exp(-alpha d_T)].                       (FCM9)

If alpha d_T<=1, the right side is at least m_* alpha d_T/2.
Here FCM7 is an EXPLICIT additional premise of this corollary: its
application to the original U requires its saved martingale and sharp
modulus proof, including all available time/space regions. This note
does not assert an unverified global transport modulus.

## FCM5. Why reducing the birth window alone does not close the target

For fixed compact D and R, a choice v_* comparable to D/T as T decreases
gives

 m_* comparable to a fixed constant times T^(1+sigma).

Thus the guaranteed lower coefficient m_* d_T behaves like
T^(1+sigma)log(1/T), which tends to zero. An upper source-fidelity bound
e_0+e_1<=C alpha, with an arbitrary fixed C, does NOT contradict FCM9
merely by making T smaller. The sharp modulus gain and source minorant
must be compared with their real constants, or a stronger fidelity
bound must be obtained for this particular source.

Likewise an O(alpha log(1/alpha)) optional-clock trace does not suffice
for FCM9 at a fixed birth rectangle. The required improvement cannot
be supplied by simply dropping a rare-event factor, normalizing by
source mass without paying it, or using a future good-path indicator
inside actual compensation.

What has been paid is the previously unspecified positive FREE overlap
of two actual annular birth colors. Its use in the complete proof still
requires a sharper source/transport balance or a multiscale argument
that overcomes the displayed coefficient loss. The unrestricted
Holder target and the actual-future communication theorem remain open.

## FCM6. A fixed birth window gives a sharper near-coincident coupling

There is a useful improvement when the birth window T is kept fixed.
Put M=D+RT and increase v_* until

 v_*>=2R,       T v_*>=8M.

In the proof of FCM2, retain the joint marked birth SUBMEASURE obtained
by restricting the compensated path integral to G_i, before pushing it
through the free map. This positive measure is dominated by the actual
marked birth measure beta_i and is supported where |X_birth|<=M and
|V_pre|<=R. A Borel Radon--Nikodym derivative with respect to beta_i
realizes the same joint submeasure on actual births. This is a measure
comparison; it still does not assert that a large source jump occurs
on a path that stays in G_i.

For v in [v_*,2v_*], every retained monotone sweep now covers

 J_*=[-T v_*/2,-2M],       |J_*|>=T v_*/4.

Indeed its initial value is at least -D>=-M and its final value is at
most M-Tv_*<=-Tv_*/2. The same Jacobian argument gives a common free
output measure of mass

 m_*^long=min(p_0,p_1)lambda |J_*|v_*(2v_*+R)^(-2-sigma)
          >=c_sigma min(p_0,p_1)lambda T v_*^(-sigma).   (FCM10)

Select the common output from these JOINT compact-position birth
submeasures, using the same disintegration as FCM3. Both selected
actual births have |x_i|<=M. Equal free output therefore gives the
stronger time separation bound

 |t_1-t_0|=|x_1-x_0|/v<=2M/v_*.                       (FCM11)

Thus FCM8 improves to

 m_*^long[1-omega(2M/v_*)]<=e_0+e_1.                  (FCM12)

For the sharp modulus and alpha d_*<=1, where

 d_*=(1/sigma)log(v_*/(2M))-C_0>0,

the right side must be at least m_*^long alpha d_*/2.
This preserves a fixed physical birth window while producing nearly
coincident paired births. Its guaranteed coefficient behaves like
v_*^(-sigma)log v_* and still tends to zero. The improvement removes
one unnecessary power from the small-overlap cost; it does not, by
itself, beat an arbitrary O(alpha) source-fidelity constant.

## FCM7. The same minorant survives a FIRST-source cap

Increase v_* if necessary so that v_*>3R. Then the source's smallest
mark a=v_*-R is strictly greater than 2R. On EVERY good path G_i no
physical jump can have such a mark, because both of its pre- and
postvelocities lie in [-R,R]. In particular the count N of this genuine
annular source is identically zero along G_i.

Now replace the source sampling measure by its first-event restriction,
whose predictable compensator is

                    1_(N_(s-)=0)j(w)dw ds.

This changes only source sampling, not the actual kinetic law. In
FCM4, first compensate with this predictable flag and THEN restrict
the nonnegative integral to G_i. The flag equals one on every retained
path, so FCM5 and the complete common minorants FCM2 and FCM10 are
UNCHANGED. The joint compact-position birth submeasure and the actual
birth coupling remain valid with this first-event source.

Let tau be the first genuine source time, and define its capped actual
clock A_t=1_(tau<=t). Its terminal mass is at most one. If the original
profile M_t=U(t,Z_t) is the true martingale and I is initially measurable,
the optional postvalue identity gives

 e_0^first+e_1^first
     =E[1_(tau<=T)|M_tau-I|]
     <=E|M_T-I|.                                      (FCM13)

For clarity, apply optional sampling on {tau<=T} to the bounded
stopped-past sign of M_tau-I. This gives equality with
E[(M_T-I)1_(tau<=T)sgn(M_tau-I)], followed by the displayed inequality.
The true martingale and its integrability are retained; clipping is
not declared to be a martingale.

MRP's original terminal estimate therefore supplies an O(alpha) upper
bound for this particular source fidelity with no Poisson logarithm
and no lost cap probability. Combining BCM's checked actual-birth
modulus with the unchanged fixed-window minorant yields the concrete
necessary inequality

 m_*^long[1-exp(C1 alpha)(2M/v_*)^(alpha/sigma)]
                         <=E|M_T-I|<=C_term alpha.    (FCM14)

The remaining obstruction is now solely the constants (or a stronger
source-specific terminal comparison), not a missing alpha-scale
first-source trace. The guaranteed m_*^long d_* still tends to zero
as v_* grows, so FCM14 does not produce a contradiction from the
stated bounds alone.
