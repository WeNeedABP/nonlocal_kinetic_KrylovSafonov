# Two genuine sources isolate a native free-flight trace obligation

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`.
Abbreviation: TSF.
Status: **auxiliary paid actual-source estimate and necessary signed
trace lower bound; independent audit requested.** No upper bound for
the free-flight trace is proved.

This calculation uses symmetric jump pairing and the raw native
curvature budget. It never applies Ito's formula to
`U(t,X_t,V_t+W)`. That shifted path has a different spatial drift, and
the continuous raw field is not known to have a semimartingale trace
on it. The actual descendant and the free-flight comparison below
remain separate objects.

## 1. One actual native law and a common finite source

Use the original all-horizon TSC law Q, with transport X'=V, immutable
tag I, and the raw common field U_alpha from AHB. This law is not the
original MRP martingale law. Set

    Y_t=I+(1-2I)U_alpha(t,Z_t)=Y_0+N_t-A_t,
    C_U(t,z)=int |delta_w^2 U_alpha(t,z)|nu(dw),
    dA_t>=c_0 C_U(t,Z_t)dt,
    epsilon_alpha=D_alpha(3)=O(alpha).                    (TSF1)

All true exits and receiving values remain in the whole-space law.
Fix a velocity width H>0 and the finite-moment even Student density
p_H from STP. Choose a constant kappa_H>0 so that

    kappa_H p_H(w)<=lambda_* nu(w)/2.                      (TSF2)

Mark this exact subchannel of the ACTUAL jumps. Its total rate is
constant kappa_H and its increment distribution is p_H, independently
of the incoming tag and prehistory. The remaining physical future
still follows the complete original TSC law. No background jump is
removed or frozen.

Use the two time parameters

    0<s<1,       1<u<2,       t=s+u<=3.                   (TSF3)

Every source expectation below is a compensator-normalized Palm
expectation: first at s, retaining its TRUE POSThistory; then, when a
second source is used, at t. Equivalently these are the ordered-pair
source sums divided by kappa_H squared and integrated over TSF3.
The two constant rates preserve each tag's total mass. This convention
does not place a future event inside a predictable compensator.

## 2. The first POSTheight and its actual future are paid

On the fixed horizon [0,3], choose the conditional range envelope
Xi_alpha(z) as in LHP, enlarged by a fixed structural factor when
needed. It bounds the negative part of Y, and the conditional future
range estimate gives, at every actual stopping time s,

    H_s=Y_s+2Xi_alpha(Z_s)>=0,
    E_s(A_3-A_s)+E_s int_s^3 C_U(r,Z_r)dr<=C H_s,
    sup_(s<=r<=3) E_s clip(Y_r)<=C H_s.                   (TSF4)

Here and below the conditional statement includes the true source
POSTstate when s is a marked jump. The fixed-horizon range envelope
can also be taken closed, up to a constant depending on H, under one
independent p_H velocity increment and under the subsequent actual
stable-moment estimate. This follows from the explicit STE/AHB
logarithmic-polynomial envelope and the finite sub-sigma moments of
p_H. Its ordinary and once-received expectations are O_H(alpha).

Let W_1 denote the first source increment. Evenness gives the exact
receiving identity for each incoming history:

    E_(W_1) Y(s,X_s,V_(s-)+W_1)
       =Y(s,Z_(s-))
             +(1/2)int p_H(w)delta_w^2 Y(s,Z_(s-))dw.     (TSF5)

The source domination `p_H<=C H^sigma nu`, the ordinary AHB raw
curvature budget, and the range envelope therefore prove

    int_0^1 E_(first birth at s) H_s^post ds
                                  <=C_H epsilon_alpha.   (TSF6)

This is an actual receiving bound, not a consequence of an assumed
source-state density. It also gives the absolute first-birth Y height:
`|Y_s^post|<=H_s^post` after the harmless range-envelope enlargement.

## 3. Averaging the second true receiving time is essential

From a first source at s, follow its ACTUAL future to t=s+u, retaining
all intervening jumps and history dependence. At t use a second
increment W_2 drawn from p_H through the same actual source channel.
Write

    Z_actual^2=(X_t,V_(t-)+W_2).

At the receiving time, symmetric pairing again gives

    E_(W_2) Y(t,Z_actual^2)
        =Y_t+(1/2)int p_H(w)delta_w^2 Y(t,Z_t)dw.          (TSF7)

The raw own height is not pointwise nonnegative, so its range debit
must be included before clipping. Specifically
`clip(Y)<=Y+Y^-`, and the received negative part is bounded by the
same conditional range envelope. Integrating u from 1 to 2 and using
TSF4 yields

    int_1^2 E_(first birth at s, second birth at s+u)
                         clip(Y(t,Z_actual^2))du
                                      <=C_H H_s^post.    (TSF8)

The curvature term in TSF7 is paid by its TIME INTEGRAL in TSF4.
No uniform bound on its instantaneous trace at a prescribed age is
asserted. In particular TSF8 is not replaced by a fixed-u estimate.

After TSF6,

    int_0^1 int_1^2 E |I-F_alpha(t,Z_actual^2)|du ds
                  <=C_H epsilon_alpha,
    F_alpha=clip_[0,1]U_alpha.                            (TSF9)

This is a paid genuine two-source receiver estimate. The second source
does not get a fictitious independent future; its own POSTvalue is the
one at the actual jump.

The same calculation gives a signed temporal identity with no shifted
Ito formula. Conditional martingality of N after the first POSTstate
and TSF7 show

    E[(1-2I){U_alpha(t,Z_actual^2)-U_alpha(s,Z_s^post)}]
       =-E(A_t-A_s)
             +(1/2)E int p_H(w)delta_w^2 Y(t,Z_t)dw.      (TSF10)

Its absolute integral over TSF3 is bounded by `C_H epsilon_alpha`.
Both its sign and the full negative curvature compensator are kept.

## 4. The free two-source comparison has genuine phase overlap

Keep the same first incoming state, the same W_1, and the same final
W_2, but define only for comparison the free endpoint

    Z_free^2=(X_s+u(V_(s-)+W_1),
                         V_(s-)+W_1+W_2).                (TSF11)

This is NOT the actual postbirth evolution. Conditional on the first
incoming z=(x_0,v_0), its full phase density at (x,v) is exactly

    K_(u,H)(z;x,v)
       =u^(-d) p_H((x-x_0)/u-v_0)
                         p_H(v-(x-x_0)/u).               (TSF12)

Indeed W_1=(x-x_0)/u-v_0 and W_2=v-(x-x_0)/u, and the Jacobian is
u^d. This uses two separate source marks; a single ballistic source
would be supported on a lower-dimensional phase fan.

The original fixed initial tag masses are positive. The conditional
sub-sigma moment bounds and total source-rate normalization give a
fixed compact containing a positive mass of EACH incoming tag, for
all s in [0,1] and all sufficiently small alpha. Since p_H is strictly
positive and continuous, TSF12 has a positive lower bound on the
product of that input compact, u in [1,2], and a fixed output phase
ball. Thus the two FREE tagged output densities satisfy

    int min{p_free,0(s,u,z),p_free,1(s,u,z)}dz>=c_H>0.      (TSF13)

Consequently every common [0,1]-valued phase decoder, in particular
F_alpha at the actual time s+u, obeys

    int_0^1 int_1^2 E |I-F_alpha(s+u,Z_free^2)|du ds
                                                     >=c_H. (TSF14)

The identity behind this is
`p_0 F+p_1(1-F)>=min(p_0,p_1)`. No positive phase density or overlap
for the ACTUAL process has been deduced from TSF12.

## 5. An order-one signed trace is therefore necessary

Using the common coupling of the source marks, define

    R_H(alpha)=int_0^1 int_1^2 E[(1-2I){
          U_alpha(s+u,Z_free^2)
                   -U_alpha(s+u,Z_actual^2)}]du ds.       (TSF15)

The free and actual POSTphase points have uniform sub-sigma moments
for fixed H. The sharp range estimate therefore pays their raw-to-
clipped differences by `C_H alpha`. Equations TSF9 and TSF14 yield

    R_H(alpha)>=c_H-C_H epsilon_alpha.                    (TSF16)

Equivalently, let B_H be the same double average of

    (1-2I){U_alpha(s+u,Z_free^2)-U_alpha(s,Z_s^post)}.

Then the exact decomposition is

    B_H=R_H+A_H,
    |A_H|<=C_H epsilon_alpha,                            (TSF17)

where A_H is precisely the ACTUAL temporal increment in TSF10.
Thus the actual descendant trace is paid; the free-flight trace is
not. The lower bound uses the same raw TSC law throughout, rather
than importing an original-MRP fan budget onto that law.

## 6. The precise missing estimate and its operator content

For any one fixed H, a proof that the SAME signed trace in TSF15
satisfies `limsup_(alpha->0) R_H(alpha)<=0`, or even a uniform upper
bound strictly below c_H, would contradict TSF16. This is a concrete
field-tested obligation. It is weaker than a total-variation
comparison of the two endpoint laws, and it does not require an
unobserved affine velocity carrier.

The existing native budgets do not presently prove it. In a smooth
bounded calibration, compare a fixed terminal test by applying the
actual generator to its backward FREE transport. The inserted
velocity jump w then acts in the oblique phase direction

    ((t-r)w,w)

at the free forecast from the actual time r. The resulting second
differences are evaluated at terminal time t on those forecast
points. The native TSF1 budget instead controls VERTICAL second
differences of the LIVE field at time r on its actual population.
These are different evaluations. Replacing one by the other would
be exactly the missing trace estimate.

Similarly, applying Ito directly to `U(t,X_t,V_t+W)` would insert the
unpaid spatial drift `-W dot grad_x U` and would assume a trace
regularity not provided by MRP/TSC. TSF10 avoids that step entirely.
It retains the actual POSTfuture, symmetric source pairing, and the
age average that legitimately pays the receiving curvature.

The next executable action is a signed estimate of TSF15 using the
same native full-curvature and temporal-variation ledgers, with the
oblique forecast term displayed above. An absolute displacement
estimate combined with the alpha-Holder modulus is not uniform in
the native alpha limit and has not been substituted for that action.

Frozen inputs: AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`;
LHP `dccb2993af8d7b11044a9082357c4e4ec7ac2c76`;
LCV `f066d819b4eb1a71c447b6ac84d110b2e2c0553c`;
STP `4e9be74162b202664b30ab3cc0cda9405ffb64a2`;
MRP `24bf43568433987c8b6f000bae1ca60d227d8b25`.
