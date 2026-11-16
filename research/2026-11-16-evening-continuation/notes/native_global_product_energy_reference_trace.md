# A global L2 trace for full product-source jump energy

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **GPE26**, version 1.
Status: complete conditional global L2 theorem; independent audit requested.
Dimension one; every 0<sigma<2.
This is a CONSTANT-reference theorem with an exact instantaneous
product-source energy premise. The native receiving-energy trace
is not asserted to be paid.

A blockwise critical estimate need not imply a density. Here the
complete source energy does yield a GLOBAL L2 bound by one weighted
Schur calculation across all kinetic ages and frequencies. The
parent position can be arbitrary: its Fourier phase has modulus one.
This avoids both a false independent-mark argument and an unproved
square summation of separately optimized dyadic bounds.

## 1. The reference potential and the trace theorem

Let S_h be the constant one-dimensional kinetic stable semigroup
with backward generator

    v partial_x+a0 L_0,       symbol(L_0)=-|zeta|^sigma,
    a0>0,                    0<sigma<2.

For a smooth compactly supported test f(t,x) on (0,H) times R,
extend f by zero in physical time and define

    psi_f(s,x,v)=int_0^infinity
          S_h[f(s+h,.)](x,v)dh,       0<s<H.          (GPE1)

Only h<H-s contributes. Let x_s be ANY measurable real-valued
function. Then

    int_0^H ds int_R dv Gamma_0 psi_f(s,x_s,v)
                       <=(2 pi/a0)||f||_(L2_(t,x))^2,       (GPE2)

using unitary Fourier transforms and
Gamma_0 psi=int |psi(v+w)-psi(v)|^2 nu_sigma(dw).
A different Fourier convention only changes the displayed
normalizing constant. The bound is independent of x_s.
In particular it may be applied pathwise to an actual parent
position, without any velocity moment or activity premise.

## 2. Exact velocity transform

The spatial Fourier formula for the reference gives, after
taking the unitary velocity transform,

    psihat_v(s,x,zeta)
       =int_0^infinity h^(-1) exp(i zeta x/h)
             exp[-c |zeta|^sigma h]
                          fhat_x(s+h,zeta/h)dh,
    c=a0/(1+sigma).                                   (GPE3)

The factor h^(-1) is the exact velocity/spatial Fourier
Jacobian. The kinetic damping follows from
|zeta/h|^sigma h^(1+sigma)=|zeta|^sigma h.
For smooth f the formula is first justified with a positive
age cutoff; its ordinary velocity L2 limit follows from
int_0^H h^(-1/2)||f(s+h,.)||_2 dh<infinity.

Discarding the phase in GPE3 gives

    |zeta|^(sigma/2)|psihat_v(s,x_s,zeta)|
                  <=(T |fhat_x|)(s,zeta),

    (T F)(s,zeta)
      =|zeta|^(sigma/2)int_0^infinity
             h^(-1)exp[-c|zeta|^sigma h]
                                  F(s+h,zeta/h)dh.       (GPE4)

It remains to bound this ONE positive integral operator on
L2(R times R), with Lebesgue measures ds d zeta and dt dk.
No spatial point or parent path occurs in T.

## 3. Weighted Schur across all ages and frequencies

Use the positive weights

    A(t,k)=|k|^(-1/2),      B(s,zeta)=|zeta|^(-1/2)

away from the zero-frequency null sets. Direct integration gives

    T A
      =|zeta|^((sigma-1)/2)
            int_0^infinity h^(-1/2)e^(-c|zeta|^sigma h)dh
      =sqrt(pi)c^(-1/2) B.                              (GPE5)

For the transpose, the change zeta=h k has Jacobian h.
Consequently

    (T^* B)(t,k)
       =|k|^((sigma-1)/2)
           int_0^infinity h^((sigma-1)/2)
                      exp[-c|k|^sigma h^(1+sigma)]dh

       =[sqrt(pi)/((1+sigma)sqrt(c))] A(t,k).           (GPE6)

