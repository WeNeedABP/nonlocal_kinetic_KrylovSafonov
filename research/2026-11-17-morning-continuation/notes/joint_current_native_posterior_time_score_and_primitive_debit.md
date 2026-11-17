# Native posterior time scores pay the primitive with an explicit scale cost

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Abbreviation: NPD27, version 1.
Status: complete auxiliary fixed-width ledger; independent audit requested.
The actual posterior supplies a direct temporal derivative payment. Moving
that derivative through a spatial primitive incurs the displayed Student
translation cost. The cost is retained and no native closure is claimed.

## 1. Same original cohort and one position observation

Use an ordinary full-D natural cohort on a physical time interval J after
all original births. Keep the original immutable sign `s_I=2I-1`, the
original source weights, and the full natural row. Let `x=e.X`, `r_v=e.V`
for a fixed unit original direction e. The actual scalar transport is
`x'=r_v`; no projected natural process is substituted.

At a fixed `0<epsilon<=1`, observe `Y=x+epsilon Z` with Student kernel

    k_epsilon(z)=c_beta epsilon^(beta-1)
                                (epsilon^2+z^2)^(-beta/2),
    beta>1.                                                (NPD1)

Use a fixed `p_*>1` with `beta+p_*<D+2sigma`. BAM27, applied separately
to the ORIGINAL colors and then mixed before quotient, gives

    sup_(t,y,i) E_i[|r_v| |Y=y] <= M_(1,epsilon),
    M_(1,epsilon)<=C epsilon^(-beta/p_*).                    (NPD2)

The constant may be replaced by any stronger proved color-conditional
first-moment bound. No original birth position or unobserved birth time
is added to Y. NPD2 is valid on the same true product-born source mixtures
as BAM27, including arbitrary spatial birth laws. It is not asserted for
an arbitrary future reweighting of a cohort.

Let rho_i(t,y) be the copied color densities, and set

    rho=rho_0+rho_1,       m=rho_1-rho_0,
    r=m/rho=E[s_I|Y=y],
    j=E[r_v k_epsilon(y-x)],
    n=E[s_I r_v k_epsilon(y-x)].                            (NPD3)

Here r is a posterior sign; r_v is the scalar velocity. Positive Student
noise gives `rho>0`. Transport of the ACTUAL spatial coordinates gives

    rho_t=-j_y,             m_t=-n_y.                      (NPD4)

Collisions do not directly enter NPD4 because they do not change x.
Their entire effect is retained through the actual law in j,n.

## 2. A pointwise native time score proportional to ambiguity

The relative Student score obeys `|k'_epsilon|<=C_beta epsilon^(-1)k_epsilon`.
Differentiate the quotient in NPD3 using NPD4. Exactly,

    r_t(t,y)
       =-E[(s_I-r) r_v partial_y log k_epsilon(y-x)|Y=y],
    r_y(t,y)
       = E[(s_I-r) partial_y log k_epsilon(y-x)|Y=y].     (NPD5)

For a two-point sign, `E[|s_I-r| |Y]=1-r^2`. More precisely, if
`p=P(I=1|Y)`, the two color contributions to
`E[|s_I-r||r_v| |Y]` are

    2p(1-p) E_1[|r_v||Y]
      +2p(1-p) E_0[|r_v||Y]
           <=M_(1,epsilon)(1-r^2).                      (NPD6)

Therefore

    |r_t|<=C_beta epsilon^(-1)M_(1,epsilon)(1-r^2),
    |r_y|<=C_beta epsilon^(-1)(1-r^2).                   (NPD7)

These are native conditional time-score bounds. They use the declared
original-color moments; no artificial time convolution has been inserted.
They are valid at every output and almost every physical time. At fixed
positive epsilon the bounded kernel derivatives, actual first moment,
and NPD2 justify the derivatives locally. Smooth time regularization
then permits the classical manipulations below if desired, followed by
the same fixed-width dominated passage.

