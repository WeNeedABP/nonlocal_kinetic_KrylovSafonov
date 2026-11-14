# The transverse velocity-observation shift has a structural payment

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **TSP**, version 1.
Status: written auxiliary theorem; independent audit requested.
The native signed covariance inequality and the exact target remain open.

This note reduces PRC's unpaid covariance to translations in the spatial
observation F only, while keeping its SAME joint posterior u(F,D), actual
population, physical small square, and full large receiving loss. It does
not remove D from the experiment or differentiate the physical row.

## 1. Exact experiment and statement

Use PRC/PRC-L at a fixed physical time, with finite colored parent M,
`I in {0,1}`, `0<=tau<=H`, and fixed `epsilon>0`. The observation and
weight are

    F=X+tau V+epsilon Z,  D=V-Y,
    dN=g_0(V)h(F)d(M tensor rho(Y)dY tensor phi(Z)dZ).

The harmless fixed source normalization can be included in every term.
The positive density rho satisfies
`|partial^beta rho|<=C_beta rho` for `|beta|<=2` and bounded first
logarithmic derivative, exactly as in PRC-L. The original even row q
obeys the fixed ellipticity bounds. Let p_i be the actual weighted
output densities, `p=p_0+p_1`, `u=p_1/p`, and

    R=int p u(1-u),
    c(F,D,w)=Cov_N(I,q(x,v,w) | F,D),
    m(F,D,w)=p(F,D)c(F,D,w).

Define the two signed covariance terms, at the canonical small cutoff,

    S_diag=int_{0<|w|<=1} int m(F,D,w)
      [u(F+tau w,D+w)+u(F-tau w,D-w)-2u(F,D)] dF dD nu(dw),

    S_x=int_{0<|w|<=1} int m(F,D,w)
      [u(F+tau w,D)+u(F-tau w,D)-2u(F,D)] dF dD nu(dw).

Let D_sm be PRC's TRUE physical small square,

    D_sm=E_N int_{0<|w|<=1} Q_G(x,v,w)
                    |u(F+tau w,D+w)-u(F,D)|^2 nu(dw),
    Q_G=q G(v+w)/G(v),  G(v)=g_0(v)h(x+tau v+epsilon Z).

**Theorem TSP.** For each eta>0 there is a finite structural C_eta,
independent of M, epsilon and the native index, such that

    |S_diag-S_x| <= eta D_sm+C_eta R.                 (TSP1)

The constants may depend on the fixed horizon, weights, rho bounds,
dimension, order and ellipticity tuple. The formula is homogeneous in
the finite population. The fixed positive observation floor supplies
the legality of the individual covariance terms, as in PRC-L; it does
not enter the payment constant.

## 2. Uniform D-score bounds for the signed coefficient density

For each fixed w put

    k_i(F,D,w)=h(F) int g_0(v) q(x,v,w) 1_{I=i}
                rho(v-D) phi_epsilon(F-x-tau v) dM.

Then `lambda p_i<=k_i<=Lambda p_i`, and differentiation in D acts
only on rho. In particular, for every multiindex of order at most two,

    |partial_D^beta p_i|<=C_beta p_i,
    |partial_D^beta k_i|<=C_beta Lambda p_i.             (TSP2)

If both colors have positive total mass, p_i is positive everywhere.
Writing `a_i=k_i/p_i`, quotient differentiation gives
`|partial_D^beta a_i|<=C` through order two. The exact signed density is

    m=(p_0 p_1/p)(a_1-a_0).

Put `r=u(1-u)` and `b=p r=p_0 p_1/p`. The same product and quotient
rules, with only the bounded relative derivatives in TSP2, give

    |partial_D^beta m|<=C b,   |beta|<=2,
    |partial_D u|<=C r.                                 (TSP3)

For example `partial_D u=r(partial_D log p_1-partial_D log p_0)`.
Also `|partial_D log b|<=C`. Hence, for `|z|<=1`,

    b(F,D+z)<=C b(F,D),
    |partial_D^beta m(F,D+z,w)|<=C b(F,D), |beta|<=2.
                                                               (TSP4)

The bounds are uniform in w; q is merely bounded and measurable.
If one color is absent, m=0 and the theorem is trivial. No derivative
of q with respect to any physical or observation variable is taken.

## 3. Move only the auxiliary D translations onto m