For the last equality put
u=c|k|^sigma h^(1+sigma); the gamma parameter is exactly 1/2.
Both integrals converge at zero and infinity for every sigma>0.

The product of the two Schur constants is

    pi/[(1+sigma)c]=pi/a0.                              (GPE7)

For completeness, weighted Cauchy--Schwarz gives
|TF|^2<=(TA) T(|F|^2/A). Integrating and using GPE5--6
proves

    ||T F||_2^2<=(pi/a0)||F||_2^2.

Positive truncations justify the argument despite the
unbounded auxiliary weights at zero. They are Schur weights,
not hypotheses on the data. Monotone convergence removes
the truncations.

Finally the exact stable Fourier identity is

    int dv Gamma_0 psi(v)=2 int |zeta|^sigma
                                         |psihat_v(zeta)|^2d zeta.

Together with GPE4--7 and spatial Plancherel, this proves GPE2.
The same proof bounds the full age integral directly; no
B^0_(2,infinity)-to-L2 inference is made.

## 4. The full product-source cross forcing is therefore L2

Let the actual parent have finite mass M_parent and arbitrary
positions X_s. Let alpha_s be a nonnegative source intensity/gate
bounded by A_max. At each parent state use a velocity density
eta_s(omega,v) and a nonnegative physical row q_s(omega,v,w).
Assume the pointwise joint source/row domination

    eta_s(omega,v) q_s(omega,v,w)<=K                 (GPE8)

for all variables, up to null sets, with the stable measure
nu_sigma(dw) kept separately. No evenness of q is needed in
this energy statement.

For a field U define the EXACT instantaneous source work

    E_src=int_0^H ds E_parent[
          alpha_s int dv eta_s(v)int nu_sigma(dw)
                    q_s(v,w)|U(s,X_s,v+w)-U(s,X_s,v)|^2].
                                                           (GPE9)

Assume E_src<infinity. Define the full bilinear source by

    <C_s,varphi>
      =E_parent[alpha_s int dv eta_s(v)int nu_sigma(dw)
             q_s(v,w) Delta_w U(s,X_s,v)
                                      Delta_w varphi(X_s,v)],

and its projected reference Duhamel distribution by

    F=proj_x int_0^t S_(t-s)^* C_s ds.                  (GPE10)

Then F is an ACTUAL L2 function, with

    ||F||_(L2((0,H) times R))
       <=[2 pi A_max K M_parent/a0]^(1/2)
                                                   E_src^(1/2). (GPE11)

Indeed duality with f gives the same source pairing with
psi_f. Cauchy--Schwarz in the ENTIRE source/mark measure gives

    |<F,f>|<=sqrt(E_src)
       {int ds E_parent[alpha_s int eta_s q_s
                                           |Delta psi_f|^2]}^(1/2).

The second factor is at most
sqrt(A_max K M_parent) times the uniform trace in GPE2.
Riesz representation proves GPE11. The source positions,
coefficient labels, receiving marks and source energy remain
literal throughout. Arbitrary routing of velocity frequencies
by q is already allowed by this proof.

For a signed relative label b with |b|<=C q, replace q Delta U
in GPE10 by b Delta U. The same conclusion holds with the
extra factor C, using b^2/q<=C^2 q in Cauchy--Schwarz.
Zeros of q contribute nothing.

Finite physical annuli give the ordinary weak Duhamel identity.
If they exhaust the full mark set, the omitted part's source
energy tends to zero by GPE9. GPE11 applied to that difference
shows STRONG L2 convergence of the outputs. Thus every receiving
tail is retained, and the full-mark limit is stronger than a
mere subsequential distributional limit.

Boundedness of U is not needed for GPE11 once its full source
energy is finite. It remains useful for native applications and
for comparison with entropy work.

## 5. Original and natural product sources satisfy the row domination

