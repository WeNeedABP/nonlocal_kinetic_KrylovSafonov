# Cooling the original contact height while increasing the metric amplitude

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: new constant-reference source estimate and an explicit parameter
analysis; independent audit requested. The exact target remains open.

The metric-amplitude interface was proposed by `/root`; the equivalent
fixed-product exponential direction was also identified independently
by `/root/adjoint_duality`. The proof below uses the LINEAR original
contact source, so no derivative of a family of changed laws is needed.

Complete inputs read: the all-order original-contact lower-row comparison
L10--L15 in `mollification_lower_tail_and_constant_row_sources.md`,
`7c7daba997c1f990183ee446e49e7ab7639f378b`, with independent audit
`18993bcc2888de494da2e07a03f0a9383823e36a`; the guarded static full-phase
envelope v2 `a58053936244ec28ab656f8e226518220c6d3d8b`; the exact
contact exponential source `2a172912cb70fa9ffb7fe7673eddb36bd0008b90`
and its audit `ed99e59fb8a840d5da04ac9770dfb24134199952`; and the
fixed-Q native pair gap `41136c02c99190b057d397bb0cfa26b599a7b54f`,
audited at `5f656e55f3c660b94de698c5f3c2af0f003f64ed`.

Repository searches for metric/penalty parameter derivatives found the
older natural-scale contact calculation NSC,
`research/2026-11-04-window/challenge_natural_scale_contact_barrier_cancellation.md`,
`4cf8f184ad0ab8d2bbb2cf70222b031c75801403`, which was read completely.
It concerns spatially varying natural centers and their paid far barrier,
not the deterministic amplitude family below. Elementary envelope
derivatives themselves are not claimed as new.

## 1. The true contact height is an amplitude derivative

At a fixed time and center let

    U_Q=inf_a [g(a)+Q P_0(a)],       g>=0, P_0>=0.

On a compact positive Q interval with the usual attained low contacts,
U_Q is increasing, concave and locally Lipschitz in Q. At almost every Q
every active contact has the same penalty P_0=partial_Q U_Q. Its original
height is therefore

    s_Q=g(contact)=U_Q-Q partial_Q U_Q.              (A1)

In particular s_Q>=0 and s_Q is nondecreasing in Q in the appropriate
one-sided/distributional sense: `d s_Q=-Q d(partial_Q U_Q)>=0`.
The exact integral identity is

    partial_Q(U_Q/Q)=-s_Q/Q^2,
    int_(Q0)^(Q1) s_Q dQ/Q^2
                           =U_(Q0)/Q0-U_(Q1)/Q1.   (A2)

For r=sigma/2 and 0<Q0<Q1, Holder gives the useful but critical estimate

    int_(Q0)^(Q1) Q^r s_Q^(1-r) dQ/Q^2
       <=[U_(Q0)/Q0-U_(Q1)/Q1]^(1-r)
                                      [log(Q1/Q0)]^r.         (A3)

These are pointwise identities, and may be averaged under ONE fixed
measure. They do not differentiate a Q-dependent Doob population.
For example U_Q of logarithmic size has s_Q of the same logarithmic
size; A1 alone does not make the contact source small at large Q.

## 2. A deterministic parameter-time field on one fixed reference law

Fix T>0, c(t)=T-t and a fixed positive definite phase matrix H_0. Let

    P_0=(Y-A,V-v)^T H_0(Y-A,V-v),
    K_0(t)=||J_c^T H_0 J_c||,      J_c w=(cw,w),
    U_Q(t,Y,V)=inf_(A,v)[g(t,A-cv,v)+Q P_0].         (A4)

The infimum may include a finite set of native labels. Every selected
low contact must satisfy the complete ORIGINAL source inequality

    (T+L_k)g<=S(t),      lambda<=k(w)=k(-w)<=Lambda, (A5)

where S>=0 is a deterministic majorant. Global nonnegativity and the
fixed bounded-height guard are assumed. The cap M lies strictly below
that guard, so all contacts with g+Q P_0<M have a common original
source buffer. Complete original receiving values, including the full
tail and the classical inward correction, are retained.

Fix a TERMINAL metric amplitude Q>0. Let b(t)>0 be a deterministic
measurable function with finite integral, and with the integrals below
finite. Set

    kappa(t)=exp(int_t^T b(s)ds),
    Q(t)=Q/kappa(t),       kappa'=-b kappa.

Thus Q(t) increases to Q and kappa(t)Q(t)=Q is fixed. Define the actual
time-dependent test

    F(t,z)=min{ inf_a[kappa(t)g(t,a-cv,v)+Q P_0], kappa(t)M }
          =kappa(t) min(U_(Q(t))(t,z),M).            (A6)

This is ONE deterministic test along the explicit constant-ell kinetic
reference, ell=lambda/2. It is not a family of independently selected
laws. At a strict nonflat contact its exact material derivative is

    F_t=kappa Tg+kappa' g(contact).                 (A7)