Now form BFM's EXACT same-noise decoder on the actual position:

    H_epsilon(t,x)=integral k_epsilon(y-x) r(t,y)dy,
    d_s(t,x)=1-s H_epsilon(t,x),      s in {-1,1}.          (NPD8)

Since `1-r^2<=(2)(1-s r)` for either s, convolving NPD7 gives

    |partial_t H_epsilon(t,x)|
       <=C epsilon^(-1)M_(1,epsilon) d_s(t,x),
    |partial_x H_epsilon(t,x)|
       <=C epsilon^(-1)d_s(t,x),                         (NPD9)

simultaneously for either sign. In the spatial estimate one may either
integrate NPD7 by parts or subtract the constant s before differentiating
the outer convolution. All kernels and posterior laws are unchanged.

In particular, for a deterministic global center c(t),

    |(partial_t+c partial_x)H_epsilon|
       <=Lambda_(epsilon,c)(t) d_s,
    Lambda_(epsilon,c)(t)
       =C epsilon^(-1)[M_(1,epsilon)+|c(t)|].             (NPD10)

At the actual original bit, BFM gives the exact expectation

    d_H(t)=E d_(s_I)(t,x_t)=4B_epsilon(t).                (NPD11)

Thus DIRECT same-position material derivatives are paid by the raw Brier
deficit with the polynomial factor in NPD10. This does not yet estimate
the derivative of a nonlocal spatial primitive.

## 3. Translation of the same deficit and the complete primitive cost

For any real u, the Student comparison gives

    k_epsilon(z+u)
       <=C_beta(1+|u|/epsilon)^beta k_epsilon(z).

The integrand `1-s r` in NPD8 is nonnegative. Consequently,

    d_s(t,x-u)
       <=C_beta(1+|u|/epsilon)^beta d_s(t,x).              (NPD12)

Take DPC27's integrable high-pass primitive kernel K0: if a is a real even
smooth Fourier cutoff equal to one near zero and supported in (-1,1),
and p is its inverse Fourier transform, then

    K0(u)=sign(u)/2-integral_0^u p(w)dw,
    K0'=delta_0-p.

K0 is bounded, integrable, and rapidly decreasing at infinity. For N>=1
put

    K_N(u)=K0(Nu),       P_N H=N p(N.)*H,
    G_(N,epsilon)=K_N*H_epsilon.

Then, on the real line,

    partial_x G_(N,epsilon)=H_epsilon-P_N H_epsilon,
    ||G_(N,epsilon)||_infinity<=C/N.                     (NPD13)

The convolution is of the ENTIRE bounded H_epsilon. Its absolute kernel
and every fixed polynomially weighted absolute kernel are integrable;
no Fourier coefficient sum is used. Since c is spatially constant,
the material derivative commutes with this convolution. NPD10--12 give

    |(partial_t+c partial_x)G_(N,epsilon)(t,x)|
       <=C Lambda_(epsilon,c)(t) N^(-1)
                   [1+(N epsilon)^(-beta)] d_s(t,x).    (NPD14)

Indeed the required kernel norm equals

    integral |K0(Nu)|(1+|u|/epsilon)^beta du
      <=(C/N)[1+(N epsilon)^(-beta)].

This is a legitimate pointwise payment against the actual same-position
deficit. The factor `[1+(N epsilon)^(-beta)]` is material: a spatial
primitive samples other posterior outputs, and NPD12 is the comparison
used to bring their deficit back to x. It has not been discarded by
calling the complete Fourier sum positive.

## 4. Exact native primitive inequality with the low-frequency face

Keep PFM's actual full-natural rational tests

    f_c(v)=(r_v-c)/(1+(r_v-c)^2),
    h_c(v)=(r_v-c)f_c(v),
    |f_c|<=1/2,   |partial_(r_v)f_c|<=1,
    |L_q^g f_c|<=C_f.