For a fixed bounded receiver eta and an original stable-comparable
row q<=Lambda, GPE8 holds with K=Lambda||eta||_infinity.

For the ACTUAL NLA Student-ground product channel,

    eta_g(v)=r(v)g(v)/a_*,
    Q_g(v,w)=q(v,w)g(v+w)/g(v),
    a_*=int r(v)g(v)dv,

one has the exact cancellation

    eta_g(v)Q_g(v,w)=r(v)q(v,w)g(v+w)/a_*.

Hence the COMPLETE joint row obeys GPE8 with

    K=Lambda||r||_infinity||g||_infinity/a_* .        (GPE12)

This holds also for unbounded receiving velocities; it does
not replace the natural row by an even row or omit its tail.
The canonical natural drift does not enter the bilinear jump
form itself. If a separate drift forcing is present in an
identity, it must be retained separately.

For the genuine constant reset rate alpha_s=a_*, the product
A_max K cancels this normalization exactly. A finite cohort mass
and any bounded actual sender gate remain explicit. The source
energy in GPE9 is still evaluated at the literal fresh receiver,
with the SAME natural physical row Q_g.

The post-source reference in GPE10 is S_h. This theorem does not
identify it with the natural actual propagator, nor does it
silently apply a terminal ground weight. Its direct natural
meaning is an L2 bound for the natural bilinear SOURCE form
propagated by this declared constant reference. Any use inside
a different exact ledger must keep that declared interface.

## 6. Entropy and the remaining native trace obligation

For Bernoulli entropy
phi(u)=u log u+(1-u)log(1-u), its Bregman divergence satisfies

    d_phi(a|b)>=2|a-b|^2,     0<=a,b<=1,

with the usual extended endpoint convention. Thus a bound on
the instantaneous PRODUCT-source Bernoulli work implies GPE9
and GPE11 with its square root. No endpoint floor is required.

NET26 pays ordinary actual-law entropy production of the native
harmonic field, using its first-cohort fidelity. NLA also pays
count-weighted actual future bracket work. Neither statement is
automatically GPE9: the latter averages Gamma U at the FRESH
receiving state at the source time itself.

The genuine Campbell formula identifies that source trace with
a sum of receiving values of Gamma U at reset events. A small
count-weighted ordinary integral of Gamma U is a different
quantity. Its equality with, or domination of, the instantaneous
receiving trace has not been proved here.

Therefore the constructive conclusion is conditional but global:
IF an exact native identity produces the bilinear forcing GPE10
with PAID source energy GPE9, then its projected constant-reference
term has a genuine L2 density and a vanishing norm when that
energy vanishes. This settles the square-summability concern for
that interface. It leaves the exact source trace and actual
propagator/coupling obligations intact.

PEL26's stationary upper-activity scaling shows why no additional
positive Sobolev power multiplied only by sqrt(E_src) is available
in the wider class. It is consistent with, and calibrates, the
critical GLOBAL bound GPE11.

## Provenance

- Root proposed testing global L2 square summation after the critical
  energy-label calibration. GPE3--7 supply the direct full operator
  estimate instead of summing separate optimized blocks.
- PEL26 v1, a33ac62eab74649b2aa6ceeb6dca14d164626bfe:
  critical energy scaling, with its nonharmonic/no-lower-activity
  scope retained.
- ACP26 v1, f0afb7629eabfd7e0014ac1c54461452e41fb347:
  actual-parent product reference map and full source bookkeeping.
  The stronger energy premise permits GPE to dispense with the
  parent oscillation assumption.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9,
  NLA10 and NLA18--22: exact natural row/drift, ordinary future
  energy and the receiving-trace distinction.
- NET26 v1, e2a6dafda306a8d224565d8c3f4109178512939b:
  paid ordinary native entropy work, not a product-source trace.

The weighted Schur theorem, full-source duality and stated
normalizations require independent written review before
checked status.