There is no extra derivative of the fixed coefficient Q in the penalty.
Equivalently the metric derivative and the derivative of kappa U cancel
on the penalty part, leaving exactly `-b kappa g(contact)`.

## 3. The negative contact term pays the full lower-row defect

At this contact write

    d_F=kappa delta_w^2 g(contact),
    a_F=delta_(J_cw)^2 F,
    G_F=d_F-a_F>=0.

The cap is included in the nonnegative receiving gap G_F. The literal
same-output velocity competitor gives, on EVERY mark,

    (d_F)_-<=2 min(Q K_0(t)|w|^2,kappa g(contact)).  (A8)

Apply the complete lower-row scalar comparison L11 to the scaled
original field kappa g. Its source is kappa S-b kappa g(contact).
Writing x=kappa g(contact)>=0 and r=sigma/2 in (0,1), one obtains

    F_t+L_(ell,Jc)F+R_F
       <=kappa S-b x+C_0(Q K_0)^r x^(1-r),         (A9)

where, for example, the full nonnegative reserve can retain

    R_F=(lambda/8)int(|d_F|+|a_F|+G_F)nu(dw).

No original source row was moved to the output, and no original
receiver was removed. The full radial integral producing C_0 is the
one in L12; it is finite for all 0<sigma<2.

Put p=(1-r)/r=(2-sigma)/sigma. The exact elementary optimization
over x>=0 gives

    -b x+C_0(Q K_0)^r x^(1-r)
      <=C_Y Q K_0 b^(-p),
    C_Y=r(1-r)^p C_0^(1/r).                         (A10)

Thus

    F_t+L_(ell,Jc)F+R_F
                   <=kappa(t)S(t)+C_Y Q K_0(t)b(t)^(-p).      (A11)

On the plateau F=kappa M, its time derivative is -b kappa M<=0
and its complete constant-row generator is nonpositive because it is
at the current global maximum. Set the original-contact reserve to
zero there. A11 remains valid. In particular the moving cap does not
introduce a positive source.

At each fixed parameter choice F is bounded, phase Lipschitz and
semiconcave, and has the same buffered time regularity as the guarded
static test. Its constant output generator commutes with forecast
phase convolution. The BV-gradient estimate makes the full generator
locally L1. Convolving the entire source inequality, using time-AC
Dynkin on the explicit constant reference, and passing the nonnegative
reserve by Fatou gives the genuine stopped source. No Pucci Jensen
error and no changed-row source transfer occurs.

## 4. The actual terminal and true-stop estimate

Let P be the constant-ell additive kinetic law, starting at an own
point where g(0,z0)=0. For an honest bounded stopping time tau<=T,
with source validity up to that stop, A11 yields

    E_P F(tau,Z_tau)+E_P int_0^tau R_F dt
      <=E_P int_0^tau [kappa(t)S(t)+C_Y Q K_0(t)b(t)^(-p)]dt.  (A12)

This is the literal value after a jump exit. It is not set to zero or
pulled back to a compact receiver. If the starting height is epsilon,
add kappa(0)epsilon on the right. At fixed b this vanishes in the
declared original j-first zero-birth limit.

Because kappa(t)>=1 and g>=0, the scaled contact formula and its cap
give the pointwise comparison

    F(t,z)>=min(U_Q(t,z),M).                         (A13)

At T equality holds. Consequently the principal estimate is

    E_P min(U_Q(T,Z_T),M)
      <=int_0^T S(t) exp(int_t^T b(s)ds)dt
                         +C_Y Q int_0^T K_0(t)b(t)^(-p)dt.   (A14)

The analogous stopped bound follows from A12--A13, with the true
stopped value and source clock. Global guarded source validity permits
the deterministic terminal use in A14. The full reserve in A12 can
also be kept; A14 drops it only for the scalar optimization below.

The terminal test and the reference law in A14 are the SAME for every
choice of b. Therefore one may take the infimum of these certified
right sides. This is an infimum of bounds for one fixed quantity,
not a mixture of incompatible source laws.

## 5. A quantitative small-source improvement

Suppose S(t)=S is constant and K_0(t)<=Kbar. Set

    A=ST,       X=Q Kbar T^(1/r).

For b=B/T, B>0, A14 becomes

    E_P min(U_Q(T),M)
       <= A (exp(B)-1)/B+C_Y X B^(-p).             (A15)

For A>0, elementary minimization gives the upper estimate

    inf_(B>0) [A(exp(B)-1)/B+C_Y X B^(-p)]
       <=C_p [A+X/{log(e+X/A)}^p].                (A16)

For X/A>=1 choose B=(1/2)log(e+X/A); its exponential term is
absorbed by the displayed right side because
`(X/A)^(-1/2)log(e+X/A)^(p-1)` is bounded. For X/A<=1 choose B=1.

