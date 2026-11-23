# Intermediate power bases: the complete shared finite-mark current

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **IPF35**. Status: exact same-law source, finite-mark and
parameter identities; independent audit requested. No uniform rough
current/covariance-copy estimate is asserted.

## 1. The actual base and the literal zero-observation baseline

Use the one conservative DCC law mu_t of mass M, its full common even row
q in [a,b], and the PGC caps. Write

    0<=u_i=1-f_i/H<=1,  u_0u_1=0,
    A u_i>=-C/H+(delta/H)J_(f_i),  0<delta<=a.

Every true receiver is included. Fix constants 1<r<c and 0<p<1/2,
and set

    k=r+(c-r)/p,   c=r(1-p)+kp,
    P_r=K((u_0^r+u_1^r)mu),  a_i=K(u_i^k mu),
    R_i=P_r^(1-p)a_i^p,  N=int(R_0+R_1).                     (I1)

K is ONE common Gaussian observation. The base is the actual weighted
prior in I1, rather than an independently chosen density. Put

    U_c=int(u_0^c+u_1^c)dmu,  Z=N-U_c.

Holder first gives
`(K u_i^r)^(1-p)(K u_i^k)^p>=K u_i^c`; also P_r>=K u_i^r.
Hence Z>=0, and its literal zero-observation face is zero. MPB35 pays
the two signs of the actual calendar variation of U_c, provided the
native entrance is close to its upper value M. This uses the same fixed
c as I1. It does not change a bound relative to N into one relative to Z.

The total positive Euler tests for the three observed slots are

    T_*=(1-p)(R_0+R_1)/P_r,   T_i=p R_i/a_i,
    phi_*=K^*T_*,  phi_i=K^*T_i.                              (I2)

Zero slots can be handled by positive regularization and monotone or
dominated passage on the stated finite expressions. No source-prior or
observed-row refitting occurs.

## 2. A genuine source condition and the favorable p derivative

Assume **kp>=1**. The complete scalar upper-source debit is

    (C/H) int sum_i [r u_i^(r-1)phi_*+
                                      k u_i^(k-1)phi_i]dmu.  (I3)

Since a_0+a_1<=P_r, concavity gives T_*<=(1-p)2^(1-p).
The base part of I3 is therefore at most
`r(1-p)2^(1-p) CM/H`. For each colored part,

    K(u_i^(k-1)mu)<= (K mu)^(1/k) a_i^(1-1/k),

and p-1/k>=0. Since a_i,P_r<=K mu, its debit is at most
`kp CM/H`. Consequently the TOTAL source is bounded by

    [2^(1-p)r(1-p)+2kp] CM/H <= 2c CM/H.                    (I4)

The condition kp>=1 is a real generic scalar gate. If an opposite
color supplies order-one observed base mass while a small isolated
active color has u=epsilon, its colored source term scales as
epsilon^(kp-1). Thus the tempting regime kp<1 has no width-free I4
without an additional premise. This is a scalar diagnostic, not a
native PDE counterexample.

Keep r,c,mu,K and the fields fixed while varying p. At an output y,
let Q_r be the posterior with source weight u_0^r+u_1^r, and Q_i the
posterior with source weight u_i^k. On the support of Q_i the base
weight is exactly u_i^r. Since p k'=-(k-r),

    partial_p log R_i
      =log(a_i/P_r)-(k-r) E_(Q_i)log u_i
      =-KL(Q_i||Q_r).                                        (I5)

Decreasing p therefore supplies the favorable term
`-p' sum_i int R_i KL(Q_i||Q_r)`. The baseline U_c has no parameter
derivative because c is fixed. This identity uses the actual weighted
base Q_r; replacing it by the unweighted posterior would be incorrect.

## 3. Exact full finite-mark completion with one common receiver

At an active source of color i, put u=u_i>0 and t=u^(k-r). For one
velocity increment w write phi_*'=phi_*(z+w), phi_i'=phi_i(z+w),
and s=u_i(z+w)/u. The TRUE receiver obeys 0<=s<=1/u. The common
receiving variable s appears in BOTH powers. The exact field/current
contribution from this source, before the nonnegative other-color
receiving births are added, is

    u^r [phi_*' s^r+t phi_i' s^k
                  -(r phi_*+kt phi_i)s
                  +(r-1)phi_*+(k-1)t phi_i].                 (I6)

To verify I6, for each power m=r,k expand
`Y(u^m phi)+L_q(u^m phi)` and subtract
`m u^(m-1)phi A u`. The remaining receiving expression is
`u'^m phi'-u^m phi-mu^(m-1)phi(u'-u)`. Summing the two powers gives
I6. If the true receiver has the other active color, its extra base
and colored receiving terms are nonnegative and were not erased
from the exact identity. At an inactive source u_i=0 the derivative
of either power vanishes and all its receiving terms are nonnegative.