At a fixed positive age a, PFM gives `E h_c(V_t)>=kappa_a>0`
uniformly in c. Let c be C1 on the compact time support and let
`zeta>=0` belong to `C_c^1(J)`. DPC's exact actual-law test, now with
G_(N,epsilon), gives

    integral zeta E[s_I(H_epsilon-P_NH_epsilon)h_c]
      =-integral zeta' E[s_I G f_c]
       -integral zeta E[s_I(D_cG)f_c]
       +integral zeta c' E[s_I G partial_(r_v)f_c]
       -integral zeta E[s_I G L_q^g f_c].                (NPD15)

All integrals here are in physical time and use the original cohort.
The full collision term and any time faces are the ones in DPC. The
same localization proof applies because `r_v f_c=h_c+c f_c` is bounded
on the time support. NPD14 pays the formerly explicit primitive debit.
Also `E[s_I H_epsilon h_c]>=E h_c-d_H`. Hence

    BOX:
    integral zeta [kappa_a-E(s_I(P_NH_epsilon)h_c)-d_H]
      <=(C/N){||zeta'||_1+integral zeta(C_f+|c'|)}
        +(C/N)[1+(N epsilon)^(-beta)]
                   integral zeta Lambda_(epsilon,c)d_H. (NPD16)

There is one COMPLETE low-frequency term `P_NH_epsilon`; it is not
assumed small by a modewise argument. The ordinary posterior, the
actual original bit, and its Brier deficit appear together throughout.

For a constant c, the last term is at most

    C [epsilon^(-1)(epsilon^(-beta/p_*)+|c|)/N]
           [1+(N epsilon)^(-beta)] integral zeta B_epsilon.
                                                               (NPD17)

Thus a proposed native closure using NPD16 has two explicit quantitative
obligations: control this displayed scale-weighted ambiguity, and keep
the low-frequency face below the unconditional spread by a positive
margin. The unweighted logarithmic PFF integral alone supplies neither
statement. No claim that the scale factor is optimal is needed for this
limitation; it is the exact cost of the proved kernel comparison.

## 5. Why a product receiver does not remove the ordinary time derivative

For completeness, define `u=j/rho` and `c_col=n/rho-r u`. NPD4 gives

    r_t+u r_y=-rho^(-1) partial_y(rho c_col).             (NPD18)

For a local primitive `g(t,y)=integral_(y0)^y r(t,z)dz`, this is

    g_t=-(r u+c_col)(y)+(r u+c_col)(y0)
            +integral_(y0)^y [r u_y-c_col(log rho)_y]dz. (NPD19)

At a literal product receiver, its instantaneous velocity means may
vanish. Nevertheless the SAME H_epsilon and g in NPD18--19 are driven
by the ordinary parent j,n. Those fields cannot be replaced by receiver
means while keeping the same decoder. NPD14 is a proved, explicitly
priced estimate of this ordinary derivative, not such a replacement.

All source clocks and variables retain the scope of BAM/BFM/DPC. A
recent population with external immigration has additional source terms
in NPD4 and NPD15; this note has not silently removed them. The original
continuous birth variable may be mixed only with its previously declared
weights and is not newly revealed to the posterior.

Inputs: BAM27 v1 (`411ff2a60d1f636cd59959d7b51bb281222bd43a`) for the true
birth-anchored original-color moment estimate; BFM27 v1
(`39a1ff4cade45301f1fdc73e7da96d0ac794f923`) for the same-noise decoder
and exact deficit; DPC27 v1 (`af378f9bd27c6896fff430b0b6e63b94767a63d9`)
for the full primitive identity; and PFM27 v1
(`9fcdd85a97f805e670c945fbc02c61395c7ac308`) for the unchanged full-row
test bound and positive-age unconditional spread. No density of the
actual phase law, Borel graph exclusion, or target Holder theorem is
asserted.
