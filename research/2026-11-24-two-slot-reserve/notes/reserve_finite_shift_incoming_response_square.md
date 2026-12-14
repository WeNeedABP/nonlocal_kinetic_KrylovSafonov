# A finite-shift incoming response square for the quadratic envelope

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **FIR38**, version 1.
Status: proved scalar receiver inequality and exact current reduction;
independent audit requested. The enhanced two-slot Gaussian/stable reserve
and the unrestricted PDE target remain open.

## 1. Exact inherited objects

The inherited source files below are in
`research/2026-11-23-selected-repair/notes/`. Use QSE37,
`potential_quadratic_source_envelope_relative_gap_and_current.md`,
Git blob `ffc8eb9089f566b50757e9585d72eb0c371b3139`; QSL37,
`repair_quadratic_source_envelope_actual_law.md`, blob
`6a6785bc7c7751d3f270abc2f932e53d56fc5a68`; and QRH37,
`root_quadratic_regularized_receiver_hessian_and_response_ratio.md`,
blob `862284cea9f73b665837f936cc8092a7d61199ae`.
The constant-row reassignment is RCD37,
`challenge_rough_row_covariance_and_true_receiver_decomposition.md`,
blob `445f86586419687d3687c5f6a24e4fb1b6f72060`.

Fix one finite prior mu, one positive Gaussian K_Gamma, and the actual
optimized source of QSE. Write

    0<p<=1/4, m=2/p, k>0, c=(k+1)/k,
    P=K_Gamma*mu, A=K_Gamma*(s^m mu), R=A/P,
    B=K_Gamma*(R^(p-1)), J=K_Gamma*(R^p),
    C=s^m B, chi=B s^(m-2), r=v-s.

At positive source amplitude, source stationarity is

    B s^(m-1)=k(v-s),       0<s<=v<=1.