For positive tests, the sharp unpaired scalar lower bound in I6 is
the minimum over 0<=s<=1/u. It has a unique unconstrained minimizer
s_*>0 determined by

    r phi_*' s_*^(r-1)+kt phi_i' s_*^(k-1)
                              =r phi_*+kt phi_i.              (I7)

The constrained minimizer is min(s_*,1/u). Thus the shared dual is
explicitly one-dimensional and retains the actual upper cap. Splitting
I6 into two independent scalar minima is a valid weaker lower bound,
but discards the shared-receiver reserve.

For an even pair w,-w put s_+,s_- and corresponding primed tests in
I6. Its exact paired contribution, INCLUDING the PGC reserve, is

    (q u^r/2) { sum_(sign=+,-)
       [phi_*^sign s_sign^r+t phi_i^sign s_sign^k
        -(r phi_*+kt phi_i)s_sign
        +(r-1)phi_*+(k-1)t phi_i]
       +(delta/q)(r phi_*+kt phi_i)|s_++s_--2| }.              (I8)

Here `J_f=(1/2)int |delta_w^2 f| nu(dw)`. Formula I8 keeps every
receiving mark and the original sender coefficient q(z,w). No claim
of equality between differently weighted observed coefficient arrays
is made. Integrate I8 first on finite annuli; pass to the complete
operator only under the finite classical stage's established full-tail
integrability. The scalar source is I4 and all other-color births
remain favorable. This is the complete finite-mark interface of I1.

## 4. Local shared-receiver calculation and its rare-posterior gate

For a local constant diffusion, minimizing the second-order source
increment in the two powers gives, at each active source,

    u^r { L phi_*+t L phi_i
       - |r grad phi_*+kt grad phi_i|^2 /
                     [r(r-1)phi_*+k(k-1)t phi_i] }.           (I9)

The same diffusion normalization must be used in L and the square.
In particular the extra r(r-1)phi_* is a real positive birth; it is
absent from the unweighted-base PNS completion.

For the formal local scalar calibration, use saturated binary weights
and a binary posterior zeta in (0,1). This is an algebraic calibration,
not an identity observation of the actual disjoint source fields. Put

    f(zeta)=zeta^p+(1-zeta)^p,
    T_*=(1-p)f,
    T_0=p zeta^(p-1),  T_1=p(1-zeta)^(p-1).

The ordinary passive scalar Fisher coefficient is -f''>0. Formula
I9 retains the exact fraction

    Delta(zeta)=1-(1/(-f'')) sum_i zeta_i
       (r T_*'+k T_i')^2 /
                         [r(r-1)T_*+k(k-1)T_i].              (I10)

This is a calibration of the shared local dual, not a finite Gaussian
output substitution. At the balanced posterior it reduces to

    Delta(1/2)=1-k^2(1-p)/
                    [k(k-1)+r(r-1)(1-p)/p].                 (I11)

For every fixed r,k,p, direct comparison of the powers as zeta tends
to zero gives

    Delta(zeta) -> (kp-1)/(k-1).                              (I12)

Indeed only the color-zero term has order zeta^(p-2); its ratio to
`-f''` tends to k(1-p)/(k-1). Thus a favorable order-one balanced
fraction does not by itself give an order-one uniform reserve.
When c-r is fixed and p decreases, I12 is of order p if c-r>1,
and of order p^2 if c-r=1. Taking c-r<1 eventually violates the
generic source gate kp>=1. These are exact parameter restrictions,
not a counterexample to a more elaborate same-law current argument.

## 5. Scope and next obligation

I4, I5 and I8 provide the promised actual full finite-current
calculation for the intermediate base. I8 preserves the coupled
receiver, the upper cap and the paired curvature reserve. A successful
continuation must compare THIS shared dual, with the actual differently
weighted sender arrays, against a positive covariance-copy action or a
relative Jensen-gap current. I11 alone cannot justify that comparison;
I12 and the source gate identify two distinct restrictions on it.

Complete antecedents read: PNS35
`4ecf79fe9a8d8b3228c8e5a10491035b24c0ef3a`; MPB35
`4e437d99318afbef62b53d73116b5ac553331a01`; FPC35
`344dcc32223b4817dd9fc03417fe81426c4461f4`; PGC35
`d51f6af0382a6a33828fdc439d07c9addbe04fd8`. The intermediate-base
proposal was supplied by the root agent; the finite calculation here
keeps its source and shared-receiver structure explicitly.