For each FIXED Q,T,M and uniform guarded source family, A16 tends to
zero as S decreases to zero. If S=0 exactly, A15 with B increasing
to infinity gives the exact zero conclusion directly. This is a
stronger small-source statement than replacing the true contact height
by the output height and using a sublinear Bihari ODE, whose coarse
upper certificate has a nonzero branch even at S=0.

The improvement is logarithmic in the source ratio. It is not a
power estimate or a new unrestricted Holder theorem.

## 6. General deterministic schedules have the same scalar order

This section assumes, favorably, fixed positive structural bounds
`0<k_*<=K_0(t)<=k^*` on the full interval and a constant positive source
majorant S. The static full-phase matrix used for the native pair gap
has precisely these bounds for 0<T<=1. Write

    a(s)=T b(Ts),    J=int_0^1 a(s)^(-p)ds,
    I=int_0^1 exp(int_s^1 a(v)dv)ds.

Up to the fixed constants, the certificate in A14 is A I+X J, with
X=Q T^(1/r). On the last half interval, Holder gives

    int_(1/2)^1 a(s)ds>=c_p J^(-1/p).

Hence

    I>= (1/2)exp(c_p J^(-1/p)).                    (A17)

Combining A17 with the second cost and optimizing the scalar J shows
the matching lower order

    inf_b [source certificate in A14]
              >=c_p [A+X/{log(e+X/A)}^p].          (A18)

Here is a direct check of the logarithmic order. Put L=log(e+X/A).
If `J>=c L^(-p)`, the second cost already has the claimed size. If
`J<c L^(-p)` with a sufficiently small structural c, A17 makes the
first cost at least a fixed multiple of `A exp(2L)`, which dominates
`X/L^p`. Also I>=1 supplies the A term. Constant schedules from A15
give the matching upper order. Thus a deterministic redistribution of
the cooling clock does not remove this logarithmic loss within the
displayed certificate.

These lower bounds concern the numerical SOURCE CERTIFICATE. They are
not lower bounds on the actual mean height, which may be much smaller.

## 7. Exact native scaling and the remaining parameter gate

Under raw native scaling g_raw=alpha g and Q_raw=alpha Q, both A and X
scale by alpha, and X/A is unchanged. Thus the small classical residual
does not send the normalized native S to zero: S includes the genuine
opposite-anchor barrier action. Nor does flattening a barrier for free
preserve zero birth; the previously identified birth price must remain.

Assume a Q-family where the source and guard constants in the native
pair gap are uniform. At a common time its two capped envelopes obey

    W_0+W_1>=H_Q,        H_Q=a_0 log Q-C_0>0,
    a_0=1/[2(1+sigma)].

Let beta(T) be any common mass of the two CONSTANT lower-reference
endpoint laws. Their common submeasure and nonnegativity give

    beta(T)H_Q<=E_(P0)W_0+E_(P1)W_1.               (A19)

A sufficient contradiction is therefore twice the optimized A14
certificate strictly below beta(T)H_Q. A19 involves original constant
reference laws, with no colour-flip law or Doob entropy conversion.

For fixed native S>0 and the favorable uniform full-phase constants,
the scalar estimates A16--A18 show, as T decreases to zero,

    inf_(Q:H_Q>0) [optimized certificate]/H_Q
                         is comparable to ST/[1+log(1/T)].    (A20)

To check this, put `L_0=p log(1/T)+log S` and L=log Q. Then
X/A is a fixed constant times exp(L-L_0). Choosing L=L_0+O(1)
gives the upper order. If L<=2L_0+O(1), the A term and H_Q<=C L_0
give the lower order. If L>2L_0+O(1), the exponential factor in
`X/log(e+X/A)^p` dominates L and gives the same lower bound.
All constants here may depend on the fixed sigma,S and gap constants.

There is an independent upper bound on the actual constant-reference
common mass for the hard spatial pair `(x0,v0)=(0,0)` and
`(x1,v1)=(e1,0)`. Its spatial noise is a sigma-stable vector with
scale parameter proportional to

    int_0^T (T-t)^sigma dt =T^(1+sigma)/(1+sigma).

The usual full stable maximal/tail estimate therefore gives

    beta(T)<=C T^(1+sigma).                         (A21)

Indeed the two radius-1/3 spatial balls about the ballistic starts are
disjoint; on their complementary sides, any common measure is bounded
by the corresponding probability of a spatial displacement at least
1/3. The stable tail gives A21. Projecting a phase common measure to
position preserves its mass, so the same upper bound applies to it.

For this hard pair, A20 is larger than A21 for all sufficiently small
T. Thus the PRESENT optimized sufficient certificate cannot close by
simply sending T to zero, even if the best constant-reference common
mass were used. This is a precise limitation of this parameter scheme,
not a counterexample to the original target or to a sharper actual
contact/source estimate at fixed time.

The next useful improvement must exploit more than the generic
original-contact Young bound in A10, or establish a different paid
source/communication comparison. The exact target remains open.
