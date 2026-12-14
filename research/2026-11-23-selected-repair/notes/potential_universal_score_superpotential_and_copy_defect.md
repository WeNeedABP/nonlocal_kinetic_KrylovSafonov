# A universal relative superpotential and its exact weighted-kernel copy defect

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **USP37**.
Status: proved universal superpotential construction and exact finite
product/copy identities; independent audit requested. The corrected
complete current is not yet bounded below by a closing error.

The root independently proposed replacing the actual-q potential by a
universal relative potential. The explicit construction here integrates
TPD's existing universal Student barriers, avoiding a new Bellman/DPP
existence premise. The root also proposed keeping the gray penalty
unweighted while weighting the Jensen gap; that convention is used in
sections 5--7.

## 1. Exact inputs and conventions

Read GSC37, `potential_gaussian_negative_kernel_score_clock.md`, frozen
blob `ce1767a307c609feac6bdcec4697eb7304b337fa`, and its independent audit
`d8ad894ad275ba2a946f26cacf4f71138077be3b`. Its complete TPD26, CFC35,
RTO35 and BRC36 antecedents were also read in the exact versions listed
there. In particular TPD26 is
`6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`.

Fix terminal T and the entire independent future covariance field N as
a parameter. At each future u, let

    h_u=T-u, kappa_u=h_u^(-1/sigma)sqrt(g_u), c_u>=1

be GSC's exact covariance score parameters. Fix
`0<r<min(1,sigma)` and `0<b_0<min(r,b_TPD)`.

Work in common free coordinates. Write `e=z-y` for the source relative
to one fixed output. A physical velocity mark at time t changes e by

    L_t w=(-tw,w).

The actual full stable row remains any even row in the stipulated
fixed positive interval. No prospective potential is used to change
that row or its source constraints.

## 2. An explicit superpotential valid for EVERY actual row

For each future u define the scalar and linear phase projection

    A_u=c_u/h_u,
    Pi_u e=A_u e_x+(1+A_u u)e_v.                            (U1)

At earlier time t,

    Pi_u L_t w=[1+A_u(u-t)]w=:b_u(t)w,
    ell_(t,u)=int_t^u b_u(s)^sigma ds >=u-t.                 (U2)

The coefficients in U1 are fixed when N and u are fixed. Thus there
is no derivative of c_u or kappa_u when t varies.

Let `W_rho(ell,z)` be the explicit nonnegative Student barrier in
TPD26 for a terminal ball of radius rho, with the physical upper row
bound absorbed into its clock. It obeys

    W_rho(0,z)>=1_(|z|<=rho),
    partial_ell W_rho-L_k W_rho>=0 for EVERY admitted even k,
    sup_z W_rho(ell,z)
       <=C min(1,[rho/ell^(1/sigma)]^b_TPD).                (U3)

TPD supplies bounded smooth spatial derivatives at every rho>0 and
its full stable integral. Define the nonnegative dyadic soft barrier

    B_(u,N)(t,e)
      =C_r sum_(j>=0)2^(-rj)
          W_(2^j/kappa_u)(ell_(t,u),Pi_u e).                (U4)

Choose the fixed C_r large enough that the terminal ball sum dominates
`<kappa_u Pi_u e>^(-r)`. A dyadic split in U3 gives

    B_(u,N)(u,e)>=<kappa_u Pi_u e>^(-r),
    sup_e B_(u,N)(t,e)
       <=C min(1,[kappa_u^(-1)/(u-t)^(1/sigma)]^b_0).       (U5)

Because the projected jump multiplier is b_u(t), stable scaling and
U3 imply the pointwise full-row backward inequality

    (partial_t+L_(q,t)) B_(u,N)(t,e)<=0                    (U6)

for EVERY even q in the original bounds. This is the exact projected
time change, not a replacement of q by a constant row.

For a declared terminal-age cutoff epsilon>0 put

    P_N^epsilon(t,e)
      =C int_t^(T-epsilon) kappa_u^sigma B_(u,N)(t,e)du,
                                              t<T-epsilon,
    P_N^epsilon=0,                         t>=T-epsilon. (U7)

The constant C is the same structural majorant used in GSC's negative
Gaussian score clock. Differentiating the lower endpoint and using U6
proves

    (partial_t+L_(q,t))P_N^epsilon
       <=-a_N(t,e)1_(t<T-epsilon)                          (U8)

for every admitted actual q, where a_N is the GSC clock at the current
source/output displacement. All true receiving increments are used.

### Finite-stage regularity and terminal limit

At fixed epsilon and fixed N, the covariances on a positive-age band
have a positive lower eigenvalue and finite upper eigenvalue. Hence
kappa_u,c_u are bounded there. The dyadic radii in U4 are bounded
below, and the Student derivative series converge uniformly on that
band. U7 is smooth in phase and absolutely continuous in calendar
time; U8 holds almost everywhere in time. The full stable generator
is legitimate by the bounded second-derivative core and bounded tail.
The possible covariance jumps at individual u cause no time derivative
of the frozen-u coefficients in U4.