For an oriented physical displacement h, primes denote the literal
receiving values, including v', s', B', J'. In particular neither v'
nor s' is refitted in the actual current. Define

    T=(B/B')^(1/(m-1)),       x_*=s T,
    S=(1-p)(J'-J)+(2-p)C(1-T).

QSE's exact physical completion is

    P_Q=c[S+p B' D_m(s',x_*)+k(r'-r)^2],              (1)

where D_m(x,a)=x^m-a^m-m a^(m-1)(x-a). All statements are first
pointwise at finite marks and then on finite symmetric annuli. Zero
slots contribute no response term and are treated by continuous
extension of the original completion.

## 2. Allocate one declared native-energy term

Let a>0 be fixed and set

    K_a=ak/(1+a).

The elementary completion of squares gives, for every d,e in R,

    k(d-e)^2+a k d^2 >= K_a e^2.

Apply this with d=v'-v and e=s'-s to (1). It yields

    P_Q+c a k(v'-v)^2
      >=c[S+p B'D_m(s',x_*)+K_a(s'-s)^2]
      >=c[S+G_(K_a)],                                (2)

where the last expression uses the independent scalar minimum

    G_K=inf_(x>=0){p B'D_m(x,x_*)+K(x-s)^2}.          (3)

This is a lower relaxation of a true receiving value. The added energy
is precisely c a k times the original full native energy. No source
constraint is changed and no second energy allocation is implicit.

## 3. Exact one-sided finite-shift gain

Suppose B'>=B, equivalently 0<T<=1. Then

    G_K >= [(m-1)K C/((m-1)chi+K T)](1-T)^2.         (4)

**Proof.** The derivative of the objective in (3) is negative at
x=x_* unless x_*=s, and nonnegative at x=s. Its strict convexity
therefore places its unique minimizer in [x_*,s]. On that interval,
Taylor's integral remainder gives

    D_m(x,x_*)
      =m(m-1)int_(x_*)^x (x-t)t^(m-2)dt
      >=m(m-1)x_*^(m-2)(x-x_*)^2/2.

Since pm/2=1 and B'x_*^(m-1)=B s^(m-1),

    p B'D_m(x,x_*) >= [(m-1)chi/T](x-x_*)^2.

The unconstrained minimum of A(x-x_*)^2+K(x-s)^2 is
AK(s-x_*)^2/(A+K), with A=(m-1)chi/T. Substitution of
C=chi s^2 proves (4). The quadratic minimizer lies in [x_*,s],
but only its unconstrained lower minimum is needed. No assumption
that T is close to one has been used. In particular the estimate
retains finite shifts and arbitrarily large increases in B'.

On the response set

    chi>=K/(m-1),                                    (5)

formula (4) immediately implies

    G_K >=(K/2)s^2(1-T)^2,   whenever T<=1.           (6)

Indeed K T<=(m-1)chi. Thus the source-response ratio does not
destroy this one-sided receiving square even when chi is very large.
The weight is s^2 mu, rather than the amplified Euler weight C mu;
that distinction remains essential.

Equivalently, for an absolute numerical b0>0,

    G_K >= b0 K s^2 min{p^2[log(B'/B)]_+^2,1}
                       on the set (5).              (7)

This follows from epsilon=1/(m-1)=p/(2-p),
1-exp(-epsilon u)>=(1-exp(-1))min{epsilon u,1} for u>=0,
and epsilon>=p/2. The bracket [.]_+ denotes positive part.

For comparison, a two-sided bound follows from convexity of
t^(m-1): D_m(x,a)>=(m-1)a^(m-2)(x-a)^2 for x,a>=0.
Its consequence is only

    G_K >=[(2-p)K C/((2-p)chi+K T)](1-T)^2.          (8)

Unlike (4), (8) generally cannot retain a k-sized coefficient on
s^2. The favorable orientation B'>=B in (4) permits the full
m(m-1)/2 curvature, rather than the weaker global coefficient.

## 4. Binary and nearly binary source values

QPW37's maximum principle, blob
`c337495c490be8db08d030dac395896bb9bb237f`, gives s<=k/(k+1)
everywhere. At any source with v=1, stationarity consequently gives

    chi=k(1/s-1)>=1.                                 (9)

More generally chi=k(v/s-1)>=(k+1)v-k. Thus
v>=1-1/(2(k+1)) implies chi>=1/2. For example a=1, K=k/2,
and k<=m-1 make (5) automatic throughout this nearly binary set.

No such claim is made on an arbitrary low native amplitude. At a
low source amplitude one must retain (4) itself or account for the
excluded source set; it is not permissible to insert (6) there.

## 5. Integration: the exact constant-row and rough-row interface

Let q(z,w) be any nonnegative bounded original physical row, even
in w. For two slots sum (2) with the same q and the same prior.
Define the actual response resource

    I_K= sum_i int mu(dz)int q(z,w) s_i(z)^2
              1_{chi_i>=K/(m-1)}
              [1-(B_i(z)/B_i(z+Lw))^(1/(m-1))]_+^2
              nu_sigma(dw).                         (10)

On every finite symmetric annulus, RCD's exact reassignment gives

    sum_i int q S_i dmu
      =sum_i int q C_i j_i dmu+sum_i D_(q,i),

where each analytic j_i is nonnegative and

    D_(q,i)(h)=(1-p)int P(y)[R_i(y+h)^p-R_i(y)^p]
                  [qbar_base(y,w)-qbar_color,i(y,w)]dy.

Consequently, with a=1 and K=k/2,

    Physical_Q+c k E_native
      >=c sum_i int q C_i j_i dmu dnu_sigma
             +c sum_i int D_(q,i)(Lw)dnu_sigma
             +(c k/4) I_(k/2).                       (11)

Formula (11) allocates the energy once, keeps both slots, and retains
the complete rough-row covariance. If q is a spatially constant
row, every D_(q,i) vanishes. A positive constant floor can still be
reserved for BRH37's existing relaxed Gaussian/Fisher estimate.
The nonnegative response resource is additional to that relaxed
floor; it was obtained from the literal receiving surplus and the
explicit native-energy payment.

For a full stable integral, keep (11) on symmetric annuli until the
application's combined-current limit is justified. The nonnegative
response term has a monotone extended limit. This note does not
declare independently divergent signed covariance integrals finite.

## 6. The remaining finite-shift coercivity question

The actual conditional law

    rho_(i,z)(dy)=K_Gamma(y-z)R_i(y)^(p-1)dy/B_i(z)

gives the exact Cameron--Martin identity

    B_i(z+Lw)/B_i(z)
      =E_(rho_(i,z)) exp[w.L^T Gamma^(-1)(Y-z)
                                      -kappa^2|w|^2/2], (12)

when L^T Gamma^(-1)L=kappa^2 I. Therefore (10) is a same-prior,
source-weighted, positive-log-moment response functional. The
colored conditional law is not replaced by a Gaussian.

An enhanced Gaussian reserve at variance b/(p k kappa^2) would
follow from a suitable two-slot lower control of the sum of the
BRH analytic term and k times (10), by kappa^(-2)V_Q-CpM,
together with the original selected rough-row payment. That lower
control is not proved here. In particular s^2 mu and C mu differ
by the unbounded ratio chi. The known rare-sheet family needs the
opposite slot precisely because its own rare source carries too
little s^2 mu mass. Equations (4)--(12) isolate the finite-shift
resource that a complementary-slot argument must use without
discarding its positive receiving square.

No new regularity parameter range or complete contradiction follows
from this note alone.
