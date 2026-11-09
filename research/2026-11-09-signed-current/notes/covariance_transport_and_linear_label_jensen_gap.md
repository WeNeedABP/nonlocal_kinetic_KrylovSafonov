# Covariance transport and a quantitative linear-label Jensen gap

Date: 2026-11-09 UTC. Author: `/root/native_regularization`.
Abbreviation: CTJ.
Status: **exact conditional covariance equation and convolution lemmas;
independent audit requested**.

This note supplies the covariance-space equation behind SLP's matrix
linear potential, and two algebraic controls of that potential under a
common observation. It does not remove the oblique covariance faces
identified in CDF, the full Student mixed flux, or the infinite-mark
label problem in FJL. The jointly concave correction below has a paid
absolute-overlap fine face. Its size is of order E, so a signed
corrected-functional argument must retain its entropy term exactly.

## 1. Exact covariance transport

Work in physical phase z=(x,v) in R^(2d). Let

    B = [[0,I],[0,0]],     F(Theta)=B Theta+Theta B^T,

and let g_Theta be the centered Gaussian of covariance 2Theta, with
Theta positive definite. Hold Theta independent of physical time.
Suppose the colored actual measure satisfies the exact fixed-cutoff
representation from FST,

    partial_t mu_i+v.grad_x mu_i
        =partial_(v_alpha v_beta) M_i^(alpha beta)+J_i.

Here M_i is the full small-jump segment tensor at one fixed physical
cutoff, and J_i retains the complete outer-jump source. Set

    P_i=mu_i*g_Theta,  N_i=M_i*g_Theta,  j_i=J_i*g_Theta.

Gaussian integration by parts gives the exact identity

    (partial_t+v.grad_x)P_i
      =partial_(v_alpha v_beta)N_i^(alpha beta)
          -F(Theta):D_z^2 P_i+j_i.                    (CTJ1)

Indeed y_v g_Theta(y)=-2(Theta grad g_Theta(y))_v.
For d=1 the additional term is
`-2Theta_xv partial_xx P_i-2Theta_vv partial_xv P_i`.
There is no sign choice in this transport commutator.

For a symmetric matrix S define the directional covariance derivative
by `partial_(Theta;S)P_i=S:D_z^2 P_i`. For a velocity-indexed symmetric
matrix-valued functional L, write

    Div_(Theta_vv)L
      =sum_(alpha,beta) partial_(Theta;S_(alpha beta)) L_(alpha beta),
    S_(alpha beta)
      =sym(e_(v_alpha) tensor e_(v_beta)).             (CTJ2)

This agrees with Euclidean divergence on the space of symmetric
matrices equipped with its Frobenius inner product. In particular no
off-diagonal factor is suppressed.

Let `R(P)=product_i P_i^(a_i)`, `a_i>0`, and `p=sum_i a_i<1`.
With a fixed nonnegative smooth weight w, put

    E=int w R(P),
    L_(alpha beta)=int w sum_i N_i^(alpha beta) R_i(P).

SLP's exact third-derivative identity then yields

    (partial_t+F(Theta).grad_Theta)E
      = (1/2)Div_(Theta_vv)L+(1/2)T_3+W+O+T_w,
    O=int w sum_i R_i j_i,
    T_w=int R v.grad_x w.                             (CTJ3)

T_3 is the velocity third-derivative form from SLP; W is its exact
spatial-integration weight error. Thus a tensor potential produces a
covariance DIVERGENCE, not a derivative along isotropic heat.

On Sym(2d), `Div_Theta F=(2d+1)tr(B)=0`. Embedding a velocity matrix
into the vv block by iota_v therefore gives the conservative form

    partial_t E
      +Div_Theta[ F(Theta)E-(1/2)iota_v L iota_v^T ]
       =(1/2)T_3+W+O+T_w.                            (CTJ4)

If, as a separate premise,
`ell I<=A_i:=N_i/P_i<=Lambda I`, then

    p ell I<=L/E<=p Lambda I                         (CTJ5)