As epsilon decreases, U7 increases. For any actual row, the nonnegative
process `P_N^epsilon(t,e_t)+int a_N 1_(u<T-epsilon)du` is a
supermartingale with its TRUE endpoint value. Conditional monotone
convergence supplies the corresponding nonnegative superpotential
limit wherever its entrance is integrable. No classical regularity
at age zero is asserted. The finite-cutoff form is sufficient for
the finite-stage identities below.

## 3. Uniform-source random bounds, all observer moments and translation

U5 bounds the potential at EVERY displacement by

    P_N^epsilon(t,e)<=B_N(t),

    B_N(t)=C int_t^T h_u^(-1)g_u^(sigma/2)
          min(1,[h_u/(u-t)]^(b_0/sigma)g_u^(-b_0/2))du.     (U9)

For every finite p>=1,

    sup_(t<T) E_N B_N(t)^p <=C_p.                         (U10)

Minkowski proves this directly. The Lp norm of the integrand is at
most `C_p h_u^(-1)min(1,[h_u/(u-t)]^(b_0/sigma))` by CFC's fixed
inverse covariance moments. The same beta-type integral as GSC is
finite. Covariances at different times are not assumed independent.

The assertion is `sup_t E B_N(t)^p<infinity`, NOT
`E sup_t B_N(t)^p<infinity`. Likewise B_N(t) need not have exponential
moments. These distinctions matter for normalization and later limits.

The universal construction depends only on e=z-y, not on the absolute
source or the already selected feedback. Therefore its positive weight

    w_N(t,e)=exp(-gamma P_N^epsilon(t,e)), gamma>=0

defines a CONVOLUTION observation kernel

    k_N(t,e)=K_(Gamma_t(N))(e)w_N(t,e),
    m_N(t)=int k_N(t,e)de.

Its source-independent mass obeys

    exp(-gamma B_N(t))<=m_N(t)<=1,
    E_N m_N(t)>=exp(-gamma E_N B_N(t))>=exp(-C gamma).       (U11)

The averaged bound is uniform in H,R and epsilon. No uniform
positive lower bound for each realized m_N is claimed. In particular
an inverse mass `m_N^(-1)` cannot be controlled merely by U10.

## 4. The boundary covariance mark leaves this potential unchanged

Adding a Poisson variance mark at the current calendar time t changes
Gamma_t, but changes no Gamma_u with u>t. Every coefficient in U7
comes from such future u, except a Lebesgue-null endpoint. Therefore

    P_(N+delta_(t,a))^epsilon(t,e)=P_N^epsilon(t,e).          (U12)

The same is true for w. This identity is exact for the own-time cap
of RTO. It would generally fail if remaining variance marks were
resized as the lower calendar endpoint moves.

Thus the boundary copy varies the Gaussian factor of k and keeps its
current relative weight w fixed. It DOES NOT convolve the entire k.

## 5. Weight the Jensen gap and keep the original gray penalty

In sections 5--7 work before the declared cutoff, `t<T-epsilon`;
after it the source clock in U19--U21 is replaced by zero, as in U8.

At one fixed N define the proposed signed observable

    a_i^k=k_N*(ghat_i mu),  theta_k=(1/2)log(a_1^k/a_0^k),
    N_k=2 int sqrt(a_0^k a_1^k),
    Uhat=2 int sqrt(ghat_0 ghat_1)dmu,
    Ehat=(1+ell)-int(ghat_0+ghat_1)dmu,

    F_k=N_k-m_N Uhat-R Ehat.                               (U13)

The original shifted cap features and source constraints are unchanged.
The ratio band still gives `|theta_k|<=B/2`. The source gradient has
the usual favorable sign for structural R, since `m_N<=1` and the
backprojections are bounded by `m_N exp(B/2)`.

For the constant physical floor, NFR's finite-increment proof applies
to the normalized convolution kernel k_N/m_N: its old-decision Euler
identity and receiving translation are the same. Its effective gray
coefficient is R/m_N>=R. Therefore the near-full source-completed
decision reserve is at least the original kappa_R fraction. This
observation does not pay the actual copy or the weight-time current.

With ghat and mu held fixed, variation of the kernel has derivative

    D_k F_k[delta k]
      =int mu(dz)int dy delta k(y-z)
                          L_0(ghat(z),theta_k(y)),          (U14)

where `L_0=g_0 e^theta+g_1 e^(-theta)-2sqrt(g_0g_1)>=0`.
The derivative of `m_N Uhat` is included here. The gray term has no
kernel variation. The decision derivative cancels because theta_k
is the optimizer for THESE weighted arrays; theta_Gamma from the
unmodified kernel cannot simply be substituted in this statement.