Fix w and put `a=tau w`. The difference between its two covariance
integrands, after integration over outputs, is

    E_w=int [m(F,D-w,w)-m(F,D,w)] u(F+a,D)
             +[m(F,D+w,w)-m(F,D,w)] u(F-a,D) dF dD.
                                                               (TSP5)

This is a D change of variables only. In particular it does not shift
the physical parent, row, or the F argument of m. Taylor's integral
formula in D and TSP4 give

    |E_w| <= C |w| int b(F,D)
        (|u(F+a,D)-u(F,D)|+|u(F-a,D)-u(F,D)|) dF dD
                  +C |w|^2 R.                         (TSP6)

The linear term contains the difference between the two F-shifted
values: the constant u(F,D) cancels between the two signs. The Taylor
remainders have absolute integral at most `C |w|^2 R` since `0<=u<=1`.
This cancellation is why an unpaired first-order bound, which would
cost `int |w| nu(dw)`, is unnecessary.

## 4. The true physical square absorbs the remaining mixed term

From TSP3, integration along a D segment gives

    |u(F+a,D+w)-u(F+a,D)|
                   <=C |w| r(F+a,D),                  (TSP7)

using the bounded log-odds derivative to compare r along that segment.
The map `z -> z(1-z)` is 1-Lipschitz on [0,1]. Therefore, if
`delta_+=|u(F+a,D)-u(F,D)|`,

    delta_+ <= |u(F+a,D+w)-u(F,D)|
                         +C |w| (r(F,D)+delta_+).

Choose one structural `r_0 in (0,1)` small enough that the last delta
coefficient is at most one half when `|w|<=r_0`. Then

    delta_+ <=2 |u(F+a,D+w)-u(F,D)|+C |w| r(F,D).         (TSP8)

The analogous estimate holds with both signs reversed. Combining
TSP6 and TSP8, and applying Young's inequality to
`|w| p r |Delta_diag u|`, yields for every eta>0

    int_{|w|<=r_0} |E_w| nu(dw)
      <=eta int p int_{|w|<=r_0}
                       |Delta_diag u|^2 nu(dw)+C_eta R.
                                                               (TSP9)

Here `r^2<=r` and `int_{|w|<=1}|w|^2 nu(dw)<infinity` are sufficient.
The two signs are combined by the symmetry of the mark domain; no
evenness of the ground-transformed row is asserted.

For `r_0<|w|<=1`, simply use `|m|<=C p r`, `0<=u<=1`, and the
finite mark mass. Both the original and D-shifted expressions in
TSP5 have absolute integrals at most C R. This part costs C R.

Finally, the original ellipticity and bounded small-mark logarithmic
derivatives of G give `Q_G>=c>0` for `|w|<=1`. Thus the plain output
square in TSP9 is bounded by a structural multiple of the ACTUAL
D_sm. Renaming the Young parameter proves TSP1.

Every calculation can first be made with `ell<|w|<=1`. Its constants
are independent of ell. PRC-L's fixed-floor estimates justify the
limits of S_diag and S_x and the physical square; alternatively TSP9
proves absolute convergence of their integrated difference directly.

## 5. Consequence for the actual current and unresolved obligation

Combining TSP1 with PRC9, for any `0<eta<1/2`, gives

    J <=(C_0+C_eta)R -(1/2-eta)D_sm-R_lg+S_x.           (TSP10)

The true full large receiving loss R_lg is untouched. A native signed
prefix estimate paying S_x by the remaining negative forms and a
structural risk clock would therefore close the same PRC-C argument.

S_x is still a conditional coefficient/color covariance. Its posterior
remains the joint u(F,D), not a separately refitted scalar posterior.
The theorem supplies no sign for S_x, no new modulus for the same
harmonic field U, and no identification of the observed posterior with
a solution of a spatial elliptic equation. Its useful effect is to
isolate the singular part in the F direction: roughness of the fixed
auxiliary velocity observation can be paid with structural constants.

Exact inherited sources:
- PRC, `bcc24c5be9d723a0ef1df376fb913221e30739fc`.
- PRC-L v2, `1869d07b4d3dfd8eae17a05b2f88b0e8178f6049`.
- PRC-C, `d9abebd4ad91abb312fcdf3819f3826178b905ae`.

Next mathematical action: test S_x against the actual fixed future
reward and its spatial receiver average, preserving the same joint
posterior and the remaining physical square. This is a sharper
spatial-current interface, not a solution or a renaming of a proved
bound as the missing native inequality.