whenever E>0, and SLP pays T_3 by a positive multiple of the color
score form for sufficiently small fixed p. A Gaussian observation of
a general nonlocal segment tensor does not automatically give the
upper bound in CTJ5: GFT gives moment estimates, not that pointwise
bound. This premise must be proved for the chosen regularization.

Fixed pure-vertical Student convolution gives bounded segment labels
as in FST, but adds the separate actual flux
`-partial_(x_alpha v_alpha) S_H` before the Gaussian observation.
That flux remains on the right of CTJ1 and CTJ3. It is not part of
F(Theta). A fixed Gaussian vertical covariance can instead be included
in Theta itself; a Student primitive cannot be silently so replaced.

CDF independently computes the rank-boundary direction of CTJ4.
Its oblique degenerate faces are generally outflow, while the native
pure-vertical covariance face has zero first-order normal transport.
Consequently CTJ4 does not by itself produce a characteristic from the
paid native trace to an arbitrary positive covariance.

## 2. A pointwise linear-label Jensen estimate

The following is algebraic and does not use a PDE. Let P_i>0 and
N_i=P_i A_i, where A_i takes values in a fixed finite-dimensional
Hilbert space and `||A_i||<=M`. Scalars and symmetric matrices with
the Hilbert--Schmidt norm are included. Define

    R(P)=product_i P_i^(a_i),
    L(P,N)=R(P) sum_i a_i A_i.                        (CTJ6)

Let K be any common probability convolution. Write bars for the
convolved quantities and define its nonnegative concavity gap

    G_R=R(bar P)-K[R(P)]>=0.

Then pointwise in the observed output,

    ||L(bar P,bar N)-K[L(P,N)]||
       <=2 M sqrt(p R(bar P) G_R).                   (CTJ7)

To prove this, fix an output and regard convolution as expectation.
Normalize `x_i=P_i/bar P_i`, so `E x_i=1`, and put
`r=product_i x_i^(a_i)`. Then

    [L(bar P,bar N)-K L(P,N)]/R(bar P)
      =E sum_i a_i A_i(x_i-r).                       (CTJ8)

Weighted arithmetic-geometric mean, including a constant input 1 of
weight 1-p, gives

    sum_i a_i(sqrt(x_i)-sqrt(r))^2
        <=1-p+sum_i a_i x_i-r.                       (CTJ9)

Indeed `sum_i a_i sqrt(x_i)+(1-p)>=sqrt(r)`; substituting it into
the left side leaves at most
`sum_i a_i x_i+(p-2)r+2(1-p)sqrt(r)`, which is no larger than the
right side because `(1-p)(sqrt(r)-1)^2>=0`.
Also, using `E r<=1`,

    E sum_i a_i(sqrt(x_i)+sqrt(r))^2<=4p.

Cauchy--Schwarz in the input and label indices proves CTJ7. Integrating
over all output with no weight gives, when the integrals are finite,

    ||int L(bar P,bar N)-int L(P,N)||
      <=2M sqrt(p E_out(E_out-E_in)),                (CTJ10)

where `E_out=int R(bar P)` and `E_in=int R(P)`.

With a fixed weight w the nonnegative gap is instead exactly
`int w[R(bar P)-K R(P)]`. Its relation to `E_w,out-E_w,in` contains
the additional term `int(K^*w-w)R(P)`. Likewise the integrated L
comparison has the corresponding `int(K^*w-w)L(P,N)` term. These
weight transports cannot be dropped. Centered Gaussian increments
with bounded relative weight derivatives admit their usual second-
order weight estimates; no such full stable-tail bound is assumed
here without an explicit proof.

## 3. A jointly concave quadratic-label correction

The square-root gap in CTJ7 suggests retaining label variation in a
second potential. Set

    C_0=M^2[p+4/(1-p)+1],
    Q(P,N)=R(P)[C_0-sum_i a_i||N_i/P_i||^2].          (CTJ11)