Consequently the explicit time variation of w contributes

    int mu(dz)int K_Gamma(y-z)partial_t w_N(y-z)
                           L_0(ghat(z),theta_k(y))dy.       (U15)

Keeping the gray penalty unweighted avoids multiplying a signed
gray loss by this weight-time derivative. It does not remove any
nonlocal receiving cross increment.

## 6. Exact actual-copy defect, including its Euler decision

For one current capped variance mark b, let G_b be its centered
Gaussian phase-translation law. U12 gives the ACTUAL receiving kernel

    k_b^actual(e)=w(e)(K_Gamma*G_b)(e).

The comparison common convolution of the old kernel is

    k_b^conv(e)=(w K_Gamma)*G_b(e).

Their difference is exactly

    D_b(e)=int G_b(du)K_Gamma(e-u)[w(e)-w(e-u)].             (U16)

It is signed. Its total integral is `m_b^actual-m_N` and need not
vanish. Its receiving weight cannot be replaced by the sender weight.

There is a useful exact first-variation formula for this discrepancy.
Let `k_s=(1-s)k_b^conv+s k_b^actual`, and let theta_s be the actual
old decision formed from k_s and the SAME source features/prior.
Every k_s is positive and retains the ratio band. U14 gives

    F(k_b^actual)-F(k_b^conv)
      =int_0^1 ds int mu(dz)int dy D_b(y-z)
                                      L_0(ghat(z),theta_s(y)). (U17)

This finite variance-mark formula retains the correct intermediate
Euler decisions. If an upper bound is instead obtained by testing
the ENTIRE actual addition at the initial old decision, that is a
separate concavity trial; it must not silently replace theta_s in
the exact two-step discrepancy U17.

NFR can pay the common-convolution comparison, with the declared
remaining floor reserve. U16--U17 are the actual extra covariance
obligation for the weighted kernel.

## 7. Exact physical product and the unremoved cross term

For a fixed positive covariance and a fixed physical sender row q,
write its full even generator on displacement e as L_q. Define

    Gamma_q(K,w)=int q(v)[K(e+L_t v)-K(e)]
                            [w(e+L_t v)-w(e)]nu(dv).

This product increment is absolutely integrable at the small core
for the finite-cutoff smooth tests, and all receiving tails are kept.
The exact identity is

    L_q(Kw)=w L_q K+K L_q w+Gamma_q(K,w).                   (U18)

Since w=exp(-gamma P), U8 gives

    (partial_t+L_q)w >=gamma w a_N+B_q(w;P),

    B_q(w;P)=int q(v)[w'-w+gamma w(P'-P)]nu(dv)>=0.         (U19)

The finite product remainder is especially transparent with

    x=K'/K>0, u=-gamma(P'-P), w'/w=exp(u).

One has EXACTLY

    K B_q(w;P)+Gamma_q(K,w)
       =K w int q(v)[x(exp(u)-1)-u]nu(dv).                 (U20)

The combined integrand in U20 is quadratic at the small core.
Separating it into uncompensated first-order pieces is not allowed
for sigma>=1. It has no fixed sign.

Let C_t denote the literal capped-variance convolution generator on
the Gaussian factor. The frozen physical/kernel-time/copy expression
then contains

    K partial_t w+L_q(Kw)-w C_t K
      >=w(L_q K-C_t K)+gamma K w a_N
                         +K B_q(w;P)+Gamma_q(K,w).          (U21)

The exact definition of C_t is the boundary mark addition from RTO;
it is not silently identified with a constant physical stable row.
U20 is still present even if a separate result controls the negative
part of `(L_q K-C_t K)/K` by a score clock.

An unrestricted minimization of `x(exp(u)-1)-u` over u gives
`log x+1-x`, while combining the physical incoming term first gives
`x exp(u)-1-u` and minimum `log x`. For a Gaussian, turning these
logarithms into a full stable quadratic-tail integral is invalid:
that tail diverges for sigma<2. The ACTUAL bounded increment of P
at the fixed N/time, or the favorable incoming term, must remain.
This warning does not prove that the cross term is unpayable.

## 8. Precise next obligation

USP supplies a universal translation-invariant relative superpotential
on every actual admissible law, with full receiving values, fixed-output
geometry, controlled observer moments and exact boundary-copy dependence.
It also supplies the literal product and copy defects of the proposed
weighted Jensen gap. These are concrete improvements over assuming an
actual-q potential has the required invariance or that the new copy is
a convolution of the weighted kernel.

No inequality in this note controls U16--U21 by the retained decision
reserve and an acceptable paid native-height error. In particular
`(partial_t+L_q)w>=gamma w a_N` alone does not prove that the product
kernel current is favorable. The affine phase-contrast action of
ACP37 may supply a way to pay a genuine completed product, but that
complete identity and its covariance terms remain to be established.
