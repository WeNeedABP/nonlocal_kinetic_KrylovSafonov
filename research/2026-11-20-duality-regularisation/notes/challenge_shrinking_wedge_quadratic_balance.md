# A shrinking age wedge retains the initial overlap and removes the terminal face

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **SWQ34**.
Status: exact integration of the existing TQB equation, with its
original law, finite tails and relative inner-error allocation. This
is an alternative native face organization, not a new observer or a
proof of the remaining tail sign.

Complete inputs: TQB34 **c3d2ed820c3360dcb24e187763db23c14d3377d8**,
DPW34 **e9ccd673002837de9caf36ebe45a80c6c05b9b62**, TDP34
**301a78ee51cf9631920dd14fe1927989dab99e2d**, QFF34
**949ea65754b77b3dd9e5481fa1a77b6ed45585e1**, and TNF34
**250428fa0a10d842a2b064b57104de5465d05612**. The common conservative
ODP carrier and its positive-age L1 legality are exactly TNF's; all
these source versions were read and independently audited here.

## 1. An exact finite wedge, without a physical time discount

Fix a slope 0<zeta<1, 0<e<H and H/zeta<=1/4. Set

    T_e=(H-e)/zeta,
    H_t=H-zeta t,
    Omega_e={(t,h):0<t<T_e, e<h<H_t},
    w(h)=(H/h)^delta,       delta>0.               (W1)

The ORIGINAL TQB pointwise identity is

    (partial_t-partial_h)M=P-E_in+Tail+Source,     (W2)

where P is the complete sum of its nonnegative common vertical,
own-observer amplitude and finite matrix-gradient actions. Define

    Initial=int_e^H w(h)M(0,h)dh,
    Fine=w(e)int_0^(T_e) M(t,e)dt,
    Sloping=int_0^(T_e) w(H_t)M(t,H_t)dt,
    Bulk=int_(Omega_e) w M dhdt/h.                 (W3)

Direct integration, or the divergence theorem for the vector
(wM,-wM), gives the exact balance

    Initial+(1-zeta)Sloping+delta Bulk
                  +int_(Omega_e)w P
       =Fine+int_(Omega_e)w E_in
               -int_(Omega_e)w Tail-int_(Omega_e)w Source. (W4)

The top boundary has outward conormal (zeta,1), so its coefficient
is -(1-zeta) on the divergence side. The bottom contributes Fine
and the initial side contributes -Initial. At t=T_e the age interval
has length zero; there is NO physical terminal face. No source or
exit was deleted to obtain this fact. There is also no physical
time-weight derivative because the weight depends only on h.

## 2. DPW matches this sloping boundary exactly

At every fixed t the common passive prior remains fixed during the
age comparison. The restriction of the same global weight is

    w(h)=w(H_t)(H_t/h)^delta.

Multiplying DPW by w(H_t) therefore gives

    int_e^(H_t) w(h)[M(t,h)-M(t,h/2)]dh/h
       <=ln(2)[w(H_t)M(t,H_t)
                       +delta int_e^(H_t)w(h)M(t,h)dh/h]. (W5)

No derivative of H_t or additional prior is inserted into this
fixed-time estimate. The original algebraic split R(h)=kappa h^1/sigma
is unchanged. The two DPW inner-error bounds consequently have the
same form as TQB9, with Coarse replaced by Sloping. Allocate their
common action inside the true physical baseline and choose kappa
small enough that

    C[kappa^(4-2sigma)/delta+kappa^(4-sigma)]
                                         <=min(1-zeta,1)/4. (W6)

After the actual Young allocations, W4 yields for example

    Initial+(1-zeta)Sloping/2+delta Bulk/2
                  +the retained nonnegative actions
       <=Fine-int_(Omega_e)w Tail-int_(Omega_e)w Source. (W7)

Every term uses the same original row and observation as TQB. No
R derivative is introduced because the differentiated overlap M
contains no R-dependent flux or potential.

## 3. Native conservative use and a simple positive left face

Take the exact conservative passive ODP populations from TNF.
Then Source=0 in their physical forward equation. The live height
budget is still used only to establish the fine-face estimate;
the true exit error is paid j-first exactly as in TNF, now integrated
over the shorter interval [0,T_e]<= [0,1/4]. The declared QFF native
diagonal therefore gives Fine->0. Its structural kappa choice can
be decreased to meet W6 at fixed zeta, without altering the law.

At time zero the two true anchor masses are p_i>=p_*>0 at anchors
in a fixed compact set. For fixed H and h in [H/2,H], a common
strictly positive continuous observation kernel has a uniform
positive lower bound on the difference between that compact and
one fixed output ball. Therefore

    M(0,h)>=c_(H,p_*,compact)>0,      H/2<=h<=H,
    Initial>=c_(H,p_*,compact) H/2=:c_init>0       (W8)

whenever e<H/2. The normalization of the actual anchors keeps the
compact uniform in the native sequence. No later-time compact
mass estimate or polynomial rate in H is needed for W8.

For example choose zeta=1/2 and any fixed structural H<=1/8.
Then the SAME native sequence necessarily satisfies

    liminf_(alpha->0) liminf_j
        [-int_(Omega_(e_alpha)) w_alpha Tail^j dhdt]
                                                    >=c_init>0. (W9)

One may decrease the constant if finite-stage approximation errors
are retained explicitly. This is another precise target-native tail
criterion. Its right side is a fixed positive initial overlap,
while the upper sloping boundary supplies exactly the positive
coarse budget needed to absorb the inner covariance errors.

## 4. What this changes and what it does not

The wedge replaces the rectangular terminal/time-weight bookkeeping;
it does not change the signed residual tail or supply an upper bound
for W9. In a future different observer experiment, this geometry
could also be useful when the positive initial overlap is very small
(for example exponentially small in a fixed Gaussian variance):
there is no terminal exponential to compare against it. The required
transport identity and inner estimates would still have to be proved
for that observer. No Gaussian version is inferred here.

The exact remaining mathematical action is a strict upper estimate
for the tested original Tail on this SAME conservative native law,
with all receiving values, kernel weights and age parameters retained.