The cone `P_i>0, ||N_i||<=M P_i` is convex. On this cone Q is
jointly concave in all P_i,N_i and

    M^2[4/(1-p)+1]R<=Q<=C_0 R.                     (CTJ12)

Here is a quantitative Hessian proof. Along a straight line write

    dP_i=P_i s_i,
    dN_i=P_i(T_i+A_i s_i),
    m=sum_i a_i s_i,
    F=sum_i a_i s_i^2-m^2,
    T=sum_i a_i||T_i||^2.

Then `A_i'=T_i`, `A_i''=-2s_i T_i`, and
`F>=(1-p)sum_i a_i s_i^2`. Direct differentiation gives

    Q''/R
      =-[C_0-sum_i a_i||A_i||^2]F
        -4sum_i a_i(m-s_i)<A_i,T_i>-2T.             (CTJ13)

Since

    sum_i a_i(m-s_i)^2
       =sum_i a_i s_i^2-(2-p)m^2<=F/(1-p),

the cross term has absolute value at most
`4M sqrt(F T/(1-p))<=4M^2 F/(1-p)+T`. Consequently

    Q''<=-R[M^2 F+T]<=0.                            (CTJ14)

The linear potential has the exact second variation

    L''/R=-(sum_i a_i A_i)F
                        +2sum_i a_i(m-s_i)T_i.      (CTJ15)

Thus a common convolution increases Q in the unweighted integrated
sense, and its Jensen gap controls both density and bounded-label
variation. All matrix statements use a specified finite-dimensional
Hilbert norm, so no matrix order is substituted for this concavity.

For the probability-reference weight in SLP and two colors, the
native absolute-overlap estimate gives immediately

    0<=int w Q<=C_0 int w R
                       <=C_0 rho^(min(a_0,a_1))     (CTJ16)

for total mass at most one. This is a paid fine face at any fixed
positive exponents. It does not suffer the positive density-power
inflation of BPF.

## 4. What a corrected-functional argument must retain

Writing `V=R sum_i a_i||A_i||^2`, CTJ11 is exactly

    Q=C_0 R-V.

The quadratic part V is at most `p M^2 R`, whereas C_0 is of order
M^2 for small p. Therefore Q is of order M^2 R, not p M^2 R.
This does NOT by itself prohibit a useful signed correction. For
example, if a separately proved current inequality has the precise
form

    (1+K C_0) partial_eta E
                      <=K partial_eta Q+physical terms,

then the corrected quantity

    S=E-[K/(1+K C_0)]Q

obeys `S>=E/(1+K C_0)>0` and has the same paid absolute-overlap fine
face. Such an inequality must be derived from the SAME full current;
it is not established by CTJ7 or CTJ14 alone. In particular, the
compensating entropy derivative must remain in the calculation.

Absolute summation of the square-root bound CTJ10 over many covariance
faces can still accumulate a critical logarithmic loss. No signed
face telescope, auxiliary-to-vertical stable comparison, or native
transport bound is inferred merely from that estimate. These are the
next interfaces for testing CTJ11 against SLP, FJL, and TSA.

Frozen inputs and comparisons:

- SLP `sublinear_overlap_linear_tensor_potential.md`,
  `7879700e381e7b3ac2a2572ad3c697e79888163c`.
- FST v2 `fixed_segment_tensor_native_coarse_refit.md`,
  `59d39643e1bcfea79a06556ecbedca48b80b5d34`.
- GFT `gaussian_fixed_tensor_entropy_and_shear_geometry.md`,
  `b23ab2b0d716549e79b4621a2edfae7258285b9a`.
- CDF `covariance_domain_oblique_boundary_flux.md`,
  `b7ad92029c8732bb23db81b093ee22a2f68f6b43`.
- FJL `finite_jump_sublinear_overlap_linear_label_identity.md`,
  `7b4cfd3d0219ede91650e08e6b8a9e1a28367142`.
- TSA v2 `two_slope_stable_auxiliary_flow_and_energy_interface.md`,
  `8fb435cafe4fab800edaa3892540d08d269b0fa7`.

