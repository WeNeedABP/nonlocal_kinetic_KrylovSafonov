# A flux-preserving normalization of the actual jump-bridge clock

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **NBM35**.
Status: **proved auxiliary moment identities; independent audit requested**.

The normalization in this note was suggested by `/root/proof_challenge`
after its full audit of NBI35. It makes the added bridge carrier preserve
the original spatial mass and first velocity flux exactly, for each
immutable colour separately. Its positive pressure increment is also
computed. The spatial divergence of that pressure is not suppressed.

## 1. The same original jumps, a different declared added duration

Use the exact original-law setup and Gaussian variance marking of
NBI35, current **f2bd80ea5438b2838049394bce81cf357374372a**, audited at
**afb32630f8df88cb659301f47fff578d31821a1c**. In particular

    beta=sigma/2 in (0,1),
    lambda_*<=q(z,w)=q(z,-w)<=Lambda_*,
    bar_q(z,a)=int q(z,w)g_a(w)dw.

At each original variance-marked jump with 0<a<=A, keep the very same
continuous martingale displacement sqrt(a)Y_s and its true original
endpoint. Instead of added duration a, give it added duration

    a/bar_q(z,a).                                    (M1)

This duration depends only on the original incoming source and the
variance mark, which are known when the bridge starts. It does not
reveal the private endpoint or a future exit flag. Its bracket per unit
of added time is bar_q(z,a) times the SDR bridge matrix, hence remains
between fixed positive matrices. Its expected total added clock is
finite because lambda_*<=bar_q<=Lambda_* and NBI's clock is finite.
The original law, all original jump endpoints, and true exit receivers
are unchanged. Calendar time and x still freeze during inserted pieces.

The exact new interior kernel is

    Khat_A(z,y)=c_beta int_0^A a^(-beta)da int_0^1
                  [q(z,y/sqrt(s))/bar_q(z,a)]g_(as)(y)ds. (M2)

Put

    zeta_A=c_beta A^(1-beta)/(1-beta),
    P_A(z,dy)=Khat_A(z,y)dy/zeta_A.                  (M3)

For every fixed original source z, P_A is an even probability kernel:

    int Khat_A(z,y)dy=zeta_A,
    int y Khat_A(z,y)dy=0.                          (M4)

The second equality is absolutely integrable. It follows directly
from the Gaussian tails and bounded ratio q/bar_q; it is not a
principal-value convention. In the first equality, the substitution
y=sqrt(as)xi makes the q-weighted Gaussian integral exactly bar_q(z,a).

The normalized inserted occupation is

    muhat_A(db,dv',dI)
       =int mu(db,dv,dI)P_A((b,v),d(v'-v)).           (M5)

Thus the actual added occupation is zeta_A muhat_A. The normalization
is a deterministic overall constant, not a source-dependent reweighting
of the original colour law.

## 2. Exact base mass, first flux, and positive pressure

Assume first that the original source carrier has a finite second
velocity moment. Define its colour-i base, flux and pressure measures by

    m_i(db)=int mu(db,dv,i),
    j_i(db)=int v mu(db,dv,i),
    Pi_i(db)=int v tensor v mu(db,dv,i).

M4--5 imply, for EACH colour,

    mhat_i=m_i,             jhat_i=j_i,
    Pihat_i=Pi_i+Q_i,                                  (M6)

where

    Q_i(db)=int C_A(z)mu(db,dv,i),
    C_A(z)=int y tensor y P_A(z,dy).                    (M7)

Let

    T(z,a)=int xi tensor xi
                  [q(z,sqrt(a)xi)/bar_q(z,a)]g_1(xi)dxi.

Then the exact covariance is

    C_A(z)=[c_beta/(2 zeta_A)]int_0^A a^(1-beta)T(z,a)da. (M8)

Indeed the moment at bridge fraction s is as T(z,a), and int_0^1 s ds=1/2.
For every vector e,

    (lambda_*/Lambda_*)|e|^2
        <= e dot T(z,a)e <=(Lambda_*/lambda_*)|e|^2.

Consequently

    [(1-beta)/(2(2-beta))](lambda_*/Lambda_*) A Id
       <=C_A(z)<=
    [(1-beta)/(2(2-beta))](Lambda_*/lambda_*) A Id.      (M9)

All these are literal moment identities. If only the first original
moment is finite, M6's mass/flux statements still hold, and the pressure
increment M7 is a finite positive matrix measure whenever mu has finite
mass. No claim that two infinite original pressures can be subtracted
is required.

For a constant original row q=c, the normalization removes c entirely:
P_A is one fixed centred Gaussian scale mixture, independent of z.
In this case

    C_A=[(1-beta)/(2(2-beta))]A Id.                    (M10)

In particular this applies if one fills only the constant-reference
physical jumps of the IPB law. It does not require replacing that
physical law by its collapsed effective row.

## 3. Original-field resources and entropy survive normalization

Since lambda_*<=bar_q<=Lambda_*, NBI's complete kernel domination gives

    0<=Khat_A(z,y)<=C_(d,sigma,lambda_*,Lambda_*) A nu(y).

For the original nonnegative own height F_I and exact source bit X=I,

    int F_I d muhat_A
       <=C[H_mu+A^beta P_mu],
    int |X-I|d muhat_A<=C A^beta D_X.                 (M11)

The first estimate uses the even paired curvature exactly as NBI10;
no first height variation is substituted when sigma>=1. All original
outside receivers and the filled terminal jump are retained.

The SAME fixed decoder P_sqrt(A)X used in NBS35 gives

    H(muhat_A)<=C A^beta D_X.                         (M12)

Indeed its proof uses only the upper Gaussian-mixture bound for the
kernel; q/bar_q is still bounded. It does not observe the private
variance, bridge fraction, incoming source, or held row.

There is also a fixed Gaussian minorant

    P_A(z,dy)>=c_(d,sigma,lambda_*,Lambda_*)g_(A/4)(y)dy. (M13)

All constants in M11--13 are structural for the declared A. For fixed
A, the native own-height occupation is unscaled and bounded, whereas
both exact-field mismatch and true phase Shannon entropy are O(alpha).

## 4. What the moment conservation does and does not imply

If a colour's original base mass and flux satisfy a continuity equation

    partial_t m_i+div_x j_i = s_i,

the normalized added carrier has the SAME mass and flux and hence the
same equation. This follows from M6 and is an exact algebraic benefit.

If the original mass, flux and pressure also satisfy a momentum equation

    partial_t j_i+div_x Pi_i = f_i,

then the new moment equation is instead

    partial_t jhat_i+div_x Pihat_i = f_i+div_x Q_i.    (M14)

The additional div_x Q_i is not paid by the mass or flux identity.
Even for the constant original row, it is the nonzero distribution
[(1-beta)/(2(2-beta))]A grad_x m_i. For a rough source row, Q_i also
contains its source-dependent covariance. No regularity or bounded
variation of this distribution is assumed or obtained here.

Thus positive added conditional velocity covariance cannot simply be
inserted into the old momentum conservation law. This note makes the
precise new term visible, rather than claiming spatial absolute
continuity, a local kinetic equation on the added clock, or a target
Holder estimate. The next use must either control M14's pressure
divergence or retain it in a correct two-clock current identity.
